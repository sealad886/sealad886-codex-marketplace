from __future__ import annotations

import http.client
import json
import select
import signal
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from urllib.parse import urlsplit


REPO = Path(__file__).resolve().parents[1]
PLUGIN = REPO / "plugins/2d-game-design"
SKILL = PLUGIN / "skills/2d-game-design"
CLI = SKILL / "scripts/game_design.py"
COLUMNS = "scenario,build,variant,context,source,outcome,elapsed_ms"


class GameDesignToolsTest(unittest.TestCase):
    def run_tool(self, *args: str | Path, cli: Path = CLI) -> subprocess.CompletedProcess:
        return subprocess.run(
            [sys.executable, "-B", str(cli), *map(str, args)],
            capture_output=True, text=True, timeout=10,
        )

    def test_public_example_compares_two_different_game_scenarios(self) -> None:
        result = self.run_tool("summarize", SKILL / "examples/playtests.csv")
        self.assertEqual(result.returncode, 0, result.stderr)
        report = json.loads(result.stdout)
        self.assertEqual(report["format_version"], 1)
        groups = {group["variant"]: group for group in report["groups"]}
        self.assertEqual(set(groups), {"glow", "plain", "baseline"})
        self.assertEqual(groups["glow"]["elapsed"]["pass"], {"count": 2, "median_ms": 8800})
        self.assertEqual(groups["plain"]["pass_rate"], 0.5)
        self.assertEqual(groups["plain"]["trials"], 3)
        self.assertEqual(groups["plain"]["eligible"], 2)
        self.assertEqual(groups["baseline"]["source"], "automated")

    def test_cohorts_and_empty_denominators_stay_separate(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            csv_path = Path(directory) / "trials.csv"
            csv_path.write_text(
                "\ufeff" + COLUMNS + ",extra\n"
                "Restore save,build-7,baseline,touch,human,ineligible,,extra\n"
                "Restore save,build-7,baseline,touch,simulated,pass,100,extra\n"
                "Restore save,build-7,baseline,touch,simulated,fail,900,extra\n"
                "Restore save,build-7,baseline,keyboard,simulated,pass,300,extra\n"
                "Restore save,build-8,baseline,touch,simulated,pass,50,extra\n",
                encoding="utf-8",
            )
            result = self.run_tool("summarize", csv_path)
        self.assertEqual(result.returncode, 0, result.stderr)
        groups = {(g["build"], g["context"], g["source"]): g for g in json.loads(result.stdout)["groups"]}
        self.assertEqual(len(groups), 4)
        self.assertIsNone(groups["build-7", "touch", "human"]["pass_rate"])
        simulated = groups["build-7", "touch", "simulated"]
        self.assertEqual(simulated["eligible"], 2)
        self.assertEqual(simulated["elapsed"]["pass"], {"count": 1, "median_ms": 100})
        self.assertEqual(simulated["elapsed"]["fail"], {"count": 1, "median_ms": 900})

    def test_invalid_trial_is_not_silently_adopted(self) -> None:
        invalid = (
            ("Goal,build,A,keyboard,other,pass,100", "evidence source"),
            ("Goal,build,A,keyboard,human,quit,100", "outcome"),
            ("Goal,build,A,keyboard,human,pass,-20", "nonnegative"),
            ("Goal,build,A,keyboard,human,ineligible,100", "cannot have an elapsed time"),
            ("Goal,build,A,keyboard,human,pass", "match the header"),
        )
        with tempfile.TemporaryDirectory() as directory:
            csv_path = Path(directory) / "trials.csv"
            for row, message in invalid:
                with self.subTest(message=message):
                    csv_path.write_text(f"{COLUMNS}\n{row}\n", encoding="utf-8")
                    result = self.run_tool("summarize", csv_path)
                    self.assertEqual(result.returncode, 2)
                    self.assertIn(message, result.stderr)
                    self.assertEqual(result.stdout, "")

    def test_custom_web_entry_and_budgets(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "nested").mkdir()
            (root / "nested/play.htm").write_bytes(b"<canvas></canvas>")
            (root / "main.wasm").write_bytes(b"\x00asm")
            (root / ".DS_Store").write_bytes(b"Finder metadata")
            args = ("check-web", root, "--entry", "nested/play.htm")
            passed = self.run_tool(*args, "--max-files", "2", "--max-bytes", "21")
            over_budget = self.run_tool(*args, "--max-files", "1", "--max-bytes", "20")
            missing_entry = self.run_tool("check-web", root)
            external_entry = self.run_tool("check-web", root, "--entry", "../index.html")
            (root / "linked.html").symlink_to(root / "nested/play.htm")
            symlink = self.run_tool(*args)
        self.assertEqual(passed.returncode, 0, passed.stderr)
        report = json.loads(passed.stdout)
        self.assertEqual((report["file_count"], report["total_bytes"]), (2, 21))
        self.assertEqual(report["largest_files"][0]["path"], "nested/play.htm")
        self.assertEqual(over_budget.returncode, 1)
        self.assertEqual(len(json.loads(over_budget.stdout)["issues"]), 2)
        self.assertEqual(missing_entry.returncode, 1)
        self.assertIn("HTML entry is missing", json.loads(missing_entry.stdout)["issues"])
        self.assertEqual(external_entry.returncode, 2)
        self.assertEqual(symlink.returncode, 2)
        self.assertIn("symlink", symlink.stderr)

    def test_preview_rejects_non_loopback_and_malformed_urls(self) -> None:
        for url in (
            "https://example.test/game",
            "http://localhost@outside.test/game",
            "http://[::1]invalid/",
            "http://localhost:0/",
            "http://localhost:65536/",
            "file:///tmp/game.html",
        ):
            with self.subTest(url=url):
                result = self.run_tool("preview-web", url)
                self.assertEqual(result.returncode, 2)
                self.assertEqual(result.stdout, "")

    def test_preview_serves_only_the_wrapper(self) -> None:
        game = 'http://127.0.0.1:3000/index.html?one=1&two="green"'
        args = (
            sys.executable, "-B", str(CLI), "preview-web", game, "--width", "821", "--height", "462",
        )
        with subprocess.Popen(args, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True) as process:
            try:
                self.assertTrue(select.select([process.stdout], [], [], 10)[0], "preview did not start")
                url = urlsplit(process.stdout.readline().strip())
                self.assertEqual(url.hostname, "127.0.0.1")
                connection = http.client.HTTPConnection(url.hostname, url.port, timeout=5)
                try:
                    connection.request("GET", "/")
                    response = connection.getresponse()
                    page = response.read().decode()
                    self.assertEqual(response.status, 200)
                    self.assertIn("frame-src http://127.0.0.1:3000", response.getheader("Content-Security-Policy"))
                    self.assertIn('width="821" height="462"', page)
                    self.assertIn("one=1&amp;two=&quot;green&quot;", page)
                    connection.request("GET", "/../game_design.py")
                    response = connection.getresponse()
                    self.assertEqual(response.status, 404)
                    response.read()
                    connection.request("GET", "/", headers={"Host": "outside.test"})
                    response = connection.getresponse()
                    self.assertEqual(response.status, 404)
                    response.read()
                finally:
                    connection.close()
            finally:
                if process.poll() is None:
                    process.send_signal(signal.SIGINT)
                _, errors = process.communicate(timeout=10)
        self.assertEqual(process.returncode, 0, errors)

    def test_distribution_contains_the_runnable_tools_and_support_files(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            bundle = Path(directory) / "2d-game-design"
            result = subprocess.run(
                [sys.executable, "-B", str(REPO / "scripts/check_distribution_bundle.py"),
                 str(PLUGIN), "--output", str(bundle)],
                capture_output=True, text=True, timeout=30,
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            skill = bundle / SKILL.relative_to(PLUGIN)
            self.assertTrue((skill / "scripts/iframe_preview.html").is_file())
            result = self.run_tool(
                "summarize", skill / "examples/playtests.csv", cli=skill / CLI.relative_to(SKILL),
            )
            self.assertEqual(result.returncode, 0, result.stderr)
