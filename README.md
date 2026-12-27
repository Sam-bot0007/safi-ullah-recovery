# AH Breakdown Recovery website

- `site/` is the finished website. Upload its contents to any host.
- `src/config.json` holds the business facts (phone, WhatsApp, domain, town, areas, hours).
- After changing it, run `python3 src/build.py`. Once `domain` is set, this also adds canonical links, the share image and `sitemap.xml`.
- `logo/` has the logo as SVG and PNG, for light and dark backgrounds, plus the icon.

Colours: black and purple, set at the top of `site/assets/site.css`.

Photos: Unsplash (Haberdoedas) and Pexels, free licences. Other companies' names were removed. Replace with the client's own photos when available.

## Live copy

`docs/` is the public build. Rebuild it with `./src/live.sh https://the-address`, then copy `dist/` into `docs/`.
