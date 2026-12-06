# Ruslan Rakhimov — Personal Website

Multilingual personal portfolio (`RU` / `KK` / `EN`) built with a zero-dependency Python 3 static generator, semantic HTML5, custom dark editorial CSS and progressive JavaScript.

- **Live HTTPS Website:** https://ruslan.5-222-75-218.sslip.io/
  - Russian: https://ruslan.5-222-75-218.sslip.io/
  - Kazakh: https://ruslan.5-222-75-218.sslip.io/kk/
  - English: https://ruslan.5-222-75-218.sslip.io/en/

## Repository Structure

```text
content/profile.json       Single localized data source (RU, KK, EN)
site/                      Generated static website ready for Caddy / Nginx / InfinityFree
tools/build.py             Static HTML generator (--release validates approval & HTTPS URL)
tools/build_documents.py   Report & AI-evidence PDF generator
tools/browser-check.mjs    Optional Playwright cross-engine check
tests/                     Automated unit, HTML, accessibility & baseline tests
docs/                      Requirements, design, Mermaid UML & SVG wireframes, review & test logs
```

## Build, Test & Local Preview

Requires Python 3.10+ (standard library only for the site build and test suite):

```sh
python3 tools/build.py --release
python3 -m unittest discover -s tests -v
python3 -m http.server 8765 --bind 127.0.0.1 --directory site
```

Open `http://127.0.0.1:8765/` (`/`, `/kk/`, `/en/`). Language links preserve the active section anchor (`#projects`, `#experience`, etc.), and all content remains accessible without JavaScript.

## Deployment

Upload or rsync only the contents of `site/` to your web root (e.g. `/var/www/ruslan-portfolio/` on Caddy/Nginx or `htdocs/` on InfinityFree). Never upload private documents, credentials or build scripts to the web root.

## License & Attribution

- **Source code, templates, CSS (`site/assets/style.css`), JS (`site/assets/app.js`), SVG diagrams and artwork (`hero.webp`):** original work created for this project under the MIT License; personal biographical text and linked external works remain owned by Ruslan Rakhimov and their respective authors.
- **Self-hosted variable fonts (`Inter` and `JetBrains Mono` in `site/assets/fonts/`):** licensed under the **SIL Open Font License 1.1**.
