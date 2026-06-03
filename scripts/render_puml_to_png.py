#!/usr/bin/env python3
"""Render .puml files to PNG via Kroki (https://kroki.io). No Java required."""

from __future__ import annotations

import argparse
import sys
import urllib.error
import urllib.request
from pathlib import Path

PLANTUML_SERVER = "https://www.plantuml.com/plantuml/png/"


def _encode6bit(b: int) -> str:
    if b < 10:
        return chr(48 + b)
    b -= 10
    if b < 26:
        return chr(65 + b)
    b -= 26
    if b < 26:
        return chr(97 + b)
    b -= 26
    return "_" if b == 0 else "$"


def _append3bytes(b1: int, b2: int, b3: int) -> str:
    c1 = b1 >> 2
    c2 = ((b1 & 0x3) << 4) | (b2 >> 4)
    c3 = ((b2 & 0xF) << 2) | (b3 >> 6)
    c4 = b3 & 0x3F
    return "".join(_encode6bit(c) for c in (c1, c2, c3, c4))


def plantuml_encode(text: str) -> str:
    import zlib

    data = zlib.compress(text.encode("utf-8"))[2:-4]
    result = []
    for i in range(0, len(data), 3):
        if i + 2 == len(data):
            result.append(_append3bytes(data[i], data[i + 1], 0))
        elif i + 1 == len(data):
            result.append(_append3bytes(data[i], 0, 0))
        else:
            result.append(_append3bytes(data[i], data[i + 1], data[i + 2]))
    return "".join(result)


def render_puml(puml_path: Path, out_path: Path | None = None) -> Path:
    out_path = out_path or puml_path.with_suffix(".png")
    source = puml_path.read_text(encoding="utf-8")
    encoded = plantuml_encode(source)
    url = PLANTUML_SERVER + encoded
    req = urllib.request.Request(url, method="GET")
    with urllib.request.urlopen(req, timeout=120) as resp:
        body = resp.read()
    if body[:8] == b"<html>" or body[:15] == b"<!DOCTYPE html":
        raise RuntimeError("PlantUML server returned HTML (diagram error or blocked)")
    out_path.write_bytes(body)
    return out_path


def main() -> int:
    parser = argparse.ArgumentParser(description="Render PlantUML files to PNG")
    parser.add_argument(
        "roots",
        nargs="*",
        default=["SRS"],
        help="Directories to scan (default: SRS)",
    )
    args = parser.parse_args()
    repo = Path(__file__).resolve().parents[1]
    roots = [repo / r for r in args.roots]

    puml_files: list[Path] = []
    for root in roots:
        if not root.is_dir():
            print(f"Skip (not a directory): {root}", file=sys.stderr)
            continue
        puml_files.extend(sorted(root.rglob("*.puml")))

    if not puml_files:
        print("No .puml files found.", file=sys.stderr)
        return 1

    ok, fail = 0, 0
    for puml in puml_files:
        png = puml.with_suffix(".png")
        try:
            render_puml(puml, png)
            print(f"OK  {png.relative_to(repo)}")
            ok += 1
        except urllib.error.HTTPError as e:
            body = e.read().decode("utf-8", errors="replace")[:500]
            print(f"FAIL {puml.relative_to(repo)}: HTTP {e.code} {body}", file=sys.stderr)
            fail += 1
        except Exception as e:
            print(f"FAIL {puml.relative_to(repo)}: {e}", file=sys.stderr)
            fail += 1

    print(f"\nDone: {ok} succeeded, {fail} failed")
    return 0 if fail == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
