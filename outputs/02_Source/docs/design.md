# Software design

Audience: course instructor/TAs, peers and engineering recruiters/collaborators. Visitors need a clear view of Ruslan Rakhimov's KBTU education, ML/NLP and game-engineering projects, team experience, skills, personal interests and safe contact channels in Russian, Kazakh and English.

## Sitemap

Single-page structured portfolio per locale (`/` for Russian, `/kk/` for Kazakh, `/en/` for English) plus `/404.html`:
- `#home` — Hero summary, key metrics, quick profile links
- `#about` — Engineering philosophy, current focus, spoken languages
- `#education` — KBTU BSc timeline, School No. 48, KBTU subjects & external MIPT/girafe-ai courses
- `#projects` — Featured `Audar` card + 3 core ML projects + 5 additional GitHub repositories
- `#experience` — Remote roles at True Bots, Hagaki Party and Garden of Dreams
- `#skills` — Programming languages, Machine Learning and Software Engineering stacks
- `#life` / `#plans` — Hobby (BJJ), key achievements and post-2028 career/Master's plans
- `#contact` — Email, Telegram, LinkedIn, GitHub, Hugging Face and privacy notice

## Architecture and data flow

`content/profile.json` -> `tools/build.py --release` -> static HTML (`site/index.html`, `site/kk/index.html`, `site/en/index.html`, `site/404.html`) -> Caddy / Apache static web root.
Shared `assets/style.css` implements a dark editorial palette (`#0d0e11` charcoal background, `#ff8a3d` warm amber accent, responsive CSS Grid). `assets/app.js` provides progressive enhancement only (mobile menu toggle, `Escape` close, active section highlight via `IntersectionObserver`, and section hash preservation across language switches).

## Decisions and trade-offs

ADR-01 Static HTML generator (`Python 3` stdlib) over SPA frameworks: zero runtime npm dependencies, ~320 KB total site weight including fonts and WebP artwork, works identically on a resource-limited VPS and on InfinityFree shared hosting. Trade-off: content edits require re-running `python3 tools/build.py`.

ADR-02 Pre-rendered locale directories (`/`, `/kk/`, `/en/`) over client-side `?lang=` injection: each language has native `<html lang>`, localized `<title>` and `<meta description>`, canonical/hreflang tags, and full readability with JavaScript disabled.

ADR-03 Self-hosted variable fonts (`Inter` and `JetBrains Mono`, SIL OFL 1.1) and strict CSP (`default-src 'self'`): eliminates external Google Fonts requests, improves privacy and guarantees Cyrillic + Kazakh glyph coverage (`Ә, Ғ, Қ, Ң, Ө, Ұ, Ү, І`).

ADR-04 No contact form or cosmetic login: avoids unnecessary personal-data collection and matches the assignment rule that cosmetic logins without a real threat model receive no credit.

## Wireframes and UML

Editable Mermaid UML diagrams (`use-cases.mmd`, `components.mmd`) and SVG wireframes (`wireframe-desktop.svg`, `wireframe-mobile.svg`) are stored in `docs/diagrams/`. Reused open-source font assets (`Inter`, `JetBrains Mono`) are licensed under SIL Open Font License 1.1.
