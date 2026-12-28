"""Local R18 public candidate and original synthetic G3 preview."""
import argparse
import hashlib
import os
import re
import sys
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

sys.dont_write_bytecode = True
from backend.kingdom import verified_page
from backend.snapshot import build_manifest, _json_bytes
from backend.synthetic_v2 import synthetic_v2_bytes

ROOT = Path(__file__).resolve().parent / "frontend"
STATIC = (
    "styles/main.css", "assets/city-hub-v06.png", "assets/pentagon.ico",
    "js/main.js", "js/chart-model.js", "js/data-loader.js", "js/world-model.js",
    "js/world-loader.js", "js/world-charts.js", "compat/handoff.js",
    "compat/snapshot.js", "compat/synthetic-v2.js",
)
TYPES = {".css": "text/css", ".js": "text/javascript", ".png": "image/png",
         ".ico": "image/x-icon"}



MEDIA_URL = "/assets/pentagon-news-final.mp4"
MEDIA_FILE = ROOT / "assets" / "pentagon-news-final.mp4"
MEDIA_SIZE = 14267578
MEDIA_SHA256 = "3b7dd2cd5150b87b8703be84fc2884e4d84d4bf893bbe15c75c670b3c156329b"
MEDIA_CHUNK = 64 * 1024


def media_identity(info):
    return (
        info.st_dev,
        info.st_ino,
        info.st_size,
        info.st_mtime_ns,
        info.st_ctime_ns,
    )


def media_path_allowed():
    try:
        return (
            MEDIA_FILE.is_file()
            and not MEDIA_FILE.is_symlink()
            and not MEDIA_FILE.is_junction()
            and not MEDIA_FILE.parent.is_symlink()
            and not MEDIA_FILE.parent.is_junction()
            and MEDIA_FILE.resolve(strict=True) == MEDIA_FILE
        )
    except (OSError, RuntimeError):
        return False


def verify_media():
    """Validate optional local media once without blocking the HTML."""
    try:
        if not media_path_allowed():
            return None

        digest = hashlib.sha256()
        blocks = []

        with MEDIA_FILE.open("rb") as stream:
            initial = media_identity(os.fstat(stream.fileno()))

            if initial[2] != MEDIA_SIZE:
                return None

            while chunk := stream.read(MEDIA_CHUNK):
                digest.update(chunk)
                blocks.append(hashlib.sha256(chunk).digest())

            if media_identity(os.fstat(stream.fileno())) != initial:
                return None

        if digest.hexdigest() != MEDIA_SHA256:
            return None

        return initial, tuple(blocks)

    except OSError:
        return None


def parse_media_range(value, size):
    """Return an inclusive single range, or None for a full response."""
    if value is None:
        return None

    value = value.strip()

    if "," in value:
        return None

    match = re.fullmatch(
        r"bytes=([0-9]{0,20})-([0-9]{0,20})",
        value,
        re.IGNORECASE,
    )

    if not match:
        raise ValueError("Invalid byte range")

    first, last = match.groups()

    if not first:
        if not last or int(last) == 0:
            raise ValueError("Invalid suffix range")

        return max(0, size - int(last)), size - 1

    start = int(first)
    end = int(last) if last else size - 1

    if start >= size or end < start:
        raise ValueError("Unsatisfiable byte range")

    return start, min(end, size - 1)


def serve_media(handler, verified, head_only=False):
    """Serve only the reviewed local MP4 with bounded reads."""
    if verified is None or not media_path_allowed():
        return handler.send_error(404)

    expected_identity, blocks = verified

    try:
        stream = MEDIA_FILE.open("rb")
    except OSError:
        return handler.send_error(404)

    with stream:
        try:
            current = media_identity(os.fstat(stream.fileno()))
        except OSError:
            return handler.send_error(404)

        if current != expected_identity:
            return handler.send_error(404)

        try:
            selected = None if head_only else parse_media_range(
                handler.headers.get("Range"), MEDIA_SIZE
            )
        except ValueError:
            handler.send_response(416)
            handler.send_header(
                "Content-Range", f"bytes */{MEDIA_SIZE}"
            )
            handler.send_header("Content-Length", "0")
            handler.send_header("Accept-Ranges", "bytes")
            handler.send_header("Cache-Control", "no-store")
            handler.send_header("X-Content-Type-Options", "nosniff")
            handler.end_headers()
            return

        start, end = selected or (0, MEDIA_SIZE - 1)
        length = end - start + 1

        handler.send_response(206 if selected else 200)
        handler.send_header("Content-Type", "video/mp4")
        handler.send_header("Content-Length", str(length))
        handler.send_header("Accept-Ranges", "bytes")
        handler.send_header("Cache-Control", "no-store")
        handler.send_header("X-Content-Type-Options", "nosniff")

        if selected:
            handler.send_header(
                "Content-Range",
                f"bytes {start}-{end}/{MEDIA_SIZE}",
            )

        handler.end_headers()

        if head_only:
            return

        try:
            first_block = start // MEDIA_CHUNK
            last_block = end // MEDIA_CHUNK
            stream.seek(first_block * MEDIA_CHUNK)

            for index in range(first_block, last_block + 1):
                chunk = stream.read(MEDIA_CHUNK)

                if (
                    not chunk
                    or hashlib.sha256(chunk).digest() != blocks[index]
                ):
                    handler.log_error("Media integrity changed")
                    handler.close_connection = True
                    return

                offset = index * MEDIA_CHUNK
                left = max(0, start - offset)
                right = min(len(chunk), end - offset + 1)

                handler.wfile.write(chunk[left:right])

        except (BrokenPipeError, ConnectionResetError):
            return
        except OSError:
            handler.close_connection = True
            return



# R5-08: approved local candidate assets only.
REVIEW_ASSETS = {
    "/compat/public_adapter.mjs": (
        "compat/public_adapter.mjs",
        "text/javascript; charset=utf-8",
        8602,
        "be953c53ecebd3c5286f5e3bf7dbc6c96aac3de0dfdb484fe1b120051d642807",
    ),
    "/compat/data/R18_PUBLIC.json": (
        "fixtures/R18_PUBLIC.json",
        "application/json",
        38474,
        "fbf745a009a052b47f0a4b1d562abc85eb491c129da21d41064243f668243471",
    ),
    "/assets/Article.html": (
        "assets/Article.html",
        "text/html; charset=utf-8",
        12044,
        "dcd9e3b1de9d97e5e969bff1edcd9cdf0c3d853a2e7cd96cc3377a983ff406a1",
    ),
    "/assets/Article.pdf": (
        "assets/Article.pdf",
        "application/pdf",
        327128,
        "a53438efa5ee58ccb33d654797c1a9932d49a6f55e58cabbbfe0dee2a7ccc785",
    ),
    "/assets/Journal.pdf": (
        "assets/Journal.pdf",
        "application/pdf",
        895333,
        "df392f05590c33f99eb71f9c154d42db96e7bee96ec9fc065a71de3afafcc8b6",
    ),
}

REVIEW_COUNTS = {
    "release_candidates": 10,
    "genre_share_by_year": 100,
    "price_distribution": 7,
    "dlc_cost_comparison": 3,
    "korean_support_by_feature": 3,
    "korean_support_by_year": 10,
    "review_comparison": 20,
    "choice_funnel": 3,
    "choice_filter_combinations": 4,
}


def validate_review_data(raw):
    """Require the original review flags and the redacted candidate metadata."""
    import json

    def reject_duplicates(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError("Duplicate review JSON key")
            result[key] = value
        return result

    def reject_constant(value):
        raise ValueError("Non-finite review JSON value")

    payload = json.loads(
        raw.decode("utf-8", errors="strict"),
        object_pairs_hook=reject_duplicates,
        parse_constant=reject_constant,
    )

    if (
        type(payload) is not dict
        or payload.get("schema_version") != 2
        or payload.get("project") != "PENTAGON"
        or payload.get("generated_on_kst") != "2026-12-28"
        or payload.get("scope") != "team_internal_review"
        or payload.get("contract_status")
        != "REVIEW_REQUIRED_REAL_DATA_ADAPTER"
        or payload.get("runtime_ready") is not False
        or payload.get("publication_approved") is not False
    ):
        raise ValueError("Invalid R18 internal review profile")

    windows = payload.get("source_windows")
    trend = windows.get("language_trend") if isinstance(windows, dict) else None
    if not isinstance(trend, dict) or "source_url" in trend or "range" in trend:
        raise ValueError("Invalid public candidate source metadata")

    charts = payload.get("charts")

    if (
        type(charts) is not dict
        or set(charts) != set(REVIEW_COUNTS)
        or any(
            type(charts[key]) is not list
            or len(charts[key]) != count
            or not all(type(row) is dict for row in charts[key])
            for key, count in REVIEW_COUNTS.items()
        )
    ):
        raise ValueError("Invalid R18 chart structure")


def verified_review_assets():
    """Read and pin the five explicitly approved local files."""
    files = {}

    for url, (name, mime, size, digest) in REVIEW_ASSETS.items():
        path = ROOT / name

        if (
            not path.is_file()
            or path.is_symlink()
            or path.is_junction()
            or path.parent.is_symlink()
            or path.parent.is_junction()
            or path.resolve(strict=True) != path
            or not path.is_relative_to(ROOT)
            or path.stat().st_size != size
        ):
            raise ValueError(f"Invalid review asset path or size: {name}")

        body = path.read_bytes()

        if len(body) != size or hashlib.sha256(body).hexdigest() != digest:
            raise ValueError(f"Review asset integrity mismatch: {name}")

        if mime == "application/json":
            validate_review_data(body)

        files[url] = (mime, body)

    return files


def routes(g3=False):
    data = synthetic_v2_bytes()
    manifest = build_manifest(data, expected_schema_version=2)
    raw = _json_bytes(manifest)
    if (manifest["publication_approved"] is not False
            or hashlib.sha256(raw).hexdigest() != "9afdb5b15a60876f684f51c9f26885db175bf68eca974bc936b1855d4c315f78"
            or hashlib.sha256(data).hexdigest() != "8141ee5d10bc0f70d3dabe9a33bd3fa8e30e65b0eb77bb1d2da6ab695bc6fadf"):
        raise ValueError("Unrecognized synthetic snapshot")
    if not g3:
        page = verified_page(ROOT / "kingdom-charts-2.html", raw,
                             manifest["chart_data_path"], data)
        if page.count(b'data-snapshot="r18-internal-review"') != 1:
            raise ValueError("Invalid R18 review entry point")
        files = verified_review_assets()
        files["/"] = ("text/html; charset=utf-8", page)
        return files
    page = (ROOT / "index.html").read_bytes()
    marker = b'<html lang="ko">'
    if page.count(marker) != 1:
        raise ValueError("Check the synthetic preview entry point")
    page = page.replace(marker, b'<html lang="ko" data-snapshot="synthetic-v2">')
    files = {"/": ("text/html; charset=utf-8", page),
             "/data/manifest.json": ("application/json", raw),
             "/data/" + manifest["chart_data_path"]: ("application/json", data)}
    for name in STATIC:
        path = (ROOT / name).resolve()
        if not path.is_relative_to(ROOT):
            raise ValueError(name)
        files["/" + name] = (TYPES[path.suffix], path.read_bytes())
    return files


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--no-browser", action="store_true")
    parser.add_argument("--g3", action="store_true", help="Open the original modular G3 preview")
    args = parser.parse_args()
    files = routes(g3=args.g3)
    media = None if args.g3 else verify_media()

    if not args.g3:
        print(
            "NEWS CINEMA: verified"
            if media is not None
            else "NEWS CINEMA: unavailable or integrity mismatch",
            flush=True,
        )

    class Preview(BaseHTTPRequestHandler):
        def do_HEAD(self):
            if self.headers.get("Host") != f"127.0.0.1:{self.server.server_port}":
                return self.send_error(403)
            if not args.g3 and self.path == MEDIA_URL:
                return serve_media(self, media, head_only=True)
            if args.g3:
                return self.send_error(501, "Unsupported method ('HEAD')")
            if self.path not in files:
                return self.send_error(404)

            mime, body = files[self.path]
            self.send_response(200)
            self.send_header("Content-Type", mime)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.end_headers()

        def do_GET(self):
            if self.headers.get("Host") != f"127.0.0.1:{self.server.server_port}":
                return self.send_error(403)
            if not args.g3 and self.path == MEDIA_URL:
                return serve_media(self, media)
            if self.path not in files:
                return self.send_error(404)
            mime, body = files[self.path]
            self.send_response(200)
            self.send_header("Content-Type", mime)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.end_headers()
            self.wfile.write(body)

    for port in (8080, 8081):
        try:
            server = ThreadingHTTPServer(("127.0.0.1", port), Preview)
            break
        except OSError:
            if port == 8081:
                raise SystemExit("Ports 8080 and 8081 are busy. Close one preview and retry.")
    with server:
        url = f"http://127.0.0.1:{port}/"
        print(url, flush=True)
        if not args.no_browser:
            webbrowser.open(url)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
