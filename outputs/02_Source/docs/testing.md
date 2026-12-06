# Testing, Security & Quality

## Automated & Live Verification Summary

- **Unit & Baseline Suite (`unittest`):** 20/20 passed (`FR`/`NFR`/`US` counts, unique IDs, HTML landmarks, UTF-8 + Kazakh glyphs, local asset budget <500 KB, URL escaping, secret/phone exclusion).
- **Browser & Responsive Matrix:** Headless Chromium & WebKit across 3 locales × 4 widths (`375px`, `390px`, `768px`, `1440px`), zero horizontal overflow, zero console/network errors, 18 section-preserving language switches, keyboard skip-link and no-JS navigation.
- **Accessibility (`axe-core` WCAG A/AA):** 0 violations across `/`, `/kk/`, `/en/` on both desktop (`1440×900`) and mobile (`390×844`).
- **Security & Hosted Checks (`https://ruslan.5-222-75-218.sslip.io`):** HTTP->HTTPS `308` redirect, Let's Encrypt TLS, HSTS, `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`, strict CSP, custom `404.html` (`HTTP/2 404`), Git backup (`main`, tag `v1.0.0`).

## Requirements Traceability Matrix

| Test | Criterion | Scope | Result |
| --- | --- | --- | --- |
| T01 | AC-01 | Hero identity, role & single `<h1>` | PASS |
| T02 | AC-02 | KBTU IS (Yr 3, 2024–2028) & School No. 48 | PASS |
| T03 | AC-03 | Courses & certificates (`ML System Design`, MIPT, Unity) | PASS |
| T04 | AC-04 | 4 core ML projects + 5 GitHub repos + HTTPS links | PASS |
| T05 | AC-05 | Experience (`True Bots`, `Hagaki Party`, `Garden of Dreams`) | PASS |
| T06 | AC-06 | Hobby (BJJ), achievements & post-2028 plans | PASS |
| T07 | AC-07 | Public contacts (`mailto:`, TG, LI, GH, HF) & privacy notice | PASS |
| T08 | AC-08 | Complete RU / KK / EN parity, UTF-8 & `<html lang>` | PASS |
| T09 | AC-09 | Language switcher preserves active `#section` | PASS |
| T10 | AC-10 | Sticky navigation, unique anchor IDs & custom `404.html` | PASS |
| T11 | AC-11 | Responsive desktop & mobile layouts without overflow | PASS |
| T12 | AC-12 | Semantic landmarks (`header`, `main`, `footer`), skip-link, `alt` | PASS |
| T13 | AC-13 | WCAG contrast & `axe-core` scan (0 desktop/mobile violations) | PASS |
| T14 | AC-14 | No phone/CV/secrets, strict CSP, no external runtime scripts | PASS |
| T15 | AC-15 | Total site size ~318 KB (<500 KB budget) | PASS |
| T16 | AC-16 | Clean repo (`README.md`, `AGENTS.md`, Mermaid UML, tests) | PASS |
| T17 | AC-17 | Cross-engine (Chromium/WebKit) & JS-disabled usability | PASS |
| T18 | AC-18 | Live HTTPS deployment, TLS, security headers & 404 check | PASS |
