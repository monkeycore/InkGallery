# InkGallery

Free wallpapers for e-ink readers — Kindle, Kobo, reMarkable and friends.

Literary-inspired and abstract artwork, prepared for electronic paper, plus a
converter that turns your own images into e-paper wallpapers without uploading
them anywhere. No accounts, no advertising, no tracking.

**https://inkgallery.art**

---

## What's in here

A static site. No build step, no dependencies, no framework — open `index.html`
in a browser and it works.

| | |
|---|---|
| `index.html` | The whole app: gallery, filters, i18n and the converter, in ~15 KB of inline HTML/CSS/JS |
| `catalog.json` · `catalog.js` · `catalog.tsv` | The wallpaper catalog, in three formats |
| `images/` | Wallpapers at full size, plus thumbnails in PNG, WebP and AVIF |
| `tools/thumbs.py` | Regenerates the WebP and AVIF thumbnails from the catalog |
| `about` · `legal` · `privacy` · `terms` · `copyright` · `ai-policy` `.html` | Bilingual information pages |
| `_headers` | Security headers for Cloudflare Pages |
| `404.html` · `robots.txt` · `sitemap.xml` · `favicon.svg` · `og-cover.png` | Site plumbing |
| `REVIEW.txt` | Internal record of the rights review |

## How it works

**The gallery** renders from `INK_CATALOG` in `catalog.js`, filtered by category
and a text search across both languages.

Each tile is a `<picture>` that offers AVIF, then WebP, then the PNG named in
the catalog — about 650 KB of thumbnails for a modern browser instead of 1.8 MB,
while the old browsers built into e-readers still get the PNG. The AVIF and WebP
files are derived from the full-size image and deliberately **not** listed in the
catalog, so that a content package shipping regenerated catalogs cannot drop
them. If one is missing the tile falls back to its PNG on error.

**Downloads are generated in your browser.** Picking a device from the dropdown
sets the output size; pressing *Download* loads the full-size PNG, scales it to
that device with a cover crop, quantizes it to the 16 grey levels e-paper
displays, and hands you the result. Nothing is rendered server-side.

**The converter** does the same to an image you supply, with contrast,
brightness, inversion and Floyd–Steinberg dithering. It uses Canvas and a
`blob:` URL — the image never leaves the device.

**Languages** switch client-side between English and Spanish. The choice is not
persisted; there is no storage of any kind.

## Adding a wallpaper

1. Produce the artwork at **1236 × 1648**, 8-bit grayscale, quantized to 16
   levels (multiples of 17). That is the native panel size of a Kindle
   Paperwhite 11 and the 3:4 ratio every supported device crops cleanly from.
2. Save it as `images/<id>.png`, plus a thumbnail `images/<id>-thumb.png`.
3. Add the entry to **all three** catalog files. They are kept in sync by hand,
   so a change to one without the others will drift:

```json
{
  "id": "moby-dick-whale",
  "en": "The white whale",
  "es": "La ballena blanca",
  "category": "literature",
  "collection": "Moby Dick",
  "image": "images/moby-dick-whale.png",
  "thumb": "images/moby-dick-whale-thumb.png",
  "source": "AI-generated",
  "official": false,
  "publication_status": "selected",
  "rights_review": "preliminary visual screening only"
}
```

4. Run `python3 tools/thumbs.py` to generate the WebP and AVIF thumbnails.
   Skipping this does not break the page, but every new tile then loads its
   full PNG.

Categories: `literature`, `horror`, `mystery`, `nature`, `science`, `chess`,
`fantasy`, `romance`, `romantasy`, `minimal`. `collection` is optional and
displayed next to the category. `source` is `AI-generated` or `Procedural`, and
drives the provenance line shown on every tile.

## Rights

The artwork is AI-generated or procedural, unofficial, and claims no publisher
endorsement or licence. Literary references are descriptive. `REVIEW.txt` records
the state of the rights review; `terms.html` covers what you may do with the
downloads, and `copyright.html` explains how to report a concern.

No open-source licence has been chosen for this repository yet, so default
copyright applies to the code and the images.

## Deployment

Cloudflare Pages, served straight from the repository root. `_headers` sets a
restrictive Content-Security-Policy, `nosniff`, `no-referrer` and
`frame-ancestors 'none'`. There is nothing to build and nothing to configure.
