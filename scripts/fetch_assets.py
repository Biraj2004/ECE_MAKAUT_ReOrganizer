#!/usr/bin/env python3
"""
fetch_assets.py — Fetch and pack verified open-license diagrams from Wikimedia Commons
for ECE MAKAUT ReOrganizer and automatically update per-subject ATTRIBUTION.md.
"""

import argparse
import json
import os
import re
import urllib.parse
import urllib.request
from pathlib import Path

HEADERS = {
    "User-Agent": "ECE-MAKAUT-ReOrganizer/1.0 (https://github.com/biraj2004; educational-open-source)"
}


def fetch_wikimedia_batch(asset_map: dict, out_dir: Path, width: int = 1600):
    out_dir.mkdir(parents=True, exist_ok=True)
    titles = "|".join("File:" + v for v in asset_map.values())
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(
        {
            "action": "query",
            "titles": titles,
            "prop": "imageinfo",
            "iiprop": "url|extmetadata|size|mime",
            "iiurlwidth": width,
            "format": "json",
        }
    )
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.loads(resp.read().decode("utf-8"))

    by_title = {}
    for page in data["query"]["pages"].values():
        t = page.get("title", "").replace("File:", "").replace(" ", "_")
        ii = page.get("imageinfo", [{}])[0]
        by_title[t] = ii

    records = []
    for local_name, wiki_file in asset_map.items():
        ii = by_title.get(wiki_file)
        if not ii:
            print(f"[MISS] {wiki_file}")
            continue
        dl_url = ii.get("thumburl") or ii.get("url")
        meta = ii.get("extmetadata", {})
        lic = meta.get("LicenseShortName", {}).get("value", "Unknown")
        artist_raw = meta.get("Artist", {}).get("value", "Wikimedia Commons contributor")
        author = " ".join(re.sub(r"<[^<]+?>", "", artist_raw).split())
        dest = out_dir / local_name
        req_img = urllib.request.Request(dl_url, headers=HEADERS)
        with urllib.request.urlopen(req_img, timeout=30) as img_resp:
            dest.write_bytes(img_resp.read())
        sz_kb = dest.stat().st_size // 1024
        w, h = ii.get("width", "?"), ii.get("height", "?")
        print(f"[OK]   {local_name} ({sz_kb} KB) | {lic} | orig={w}x{h}")
        records.append(
            {
                "local_name": local_name,
                "wiki_file": wiki_file,
                "license": lic,
                "author": author,
                "url": f"https://commons.wikimedia.org/wiki/File:{wiki_file}",
            }
        )
    return records


def main():
    parser = argparse.ArgumentParser(description="Fetch Wikimedia Commons assets from a JSON manifest.")
    parser.add_argument("--manifest", required=True, help="Path to JSON mapping {local_filename: Wikimedia_Filename}")
    parser.add_argument("--outdir", required=True, help="Target assets/moduleN directory")
    parser.add_argument("--module-label", default="Module", help="Heading label for ATTRIBUTION.md")
    parser.add_argument("--width", type=int, default=1600, help="Requested PNG thumbnail width")
    args = parser.parse_args()

    with open(args.manifest, "r", encoding="utf-8") as f:
        asset_map = json.load(f)

    out_dir = Path(args.outdir)
    records = fetch_wikimedia_batch(asset_map, out_dir, width=args.width)

    attr_file = out_dir.parent / "ATTRIBUTION.md"
    existing = attr_file.read_text(encoding="utf-8") if attr_file.is_file() else "# Asset Attribution\n\n"
    section_hdr = f"## {args.module_label}\n"
    lines = [section_hdr]
    for r in records:
        lines.append(
            f"- `{out_dir.name}/{r['local_name']}` — Source: [{r['wiki_file']}]({r['url']}) | "
            f"License: **{r['license']}** | Author: {r['author']}\n"
        )
    lines.append("\n")

    if section_hdr in existing:
        before, rest = existing.split(section_hdr, 1)
        after = "\n## " + rest.split("\n## ", 1)[1] if "\n## " in rest else ""
        updated = before + "".join(lines) + after.lstrip("\n")
    else:
        updated = existing.rstrip() + "\n\n" + "".join(lines)

    attr_file.write_text(updated, encoding="utf-8")
    print(f"[DONE] Updated {attr_file}")


if __name__ == "__main__":
    main()
