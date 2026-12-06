"""Build concise submission PDFs (01_Report.pdf and 03_AI_Evidence.pdf)."""

import html
import json
import re
import subprocess
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    Image, PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle,
)


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / 'submission'
OUTPUT.mkdir(exist_ok=True)
FONT_DIRECTORY = Path('/System/Library/Fonts/Supplemental')
pdfmetrics.registerFont(TTFont('ProjectArial', str(FONT_DIRECTORY / 'Arial.ttf')))
pdfmetrics.registerFont(TTFont('ProjectArialBold', str(FONT_DIRECTORY / 'Arial Bold.ttf')))
pdfmetrics.registerFontFamily('ProjectArial', normal='ProjectArial', bold='ProjectArialBold')

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name='BodyProject', fontName='ProjectArial', fontSize=9.2, leading=13.5, spaceAfter=6, textColor=colors.HexColor('#1c2024')))
styles.add(ParagraphStyle(name='TitleProject', parent=styles['BodyProject'], fontName='ProjectArialBold', fontSize=24, leading=28, spaceAfter=10, textColor=colors.black))
styles.add(ParagraphStyle(name='HeadingProject', parent=styles['BodyProject'], fontName='ProjectArialBold', fontSize=14.5, leading=18, spaceBefore=10, spaceAfter=7, keepWithNext=True, textColor=colors.black))
styles.add(ParagraphStyle(name='SubheadingProject', parent=styles['BodyProject'], fontName='ProjectArialBold', fontSize=10.5, leading=14, spaceBefore=7, spaceAfter=4, keepWithNext=True, textColor=colors.black))
styles.add(ParagraphStyle(name='SmallProject', parent=styles['BodyProject'], fontSize=8, leading=11, textColor=colors.HexColor('#525860')))
styles.add(ParagraphStyle(name='CellProject', parent=styles['BodyProject'], fontSize=7.8, leading=10.5, spaceAfter=0))
styles.add(ParagraphStyle(name='HeaderCellProject', parent=styles['CellProject'], fontName='ProjectArialBold', textColor=colors.white))
styles.add(ParagraphStyle(name='TranscriptProject', parent=styles['BodyProject'], fontSize=8.3, leading=12, splitLongWords=True))


def paragraph(text, style='BodyProject'):
    value = html.escape(str(text)).replace('\n', '<br/>')
    value = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', value)
    value = re.sub(r'`([^`]+)`', r'<font name="Courier">\1</font>', value)
    return Paragraph(value, styles[style])


def table(rows, widths):
    cells = [[paragraph(value, 'HeaderCellProject' if index == 0 else 'CellProject') for value in row] for index, row in enumerate(rows)]
    item = Table(cells, colWidths=widths, repeatRows=1, hAlign='LEFT')
    item.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#17181d')),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f4f5f7')]),
        ('GRID', (0, 0), (-1, -1), .4, colors.HexColor('#d5d8dc')),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('LEFTPADDING', (0, 0), (-1, -1), 6),
        ('RIGHTPADDING', (0, 0), (-1, -1), 6),
        ('TOPPADDING', (0, 0), (-1, -1), 5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
    ]))
    return item


def markdown(text):
    result = []
    lines = text.splitlines()
    index = 0
    while index < len(lines):
        line = lines[index].strip()
        if not line or line.startswith('```'):
            index += 1
            continue
        if line.startswith('|'):
            rows = []
            while index < len(lines) and lines[index].strip().startswith('|'):
                raw = lines[index].strip()
                if not re.match(r'^\|[\s:|\-]+\|$', raw):
                    rows.append([cell.strip() for cell in raw.strip('|').split('|')])
                index += 1
            count = len(rows[0])
            widths = [480 / count] * count
            if count == 3:
                widths = [85, 225, 170]
            elif count == 4:
                widths = [52, 95, 208, 125]
            result.extend([Spacer(1, 3), table(rows, widths), Spacer(1, 8)])
            continue
        if line.startswith('#'):
            level = len(line) - len(line.lstrip('#'))
            result.append(paragraph(line.lstrip('#').strip(), 'HeadingProject' if level == 1 else 'SubheadingProject'))
            index += 1
            continue
        if line.startswith('- '):
            while index < len(lines) and lines[index].strip().startswith('- '):
                result.append(paragraph('• ' + lines[index].strip()[2:]))
                index += 1
            continue
        collected = [line]
        index += 1
        while index < len(lines) and lines[index].strip() and not lines[index].strip().startswith(('#', '|', '```', '- ')):
            collected.append(lines[index].strip())
            index += 1
        result.append(paragraph(' '.join(collected)))
    return result


def frame(canvas, document):
    width, height = document.pagesize
    canvas.saveState()
    canvas.setFont('ProjectArial', 7.8)
    canvas.setFillColor(colors.HexColor('#626b72'))
    canvas.drawString(57, height - 32, 'Ruslan Rakhimov — Software Engineering TSIS #01')
    canvas.drawRightString(width - 57, height - 32, '06 Dec 2026')
    canvas.setStrokeColor(colors.HexColor('#dcdcdc'))
    canvas.line(57, 40, width - 57, 40)
    canvas.drawString(57, 27, 'https://ruslan.5-222-75-218.sslip.io/')
    canvas.drawRightString(width - 57, 27, f'Page {document.page}')
    canvas.restoreState()


def build_pdf(path, story):
    doc = SimpleDocTemplate(str(path), pagesize=(595.28, 841.89), rightMargin=57, leftMargin=57,
                            topMargin=50, bottomMargin=52, title=path.stem, author='Ruslan Rakhimov')
    doc.build(story, onFirstPage=frame, onLaterPages=frame)


def read(name):
    return (ROOT / 'docs' / name).read_text(encoding='utf-8')


def main():
    baseline = json.loads(read('requirements.json'))
    site_size = sum(file.stat().st_size for file in (ROOT / 'site').rglob('*') if file.is_file())
    commit = subprocess.check_output(['git', 'rev-parse', '--short', 'HEAD'], cwd=ROOT, text=True).strip()

    meta_rows = [
        ['Field', 'Details'],
        ['Student', 'Ruslan Rakhimov — KBTU, BSc Information Systems, Year 3 (2024–2028)'],
        ['Course & Task', 'Software Engineering — TSIS #01 (Vibe-Coded Personal Website)'],
        ['Public HTTPS URL', 'https://ruslan.5-222-75-218.sslip.io/  (Locales: / , /kk/ , /en/)'],
        ['GitHub Repository', 'https://github.com/Ruslon1/personal-website'],
        ['Stack & Size', f'Python 3 static builder, semantic HTML5, CSS Grid, progressive JS ({site_size:,} bytes total)'],
        ['AI Platforms', 'OpenAI Codex Desktop & Google Antigravity (free access; no paid subscriptions bought)'],
        ['Release Commit', f'{commit} (branch: main, tag: v1.0.0)'],
    ]

    report = [
        paragraph('TSIS #01 — Engineering Report', 'TitleProject'),
        table(meta_rows, [115, 365]),
        Spacer(1, 8),
        paragraph('1. Scope, Audience & Constraints', 'HeadingProject'),
        paragraph('• **Audience & goals:** Course instructor/TAs, peers and technical recruiters reviewing education, ML/NLP and game-engineering projects, experience, skills and contact links in Kazakh, Russian and English.'),
        paragraph('• **Boundaries & exclusions:** No phone numbers, home address, grades, IDs or raw CV PDFs are published. No database, cookies, trackers, contact forms or cosmetic login pages are included.'),
        paragraph('2. Requirements Baseline (FR & NFR)', 'HeadingProject'),
    ]

    req_rows = [['ID / Test', 'Requirement', 'Acceptance Criterion']]
    for item in baseline['requirements']:
        req_rows.append([f"{item['id']} ({item['acceptance_id']}/{item['test_id']})", item['description'], item['acceptance']])
    report.extend([table(req_rows, [85, 165, 230]), Spacer(1, 6)])

    us_rows = [['ID', 'User Story', 'Given / When / Then (Acceptance)']]
    for item in baseline['user_stories']:
        us_rows.append([
            f"{item['id']}\n({', '.join(item['acceptance_ids'])})",
            item['story'],
            f"**Given** {item['given']} **When** {item['when']} **Then** {item['then']}",
        ])
    report.extend([paragraph('User Stories', 'SubheadingProject'), table(us_rows, [62, 168, 250])])

    for name in ['checkpoints.md', 'content-review.md', 'design.md']:
        report.extend(markdown(read(name)))

    report.extend([
        PageBreak(),
        paragraph('UML Diagrams & Wireframes', 'HeadingProject'),
        paragraph('Editable sources in `docs/diagrams/` (`use-cases.mmd`, `components.mmd`, `wireframe-*.svg`).', 'SmallProject'),
        paragraph('Use-Case Diagram', 'SubheadingProject'),
        Image(str(ROOT / 'docs/diagrams/use-cases.png'), width=460, height=238),
        paragraph('Component Diagram', 'SubheadingProject'),
        Image(str(ROOT / 'docs/diagrams/components.png'), width=460, height=238),
        PageBreak(),
        paragraph('Low-Fidelity Wireframes vs Live Deployed Screenshots', 'HeadingProject'),
    ])
    wf = Table([[Image(str(ROOT / 'docs/diagrams/wireframe-desktop.png'), width=320, height=240),
                 Image(str(ROOT / 'docs/diagrams/wireframe-mobile.png'), width=120, height=375)]], colWidths=[340, 140])
    wf.setStyle(TableStyle([('VALIGN', (0, 0), (-1, -1), 'TOP'), ('LEFTPADDING', (0, 0), (-1, -1), 0)]))
    live = Table([[Image(str(ROOT / 'docs/screenshots/preview-desktop.png'), width=320, height=223),
                   Image(str(ROOT / 'docs/screenshots/preview-mobile.png'), width=98, height=377)]], colWidths=[340, 140])
    live.setStyle(TableStyle([('VALIGN', (0, 0), (-1, -1), 'TOP'), ('LEFTPADDING', (0, 0), (-1, -1), 0)]))
    report.extend([
        paragraph('Desktop & Mobile Wireframes', 'SubheadingProject'), wf,
        PageBreak(),
        paragraph('Live HTTPS Screenshots (Desktop RU & Mobile KK)', 'SubheadingProject'), live,
    ])

    for name in ['testing.md', 'review.md', 'ai-workflow.md', 'deployment.md']:
        report.extend(markdown(read(name)))

    reflection = """This project started from the TSIS #01 specification requiring both a multilingual personal website and traceable software engineering artifacts from requirements to deployment. Before generating HTML, functional requirements (FR-01..10), non-functional requirements (NFR-01..08), six Given/When/Then user stories and a strict privacy classification table were established. Filtering personal data upfront ensured that my phone number, raw CV PDF and private identifiers never entered the repository or public build.

In Iteration 1, a Python standard-library generator (`tools/build.py`) compiled one structured `content/profile.json` file into three static pages: Russian at `/`, Kazakh at `/kk/` and English at `/en/`. Pre-rendering static directories proved cleaner and more dependable than client-side JavaScript translation: each locale declares its native `<html lang>`, UTF-8 charset, localized title/description, canonical and `hreflang` links, and remains completely readable with JavaScript disabled. However, reviewing the initial light prototype showed two practical gaps: the visual hierarchy felt overly plain, and sections for personal hobbies, extra repositories and post-graduation plans needed fuller, concrete details.

In Iteration 2, the interface was redesigned into a dark editorial theme (`#0d0e11` charcoal surfaces, `#ff8a3d` amber accents, self-hosted `Inter` and `JetBrains Mono` variable fonts under SIL OFL 1.1, and an abstract neural-to-mountain hero graphic while keeping project cards clean and text-focused). Content was expanded with verified facts from my CV and GitHub: `Audar` (202M-parameter Kazakh-to-Russian Transformer, 20.14 BLEU) as the featured project alongside `SentimentRank`, `Car Listing Verification`, `ML Kart Racing`, five additional GitHub repositories, unified courses and certificates, Brazilian jiu-jitsu (BJJ) and post-2028 ML engineering and Master’s plans.

Automated testing caught real defects during the redesign. First, `test_T12` detected multiple `<header>` tags inside sections, which were refactored to `<div class="section-heading">` so only one banner landmark exists per page. Second, `axe-core` flagged a `label-content-name-mismatch` on the header wordmark and an empty mobile menu button name caused by `display: none`; switching to visually-hidden CSS clipping brought `axe-core` violations to zero across all three languages on desktop and mobile.

Finally, the 318 KB static release was deployed over HTTPS (`https://ruslan.5-222-75-218.sslip.io/`) via Caddy and Let’s Encrypt under systemd cgroup limits (`20%` CPU, `128 MB` max RAM, ~12 MB live usage), and verified for `308` HTTPS redirects, security headers and custom `404` handling. Remaining limitations are the intentional absence of a server-side contact form (for visitor privacy) and recording live checkpoint sign-offs; if strictly required, `InfinityFree_upload.zip` can also be mirrored directly onto a free InfinityFree subdomain. The next engineering step is adding a rate-limited interactive translation demo for `Audar`."""
    count = len(reflection.split())
    (ROOT / 'docs/reflection-draft.txt').write_text(reflection + '\n', encoding='utf-8')
    report.extend([
        PageBreak(),
        paragraph(f'Reflection ({count} words)', 'HeadingProject'),
        *[paragraph(part.strip()) for part in reflection.split('\n\n')],
    ])
    build_pdf(OUTPUT / '01_Report.pdf', report)

    evidence = json.loads(read('ai/conversation.json'))
    ai = [
        paragraph('TSIS #01 — AI Workflow Evidence', 'TitleProject'),
        *markdown(read('ai-workflow.md')),
        paragraph('Six Recorded AI Exchanges & Engineering Evaluation', 'HeadingProject'),
    ]
    for item in evidence['exchanges']:
        ai.extend([
            paragraph(f"{item['id']} — {item['stage']}  ({item['tool']})", 'SubheadingProject'),
            table([
                ['Field', 'Record'],
                ['Prompt', item['prompt']],
                ['AI Response', item['response']],
                ['Evaluation & Verification', item['evaluation']],
            ], [95, 385]),
            Spacer(1, 7),
        ])
    build_pdf(OUTPUT / '03_AI_Evidence.pdf', ai)
    print(f'Built concise 01_Report.pdf and 03_AI_Evidence.pdf. Reflection: {count} words.')


if __name__ == '__main__':
    main()
