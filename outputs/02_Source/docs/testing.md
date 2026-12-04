# Verification record

Session date: 2026-12-04. Environment: local Python HTTP server at
http://127.0.0.1:8765/. This is not InfinityFree HTTPS evidence.

20 Python checks pass. They cover baseline consistency, factual content presence,
three locales, links, anchors, landmarks, private-data exclusion, local assets,
size budget, instructions, URL escaping and release readiness.

`browser-results.json`: real headless Chromium and WebKit checks. Each engine
tests 3 locales at 375, 390, 768 and 1440px, 18 locale/section transitions,
keyboard skip links, menu/Escape/section focus, assets, computed text contrast
and no-JavaScript navigation. Browser runtime errors are captured separately.
WebKit uses macOS Option+Tab for native link traversal. No Safari application
test or physical-phone test is claimed.

`link-results.json`: 9 external source/profile links returned HTTP 200. This
checks reachability, not project metrics or future link availability.

The agent visually inspected the desktop and Kazakh mobile screenshots. The
computed contrast test is scoped to solid backgrounds and visible text. It is
not a full WCAG conformance audit. Additional axe/Lighthouse results, if present,
are supplementary diagnostics and do not replace manual testing.

## Requirements traceability

| Test | Criterion | Current result |
| --- | --- | --- |
| T01 | AC-01 Introduction | PASS local |
| T02 | AC-02 Education | PASS supplied data; course confirmation pending |
| T03 | AC-03 Selected courses | PASS against supplied CV |
| T04 | AC-04 Projects | PASS content/links; metrics remain CV claims |
| T05 | AC-05 Experience | PASS content and team attribution |
| T06 | AC-06 Personal interests and plans | PENDING owner response |
| T07 | AC-07 Contact and privacy | PASS local; final owner approval pending |
| T08 | AC-08 Three languages | PASS structure and rendering; owner translation review pending |
| T09 | AC-09 Language context | PASS 18 transitions per engine |
| T10 | AC-10 Navigation | PASS both engines |
| T11 | AC-11 Responsive layouts | PASS 24 browser/locale/viewport combinations |
| T12 | AC-12 Accessibility structure | PASS automated structure and keyboard flows |
| T13 | AC-13 Contrast and human usability | Contrast PASS; independent human session PENDING |
| T14 | AC-14 Privacy and security | Local checks PASS; hosted HTTPS PENDING |
| T15 | AC-15 Performance | Local size/assets PASS; Lighthouse is supplementary |
| T16 | AC-16 Maintainability | PASS source, build, docs and history |
| T17 | AC-17 Browser and no-script flows | PASS Chromium and WebKit |
| T18 | AC-18 Hosted release | PENDING InfinityFree deployment |

## Human usability session to perform

Ask one other person to: find the major and school; switch to Kazakh from
Projects; open the Audar source; find a contact. Record date, participant consent
and an anonymous label, device/browser, success or failure, observations, defects,
fixes and the related commit. No participant or teacher feedback is invented.

Forms/authentication tests: not applicable because neither feature exists.

## Supplementary diagnostics

axe scanned all three locales against selected WCAG A/AA rule sets and found
zero violations. Lighthouse local simulated mobile scores were performance 100,
accessibility 100, best practices 100 and SEO 91. Public hosting may differ.
A label/name mismatch was corrected and the public-origin hreflang metadata is
intentionally deferred until the actual HTTPS URL is configured.
