# Ruslan Rakhimov — Personal Website (TSIS #01)

Multilingual personal portfolio (`RU` / `KK` / `EN`) built for KBTU Software Engineering — Teacher-Supervised Individual Study #01.

- **Live HTTPS URL:** https://ruslan.5-222-75-218.sslip.io/
  - Russian: https://ruslan.5-222-75-218.sslip.io/
  - Kazakh: https://ruslan.5-222-75-218.sslip.io/kk/
  - English: https://ruslan.5-222-75-218.sslip.io/en/
- **Complete Source & Docs (`02_Source`):** [`outputs/02_Source/`](outputs/02_Source/)
  - Static generator & PDF builders: [`outputs/02_Source/tools/`](outputs/02_Source/tools/)
  - Single localized data source: [`outputs/02_Source/content/profile.json`](outputs/02_Source/content/profile.json)
  - Built static site: [`outputs/02_Source/site/`](outputs/02_Source/site/)
  - Editable Mermaid UML & SVG wireframes: [`outputs/02_Source/docs/diagrams/`](outputs/02_Source/docs/diagrams/)
  - Automated unit & site tests: [`outputs/02_Source/tests/`](outputs/02_Source/tests/)
- **Submission Deliverables:** [`outputs/01_Report.pdf`](outputs/01_Report.pdf), [`outputs/03_AI_Evidence.pdf`](outputs/03_AI_Evidence.pdf), [`outputs/04_Demo.txt`](outputs/04_Demo.txt)

## Local Build & Tests

```sh
cd outputs/02_Source
python3 tools/build.py --release
python3 -m unittest discover -s tests -v
python3 -m http.server 8765 --bind 127.0.0.1 --directory site
```

## License & Attribution

HTML templates, original CSS (`style.css`), progressive JS (`app.js`), build scripts and SVG/WebP assets are original work created for this project (MIT License for source code; personal biographical content remains owned by Ruslan Rakhimov). Self-hosted variable fonts (`Inter` and `JetBrains Mono`) are distributed under the **SIL Open Font License 1.1**.
