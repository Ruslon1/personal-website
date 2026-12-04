# Software design

Audience: teacher, peers and potential collaborators or employers. Visitors need
to understand the owner's education, skills, work and interests and find a safe
contact method. Scope is one personal portfolio with three equivalent languages.

## Sitemap

Home; education and selected learning; projects; experience; interests and
achievements; future plans; contact and privacy. Each locale has stable matching
section IDs. Russian lives at /, English at /en/ and Kazakh at /kk/.

## Architecture and data flow

content/profile.json -> tools/build.py -> three static HTML pages -> InfinityFree.
Shared CSS controls layout. JavaScript only enhances the menu and language links.
No database, user input processing, authentication or persistent client storage.
Relative links work at both a domain root and a directory prefix. All personal
strings are HTML-escaped during generation. External URLs are validated.

## Decisions and trade-offs

ADR-01 Static HTML instead of a runtime framework: deployable on InfinityFree,
small and readable, no production packages. Content changes require rebuilding.

ADR-02 Separate generated locale pages instead of client-side content injection:
correct page language and metadata before JavaScript, readable without scripts,
shareable language URLs. Three output pages are generated from one source.
This deliberately improves the planning proposal's ?lang runtime approach.

ADR-03 No form or login: a public professional contact meets the actual need.
This avoids storing personal messages or pretending to offer access control.

ADR-04 Original typographic design and CSS illustration: avoids undisclosed photo
rights and invented identity imagery. A portrait can be added after permission.

## Wireframes

See editable SVG desktop and mobile wireframes in diagrams/. These are layout
specifications, not screenshots of completed testing. The Mermaid sources are
the editable UML evidence. No third-party components are reused.
