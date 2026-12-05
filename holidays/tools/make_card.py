#!/usr/bin/env python3
"""
make_card.py: build a private, single-file holiday card for one person
(Thanksgiving or Happy Holidays — same CONFIG as index.html).

Usage:
    python holidays/tools/make_card.py private/you/you.json   (run from the top of the repo)
    python holidays/tools/make_card.py private/you/you.json -o ~/Desktop/you.html

The JSON file uses the same fields as the CONFIG block in index.html
(see people.example.json). Any local photo / music / gift-card / drink image paths
are read relative to the JSON file and embedded directly into the HTML, so
the output is ONE self-contained file you can text, email, or AirDrop.

Nothing is uploaded anywhere. Only the Python standard library is used.
"""
import argparse
import base64
import json
import mimetypes
import re
import struct
import sys
import unicodedata
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / "index.html"
START, END = "/* CONFIG START */", "/* CONFIG END */"
MAX_MB = 8  # warn above this per file


def to_data_uri(path_str: str, base: Path) -> str:
    if not path_str or re.match(r"^(https?:|data:|art:)", path_str, re.I):
        return path_str
    p = (base / path_str).expanduser()
    if not p.is_file():
        print(f"  ! not found, skipped: {p}", file=sys.stderr)
        return ""
    size_mb = p.stat().st_size / 1e6
    if size_mb > MAX_MB:
        print(f"  ! {p.name} is {size_mb:.1f} MB; consider shrinking it", file=sys.stderr)
    mime = mimetypes.guess_type(p.name)[0] or "application/octet-stream"
    if p.suffix.lower() in (".heic", ".heif"):
        print(f"  ! {p.name}: HEIC photos don't show in most browsers; export as JPG", file=sys.stderr)
    data = base64.b64encode(strip_photo_details(p.read_bytes(), mime)).decode("ascii")
    print(f"  + embedded {p.name} ({size_mb:.2f} MB)")
    return f"data:{mime};base64,{data}"


def strip_photo_details(data: bytes, mime: str) -> bytes:
    """Drop hidden details a camera stores in a photo (GPS location, device, time taken).

    JPEG keeps only its rotation, so phone photos still stand the right way up;
    PNG loses its text and EXIF chunks. Any other file is returned unchanged.
    The in-browser editor gets the same result by redrawing each photo.
    """
    try:
        if mime == "image/jpeg" and data[:2] == b"\xff\xd8":
            return _strip_jpeg(data)
        if mime == "image/png" and data[:8] == b"\x89PNG\r\n\x1a\n":
            return _strip_png(data)
    except (IndexError, struct.error):
        pass  # an unusual file: embed it as it is rather than break it
    return data


def _jpeg_orientation(exif: bytes) -> int:
    """The rotation tag (1-8) from an EXIF block, or 0 if there isn't one."""
    if exif[:6] != b"Exif\x00\x00":
        return 0
    t = exif[6:]
    end = "<" if t[:2] == b"II" else ">"
    ifd = struct.unpack(end + "I", t[4:8])[0]
    for i in range(struct.unpack(end + "H", t[ifd:ifd + 2])[0]):
        e = ifd + 2 + 12 * i
        if struct.unpack(end + "H", t[e:e + 2])[0] == 0x0112:
            return struct.unpack(end + "H", t[e + 8:e + 10])[0]
    return 0


def _strip_jpeg(data: bytes) -> bytes:
    out, i, orientation = [b"\xff\xd8"], 2, 0
    while i + 4 <= len(data) and data[i] == 0xFF:
        marker = data[i + 1]
        if marker == 0xDA:  # start of the image data: the rest is pixels
            break
        length = struct.unpack(">H", data[i + 2:i + 4])[0]
        segment = data[i:i + 2 + length]
        if marker == 0xE1:
            orientation = orientation or _jpeg_orientation(segment[4:])
        elif not (0xE3 <= marker <= 0xED or marker == 0xFE):  # also drop other app blocks (IPTC) and comments
            out.append(segment)  # keep JFIF, the colour profile and everything the image needs
        i += 2 + length
    if orientation > 1:  # a tiny EXIF block with nothing but the rotation
        tiff = b"MM\x00*" + struct.pack(">I", 8) + struct.pack(">H", 1)
        tiff += struct.pack(">HHI", 0x0112, 3, 1) + struct.pack(">HH", orientation, 0) + struct.pack(">I", 0)
        body = b"Exif\x00\x00" + tiff
        out.insert(1 if len(out) == 1 or out[1][1] != 0xE0 else 2, b"\xff\xe1" + struct.pack(">H", len(body) + 2) + body)
    return b"".join(out) + data[i:]


def _strip_png(data: bytes) -> bytes:
    out, i = [data[:8]], 8
    while i + 8 <= len(data):
        length = struct.unpack(">I", data[i:i + 4])[0]
        kind = data[i + 4:i + 8]
        chunk = data[i:i + 12 + length]
        if kind not in (b"tEXt", b"zTXt", b"iTXt", b"eXIf", b"tIME"):
            out.append(chunk)
        i += 12 + length
    return b"".join(out)


def make_private(html: str) -> str:
    """Same privacy steps the in-browser editor applies to a downloaded card:
    hide it from search engines, mark it as a personal card (opens as the card,
    not the sample), and drop the public "Create a Thank-You" bar + skip link."""
    html = re.sub(r'<meta name="robots"[^>]*>', '<meta name="robots" content="noindex,nofollow">', html, count=1, flags=re.I)

    body = re.search(r'<body([^>]*?)class="([^"]*)"', html)
    if body:
        parts = body.group(2).split()
        if "personal-card" not in parts:
            parts.append("personal-card")
        html = html[: body.start(2)] + " ".join(parts) + html[body.end(2):]
    # Only the real markup, never the copies of these strings inside the page's own script.
    main = html.find("<main")
    for pat in (r'<div class="create-bar"[^>]*>[\s\S]*?</div>\s*', r'<a class="skip-link"[^>]*>[\s\S]*?</a>\s*'):
        m = re.search(pat, html)
        if m and 0 <= m.start() < main:
            html = html[: m.start()] + html[m.end():]
    return html


def slugify(s: str) -> str:
    """File-name part from a name, matching the editor: accents dropped ("José" -> "jose")."""
    s = "".join(c for c in unicodedata.normalize("NFKD", str(s)) if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-") or "card"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("person_json", type=Path)
    ap.add_argument("-o", "--out", type=Path, help="output .html (default: next to the JSON)")
    args = ap.parse_args()

    try:
        cfg = json.loads(args.person_json.read_text(encoding="utf-8"))
    except FileNotFoundError:
        sys.exit(f"Can't find {args.person_json}. Check the path, or copy people.example.json to start one.")
    except json.JSONDecodeError as e:
        sys.exit(f"{args.person_json} isn't valid JSON (line {e.lineno}, column {e.colno}): {e.msg}. "
                 "Look for a missing comma or quote just before that spot.")
    base = args.person_json.resolve().parent

    for item in cfg.get("photos", {}).get("items", []):
        item["src"] = to_data_uri(item.get("src", ""), base)
    for item in cfg.get("globe", {}).get("items", []):
        item["src"] = to_data_uri(item.get("src", ""), base)
    if cfg.get("letter", {}).get("voice"):
        cfg["letter"]["voice"] = to_data_uri(cfg["letter"]["voice"], base)
    if cfg.get("music", {}).get("src"):
        cfg["music"]["src"] = to_data_uri(cfg["music"]["src"], base)
    if cfg.get("cider", {}).get("image"):
        cfg["cider"]["image"] = to_data_uri(cfg["cider"]["image"], base)
    if cfg.get("giftcard", {}).get("image"):
        cfg["giftcard"]["image"] = to_data_uri(cfg["giftcard"]["image"], base)

    # A blank postmark date means "the day it's sent": stamp today's date into the card.
    pm = cfg.setdefault("postmark", {})
    if isinstance(pm, dict) and not pm.get("date"):
        pm["date"] = date.today().isoformat()

    html = TEMPLATE.read_text(encoding="utf-8")
    i, j = html.find(START), html.find(END)
    if i < 0 or j < 0:
        sys.exit("CONFIG markers not found in index.html")
    blob = json.dumps(cfg, ensure_ascii=False, indent=2).replace("</", "<\\/")
    html = html[: i + len(START)] + "\nwindow.CARD = " + blob + ";\n" + html[j:]
    html = make_private(html)

    # Output prefix: Thanksgiving-mode cards keep "thanksgiving-"; otherwise this card's CARD_KIND from index.html.
    kind = re.search(r'window\.CARD_KIND\s*=\s*"([a-z0-9-]+)"', html)
    prefix = "thanksgiving" if cfg.get("occasion") == "thanksgiving" else (kind.group(1) if kind else "holidays")
    out = args.out or base / f"{prefix}-{slugify(cfg.get('to', 'card'))}.html"
    out = out.expanduser()
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print(f"✓ wrote {out}  ({out.stat().st_size / 1e6:.2f} MB)")

    try:
        out.resolve().relative_to(ROOT)
        rel = out.resolve().relative_to(ROOT).as_posix()
        if not rel.startswith("private/"):
            print("  ! heads up: this file is inside the repo but not in private/, so git could pick it up.", file=sys.stderr)
    except ValueError:
        pass  # outside the repo: safest option


if __name__ == "__main__":
    main()
