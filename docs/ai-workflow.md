# AI Workflow Summary

- **Tools & dates:** OpenAI Codex Desktop (2026-12-04, Iteration 1) and Google Antigravity (2026-12-06, Iteration 2 redesign, testing & deployment). Free tier / existing access only; no paid subscriptions purchased for this assignment.
- **Context engineering:** Prompts supplied the TSIS #01 PDF requirements, owner CV facts, repository file map, strict privacy exclusions (no phone/CV PDF) and test suite outputs.

| Stage | AI Contribution | Verification |
| --- | --- | --- |
| Planning | `FR`/`NFR`, `US`/`AC` JSON baseline, 2-iteration backlog | `test_baseline.py` |
| Design & Implementation | Static `build.py`, dark editorial `style.css`, RU/KK/EN `profile.json` | `test_site.py` (20 tests) |
| Testing & Debugging | Landmark fix (`R1`), `axe-core` mobile button/wordmark fixes (`R2`), WebKit `Option+Tab` (`R5`) | `axe-core` (0 violations), Chromium/WebKit |
| Deployment | Caddy HTTPS config + systemd cgroup limits (`20%` CPU, `128M` RAM) | Live `curl -I` & TLS check |
