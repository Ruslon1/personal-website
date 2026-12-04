# Project instructions

Build an original static personal website for TSIS 01. Use English for code and
comments. Communicate with the owner in Russian. Work in local main, without
branches or worktrees. Test and commit every logical step.

Keep the architecture small: Python standard-library build, HTML, CSS and a small
JavaScript enhancement. No runtime dependencies, analytics, cookies, database,
authentication, contact forms or paid services.

Commands, run from this directory:

```sh
python3 tools/build.py
python3 -m unittest discover -s tests -v
python3 -m http.server 8765 --bind 127.0.0.1 --directory site
python3 tools/build.py --release
```

Use content/profile.json as the single source of personal website content.
Never invent personal claims, grades, hobbies, feedback or test results.
Never copy private source documents into the public site. Publish no phone,
address, identifiers, credentials or certificates containing private details.
Keep full Kazakh, Russian and English versions, semantic HTML, keyboard access,
responsive layouts, local assets and language links that preserve the section.
Release requires owner-approved content and actual deployment evidence.
