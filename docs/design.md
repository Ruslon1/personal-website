# Software Design & Architecture

## Sitemap & Locale Routing

Pre-rendered static pages: `/` (Russian), `/kk/` (Kazakh), `/en/` (English), `/404.html`.
Shared section anchors on every locale: `#home` -> `#about` -> `#education` -> `#projects` -> `#experience` -> `#skills` -> `#life` (`#plans`) -> `#contact`.

## Architecture, Language Switching & Storage

- **Pipeline:** `content/profile.json` -> `tools/build.py --release` -> static HTML (`site/`) -> Caddy / Apache web root.
- **Presentation & progressive JS:** `assets/style.css` (dark editorial `#0d0e11` + `#ff8a3d`, responsive CSS Grid); `assets/app.js` handles mobile drawer, `Escape` key, active section highlight (`IntersectionObserver`) and preserves URL `#hash` across language links. Full content works without JS.
- **Storage:** Zero database, cookies or `localStorage`; all portfolio data is compiled at build time.

## Design Decisions & Trade-offs

- **ADR-01 Static Python stdlib generator vs SPA framework:** Zero runtime dependencies and ~318 KB total weight; portable across limited VPS and InfinityFree. *Trade-off:* content edits require running `build.py`.
- **ADR-02 Pre-rendered `/`, `/kk/`, `/en/` vs client `?lang=`:** Native `<html lang>`, localized `<title>`/meta, `hreflang` and no-JS support. *Trade-off:* 3 HTML files instead of 1.
- **ADR-03 Self-hosted `woff2` fonts (SIL OFL 1.1) + strict CSP (`default-src 'self'`):** Eliminates third-party CDN tracking and guarantees Kazakh Cyrillic glyphs. *Trade-off:* +147 KB local font files.
- **ADR-04 Direct contact links vs contact form / cosmetic login:** Avoids storing visitor PII and complies with the rule against cosmetic authentication.
