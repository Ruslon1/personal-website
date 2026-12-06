# Agentic Code Review

Code was reviewed against requirements, security, accessibility and maintainability using OpenAI Codex Desktop and Google Antigravity, then verified with `unittest`, `axe-core` and Puppeteer/Playwright.

| ID | Decision | Finding | Action & Evidence |
| --- | --- | --- | --- |
| R1 | Accepted | Nested `<header>` inside sections caused 8 banner landmarks instead of 1 (`T12`). | Replaced inner section headers with `<div class="section-heading">`; `T12` passes. |
| R2 | Accepted | `axe-core` flagged `label-content-name-mismatch` on `.wordmark` and `button-name` on mobile `.menu-toggle` (`display:none` hid text). | Removed redundant `aria-label` and switched to visually-hidden CSS `clip-path`; `axe-core` reports 0 violations on desktop & mobile. |
| R3 | Accepted | Release test previously hardcoded an expected failure, breaking once content was approved. | Updated test to assert exit code dynamically from `approved` and `site_url`. |
| R4 | Accepted | Translated `404.html` originally rendered three `<h1>` tags. | Consolidated into one `<h1>404</h1>` with localized `<section lang="..."><h2>` blocks. |
| R5 | Corrected | WebKit `Tab` test initially reported no focused link; root cause was macOS WebKit requiring `Option+Tab` for link traversal. | Updated browser test to use WebKit's native `Option+Tab` shortcut instead of altering HTML. |
| R6 | Rejected | Suggestion to add `tabindex="0"` to every `<a>` tag to force focus order. | Rejected: native `<a href>` elements are already focusable; redundant `tabindex` harms maintainability. |
