# Ruslan Rakhimov personal website

Original three-language portfolio for Software Engineering TSIS 01. Static HTML
is generated from one content file. The public site has no runtime dependencies,
database, analytics or contact form and sets no cookies. The host may use its own
technical cookies. Python 3.10+ is sufficient to build.

## Local development

Run commands from this directory:

```sh
python3 tools/build.py
python3 -m unittest discover -s tests -v
python3 -m http.server 8765 --bind 127.0.0.1 --directory site
```

Open http://127.0.0.1:8765/. Russian is the root page. English and Kazakh use
`en/index.html` and `kk/index.html`. Language links retain the current section.
The content and navigation work without JavaScript.

## Editing and release

Edit `content/profile.json`, rebuild and test. Templates live in `tools/build.py`.
CSS and progressive enhancements live in `site/assets/`. Generated HTML is
committed so the website can be uploaded directly to InfinityFree.

Before release, resolve every content question in `docs/content-review.md`, set
the actual content approval flag and public HTTPS site_url in profile.json,
and run `python3 tools/build.py --release`.
Upload **only the contents of site/** into the hosting web root, usually
`htdocs`. Do not upload CV, documentation, tests or source history.
Enable HTTPS, test the hosted website and complete `../04_Demo.txt`.

## Evidence and limitations

See `docs/requirements.json`, `docs/testing.md`, `docs/checkpoints.md`,
`docs/ai-workflow.md` and `docs/review.md`. Draft submission documents explicitly
distinguish verified work from outstanding owner, teacher and hosting steps.
The local repository has no remote until the owner chooses one.

Optional browser tests use Playwright, installed separately for development.
Run `node tools/browser-check.mjs http://127.0.0.1:8765 browser-results` after
installing its Chromium and WebKit engines. These packages are never uploaded.
PDF generation uses ReportLab and the documented macOS Arial font paths.
Presentation generation uses the Codex-provided Artifact Tool runtime and
finalizer environment variables specified at the end of its builder script.

## License and attribution

The layout, CSS, HTML templates and decorative SVG are original work produced
with AI assistance for this project. No third-party code, fonts, photographs or
icons are distributed. System fonts are used. Personal content and linked works
remain owned by their respective owners. No redistribution license is granted
to personal material. Sources and content decisions are in `docs/content-review.md`.
