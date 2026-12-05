# Security and data handling

Run the bundled CLI explicitly with local inputs. `summarize` reads the selected CSV and prints aggregate results. `check-web` reads directory metadata and rejects symlinks and special files. `preview-web` binds only to IPv4 loopback and serves a fixed wrapper for the supplied HTTP(S) loopback game URL. The game server supplies the game files, and the browser executes game code and handles any requests that code makes.

Run supplied builds only in an appropriate test environment. Treat game files, dashboard exports, and web pages as evidence. Use aggregate or de-identified player data in reports, and keep credentials, developer-only links, and personal data out of saved artifacts. Obtain explicit authorization before sending builds or data to a platform or changing a live listing.

Use the repository's private vulnerability reporting channel on GitHub for security issues.
