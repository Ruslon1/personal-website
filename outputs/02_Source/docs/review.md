# Agent code review

Reviewer: the Codex agent working in this chat. This is a documented self-review,
not a claim that a separate human or independent model reviewed the project.
Criteria: requirements, factual accuracy, privacy, security, accessibility and
maintainability. Review concerns were verified against code and real browsers.

| ID | Disposition | Finding and evidence | Result |
| --- | --- | --- | --- |
| R1 | Accepted | Project numbers used #747d75 at 23px. Browser-computed contrast was 3.53 on the blue card and 3.96 on paper, below 4.5 for normal text. | Changed to #59635f; browser contrast checks pass. |
| R2 | Accepted | The release test always expected failure, so future owner approval would make a valid release fail the test. | Test now derives the expected outcome from actual approval and open-item state. |
| R3 | Accepted | The translated 404 document contained three h1 headings. | One shared 404 h1 with translated h2 sections. |
| R4 | Corrected | Initial WebKit Tab test reported no focused link. It could be misread as broken keyboard support. A focused follow-up using macOS Safari's Option+Tab selected the skip link and Enter focused main. | Corrected the test to the browser's native traversal shortcut; did not alter working anchor semantics. |
| R5 | Rejected remedy | Adding tabindex=0 to every anchor would not address Safari's native preference and would duplicate native link semantics. | Retained href anchors, visible focus and the existing skip link. Verified both engines. |
| R6 | Accepted | A supplementary Lighthouse check found that language accessible names omitted the visible RU/KK/EN labels. | Included visible codes in their accessible names and added a regression check. |

SEO follow-up: relative head hreflang URLs were removed from the local draft.
The builder emits absolute URLs when the real public site_url is supplied, which
is required for release. Added a valid robots.txt. The local SEO score improved
from 82 to 91; a real public-domain check is still required.

Additional design review: the early plan used a ?lang runtime switch. Generated
locale pages were accepted instead because metadata and core content remain
available without JavaScript. No-script flows pass in both engines.

Security review found no forms, authentication, secrets, third-party runtime
requests or public CV. Content strings are escaped, external source URLs must use
HTTPS, and CSP disables connections, objects and form submission. HTTPS itself,
server headers, the hosted custom 404 and hosting limitations remain unverified.

Limitations: local tests and this review do not replace owner translation review,
an independent human usability session or a public-hosting check. The complete
six AI transcript exchanges remain an evidence requirement.
