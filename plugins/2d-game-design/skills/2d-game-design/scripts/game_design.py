#!/usr/bin/env python3
"""Analyze 2D playtests and inspect or preview browser exports."""

from __future__ import annotations

import argparse
import csv
import json
import re
import stat
from collections import Counter, defaultdict
from html import escape
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path, PurePosixPath, PureWindowsPath
from statistics import median
from string import Template
from urllib.parse import urlsplit


TRIAL_KEYS = ("scenario", "build", "variant", "context", "source")
EVIDENCE_SOURCES = {"human", "automated", "simulated"}
OUTCOMES = ("pass", "fail", "ineligible")
LOOPBACK_AUTHORITY = re.compile(r"(?:localhost|127\.0\.0\.1|\[::1\])(?::[0-9]+)?", re.IGNORECASE | re.ASCII)


def summarize(path: Path) -> dict:
    groups = defaultdict(Counter)
    timings = defaultdict(list)
    with path.open(encoding="utf-8-sig", newline="") as stream:
        rows = csv.DictReader(stream, strict=True)
        columns = rows.fieldnames or []
        if len(set(columns)) != len(columns):
            raise ValueError("CSV column names must be unique")
        missing = set((*TRIAL_KEYS, "outcome")) - set(columns)
        if missing:
            raise ValueError("missing CSV columns: " + ", ".join(sorted(missing)))
        for row in rows:
            location = f"CSV line {rows.line_num}"
            if None in row or None in row.values():
                raise ValueError(f"{location}: the number of values must match the header")
            key = tuple(row[field].strip() for field in TRIAL_KEYS)
            if not all(key) or key[-1] not in EVIDENCE_SOURCES:
                raise ValueError(f"{location}: supply trial labels and a valid evidence source")
            outcome = row["outcome"].strip()
            if outcome not in OUTCOMES:
                raise ValueError(f"{location}: outcome must be pass, fail, or ineligible")
            groups[key][outcome] += 1
            elapsed = row.get("elapsed_ms", "").strip()
            if elapsed:
                if outcome == "ineligible":
                    raise ValueError(f"{location}: ineligible trials cannot have an elapsed time")
                try:
                    milliseconds = int(elapsed)
                except ValueError:
                    raise ValueError(f"{location}: elapsed_ms must be a whole number") from None
                if not 0 <= milliseconds <= 2**53 - 1:
                    raise ValueError(f"{location}: elapsed_ms must be a nonnegative safe integer")
                timings[key, outcome].append(milliseconds)

    result = []
    for key, counts in sorted(groups.items()):
        eligible = counts["pass"] + counts["fail"]
        timing = {}
        for outcome in ("pass", "fail"):
            values = timings[key, outcome]
            timing[outcome] = {"count": len(values), "median_ms": median(values) if values else None}
        result.append({
            **dict(zip(TRIAL_KEYS, key)),
            "trials": sum(counts.values()),
            **{outcome: counts[outcome] for outcome in OUTCOMES},
            "eligible": eligible,
            "pass_rate": counts["pass"] / eligible if eligible else None,
            "elapsed": timing,
        })
    return {"format_version": 1, "groups": result}


def check_web(root: Path, entry: str, max_files: int | None, max_bytes: int | None) -> dict:
    entry_path = PurePosixPath(entry)
    if (entry_path.is_absolute() or PureWindowsPath(entry).drive or "\\" in entry
            or ".." in entry_path.parts or entry_path.suffix.lower() not in (".html", ".htm")):
        raise ValueError("entry must be a relative HTML path inside the export")
    if root.is_symlink() or not root.is_dir():
        raise ValueError("export must be a directory")

    sizes = {}
    pending = [root]
    while pending:
        for path in pending.pop().iterdir():
            if path.name == ".DS_Store":
                continue
            relative = path.relative_to(root).as_posix()
            info = path.lstat()
            if stat.S_ISDIR(info.st_mode):
                pending.append(path)
            elif stat.S_ISREG(info.st_mode):
                sizes[relative] = info.st_size
            else:
                raise ValueError(f"export contains a symlink or special file: {relative}")

    total_bytes = sum(sizes.values())
    issues = []
    if entry_path.as_posix() not in sizes:
        issues.append("HTML entry is missing")
    if max_files is not None and len(sizes) > max_files:
        issues.append("file count exceeds limit")
    if max_bytes is not None and total_bytes > max_bytes:
        issues.append("total bytes exceed limit")
    largest = sorted(sizes.items(), key=lambda item: (-item[1], item[0]))[:5]
    return {
        "entry": entry_path.as_posix(),
        "file_count": len(sizes),
        "total_bytes": total_bytes,
        "limits": {"file_count": max_files, "total_bytes": max_bytes},
        "largest_files": [{"path": name, "bytes": size} for name, size in largest],
        "issues": issues,
    }


def local_url(value: str) -> str:
    if any(character.isspace() or ord(character) < 32 or character == "\\" for character in value):
        raise argparse.ArgumentTypeError("use a URL with percent-encoded spaces and no control characters")
    try:
        url = urlsplit(value)
        port = url.port
    except ValueError:
        raise argparse.ArgumentTypeError("invalid game URL") from None
    if (url.scheme not in ("http", "https") or not LOOPBACK_AUTHORITY.fullmatch(url.netloc)
            or port == 0):
        raise argparse.ArgumentTypeError("use an HTTP(S) loopback URL without credentials")
    return f"{url.scheme}://{url.netloc}"


def preview_web(url: str, width: int, height: int) -> None:
    origin = local_url(url)
    template = Template(Path(__file__).with_name("iframe_preview.html").read_text(encoding="utf-8"))
    page = template.substitute(url=escape(url), width=width, height=height).encode("utf-8")

    class PreviewHandler(BaseHTTPRequestHandler):
        def do_GET(self) -> None:
            if self.path != "/" or self.headers.get("Host") != f"127.0.0.1:{self.server.server_port}":
                self.send_error(404)
                return
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(page)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("Referrer-Policy", "no-referrer")
            self.send_header(
                "Content-Security-Policy",
                f"default-src 'none'; frame-src {origin}; frame-ancestors 'none'; base-uri 'none'; "
                "style-src 'unsafe-inline'; script-src 'unsafe-inline'",
            )
            self.end_headers()
            self.wfile.write(page)

        def log_message(self, format: str, *args: object) -> None:
            pass

    with ThreadingHTTPServer(("127.0.0.1", 0), PreviewHandler) as server:
        print(f"http://127.0.0.1:{server.server_port}/", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


def positive_int(value: str) -> int:
    try:
        number = int(value)
    except ValueError:
        number = 0
    if number < 1:
        raise argparse.ArgumentTypeError("enter a positive whole number")
    return number


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    trials = commands.add_parser("summarize", help="summarize playtest observations from CSV")
    trials.add_argument("csv_path", type=Path)
    web = commands.add_parser("check-web", help="check the HTML entry and inventory a web export")
    web.add_argument("directory", type=Path)
    web.add_argument("--entry", default="index.html", help="relative path to the HTML entry")
    web.add_argument("--max-files", type=positive_int, help="maximum number of files in the export")
    web.add_argument("--max-bytes", type=positive_int, help="maximum uncompressed total bytes")
    preview = commands.add_parser("preview-web", help="embed a game served on a loopback URL")
    preview.add_argument("url", help="HTTP(S) URL from the game's existing local server")
    preview.add_argument("--width", type=positive_int, default=960, help="initial iframe width in CSS pixels")
    preview.add_argument("--height", type=positive_int, default=540, help="initial iframe height in CSS pixels")
    args = parser.parse_args()
    try:
        if args.command == "preview-web":
            preview_web(args.url, args.width, args.height)
            return 0
        if args.command == "summarize":
            report = summarize(args.csv_path)
        else:
            report = check_web(args.directory, args.entry, args.max_files, args.max_bytes)
    except (argparse.ArgumentTypeError, csv.Error, OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(report, indent=2))
    return 1 if report.get("issues") else 0


if __name__ == "__main__":
    raise SystemExit(main())
