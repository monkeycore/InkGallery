#!/usr/bin/env python3
"""Regenerate the AVIF and WebP thumbnails the gallery serves.

index.html renders each tile as a <picture> that tries AVIF, then WebP, then
the PNG named in the catalog. The AVIF and WebP files are derived from the
full-size image and are NOT listed in the catalog, so that a new content
package -- which ships regenerated catalogs -- cannot drop them.

Run this after adding wallpapers:

    python3 tools/thumbs.py

Missing derived files degrade gracefully (the gallery falls back to the PNG),
but every tile then costs several times as much to load.
"""
import json
import os
import sys
from PIL import Image

SIZE = (300, 400)
AVIF_QUALITY = 60
WEBP_QUALITY = 75

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
catalog = json.load(open(os.path.join(root, "catalog.json")))

written = skipped = 0
for entry in catalog:
    full = os.path.join(root, entry["image"])
    base = os.path.join(root, entry["thumb"])[:-4]
    if not os.path.exists(full):
        print("missing source, skipped: %s" % entry["image"], file=sys.stderr)
        skipped += 1
        continue
    image = Image.open(full).convert("L").resize(SIZE, Image.LANCZOS)
    image.save(base + ".avif", "AVIF", quality=AVIF_QUALITY)
    image.save(base + ".webp", "WEBP", quality=WEBP_QUALITY, method=6)
    written += 1

print("%d thumbnails written, %d skipped" % (written, skipped))
