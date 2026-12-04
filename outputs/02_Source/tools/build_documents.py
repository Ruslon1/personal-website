"""Create honest draft submission PDFs from the project's actual evidence."""

import html
import json
import re
import subprocess
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    Image, KeepTogether, PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle,
)


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT.parent
FONT_DIRECTORY = Path('/System/Library/Fonts/Supplemental')
pdfmetrics.registerFont(TTFont('ProjectArial', str(FONT_DIRECTORY / 'Arial.ttf')))
pdfmetrics.registerFont(TTFont('ProjectArialBold', str(FONT_DIRECTORY / 'Arial Bold.ttf')))
pdfmetrics.registerFontFamily('ProjectArial', normal='ProjectArial', bold='ProjectArialBold')

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name='BodyProject', fontName='ProjectArial', fontSize=9.5, leading=14.5, spaceAfter=8, textColor=colors.HexColor('#202622')))
styles.add(ParagraphStyle(name='TitleProject', parent=styles['BodyProject'], fontName='ProjectArialBold', fontSize=28, leading=33, spaceAfter=19, textColor=colors.black))
styles.add(ParagraphStyle(name='HeadingProject', parent=styles['BodyProject'], fontName='ProjectArialBold', fontSize=17, leading=21, spaceBefore=14, spaceAfter=11, keepWithNext=True, textColor=colors.black))
styles.add(ParagraphStyle(name='SubheadingProject', parent=styles['BodyProject'], fontName='ProjectArialBold', fontSize=11, leading=15, spaceBefore=9, spaceAfter=6, keepWithNext=True, textColor=colors.black))
styles.add(ParagraphStyle(name='SmallProject', parent=styles['BodyProject'], fontSize=8, leading=11.5))
styles.add(ParagraphStyle(name='CellProject', parent=styles['BodyProject'], fontSize=8, leading=11, spaceAfter=0))
styles.add(ParagraphStyle(name='HeaderCellProject', parent=styles['CellProject'], fontName='ProjectArialBold', textColor=colors.white))
styles.add(ParagraphStyle(name='TranscriptProject', parent=styles['BodyProject'], fontSize=8.5, leading=12.5, splitLongWords=True))


def paragraph(text, style='BodyProject'):
    value = html.escape(str(text)).replace('\n', '<br/>')
    value = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', value)
    return Paragraph(value, styles[style])


def table(rows, widths):
    cells = [[paragraph(value, 'HeaderCellProject' if index == 0 else 'CellProject') for value in row] for index, row in enumerate(rows)]
    item = Table(cells, colWidths=widths, repeatRows=1, hAlign='LEFT')
    item.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#24344d')),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f0f3f6')]),
        ('GRID', (0, 0), (-1, -1), .5, colors.HexColor('#d9d9d9')),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('RIGHTPADDING', (0, 0), (-1, -1), 8),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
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
                widths = [76, 126, 278]
            elif count == 4:
                widths = [65, 92, 190, 133]
            result.extend([Spacer(1, 6), table(rows, widths), Spacer(1, 12)])
            continue
        if line.startswith('#'):
            level = len(line) - len(line.lstrip('#'))
            result.append(paragraph(line.lstrip('#').strip(), 'HeadingProject' if level == 1 else 'SubheadingProject'))
            index += 1
            continue
        collected = [line]
        index += 1
        while index < len(lines) and lines[index].strip() and not lines[index].startswith(('#', '|', '```')):
            collected.append(lines[index].strip())
            index += 1
        result.append(paragraph(' '.join(collected)))
    return result


def frame(canvas, document):
    width, height = document.pagesize
    canvas.saveState()
    canvas.setFont('ProjectArial', 8)
    canvas.setFillColor(colors.HexColor('#626b72'))
    canvas.drawString(57, height - 33, 'Ruslan Rakhimov / Software Engineering TSIS 01')
    canvas.drawRightString(width - 57, height - 33, 'Local draft / 04 December 2026')
    canvas.setStrokeColor(colors.HexColor('#d9d9d9'))
    canvas.line(57, 43, width - 57, 43)
    canvas.drawString(57, 29, 'Deployment, owner approval and outstanding evidence must be completed before submission')
    canvas.drawRightString(width - 57, 29, str(document.page))
    canvas.restoreState()


def document(path, story):
    doc = SimpleDocTemplate(str(path), pagesize=(595.28, 841.89), rightMargin=57, leftMargin=57,
                            topMargin=59, bottomMargin=60, title=path.stem, author='Ruslan Rakhimov / AI-assisted draft')
    doc.build(story, onFirstPage=frame, onLaterPages=frame)


def read(name):
    return (ROOT / 'docs' / name).read_text(encoding='utf-8')


def main():
    baseline = json.loads(read('requirements.json'))
    browser = json.loads(read('browser-results.json'))
    links = json.loads(read('link-results.json'))
    python_results = json.loads(read('python-results.json'))
    site_size = sum(file.stat().st_size for file in (ROOT / 'site').rglob('*') if file.is_file())
    commit = subprocess.check_output(['git', 'rev-parse', '--short', 'HEAD'], cwd=ROOT, text=True).strip()

    report = [Spacer(1, 30), paragraph('Personal website engineering report', 'TitleProject'),
              paragraph('Ruslan Rakhimov', 'HeadingProject'),
              paragraph('Software Engineering / Teacher Supervised Individual Study 01'),
              paragraph('Information Systems, KBTU / third year as supplied by the owner'),
              Spacer(1, 18), paragraph('Status and purpose', 'SubheadingProject'),
              paragraph('This report documents an implemented and locally tested three-language personal portfolio. It is a working submission draft. Public InfinityFree deployment, final owner review, teacher checkpoint feedback, a human usability session and complete six-exchange AI evidence are not yet complete.'),
              paragraph('The technical goal is a small original website that presents education, selected learning, work and public project evidence. Its audience is the teacher, peers and potential professional collaborators. Every claim comes from the supplied CV or the owner’s explicit message, except clearly labelled pending sections.'),
              paragraph(f'Evidence snapshot commit: {commit}. This is not a final release identifier.'),
              paragraph('Stack: Python standard-library build, semantic HTML, CSS and progressive JavaScript. No production dependencies, database, authentication, forms, tracking or cookies.'),
              paragraph('Delivery constraints', 'SubheadingProject'),
              paragraph('Required public host: free InfinityFree account and free subdomain over HTTPS. No domain, hosting or AI subscription is purchased. Deadline in the assignment: 06 December 2026 at 23:59:59, timezone unspecified.'),
              paragraph('Source records', 'SubheadingProject'),
              paragraph('Assignment: Lesson 14 - Software Engineering - TSIS 01.pdf, especially pages 17–35 and 43–53. Personal source: owner-supplied Ruslan CV.pdf, one page, plus the owner’s name/major/course/school message. The private CV itself is not distributed with the website.'),
              PageBreak(), paragraph('Requirements baseline', 'HeadingProject')]
    for kind, title in [('FR-', 'Functional requirements'), ('NFR-', 'Non-functional requirements')]:
        report.append(paragraph(title, 'SubheadingProject'))
        rows = [['ID / test', 'Requirement', 'Acceptance criterion']]
        for item in baseline['requirements']:
            if item['id'].startswith(kind):
                rows.append([f"{item['id']}\n{item['acceptance_id']} / {item['test_id']}", item['description'], item['acceptance']])
        report.extend([table(rows, [72, 157, 251]), Spacer(1, 12)])
    report.extend([PageBreak(), paragraph('User stories and acceptance criteria', 'HeadingProject')])
    for item in baseline['user_stories']:
        report.extend([paragraph(f"{item['id']}  {item['story']}", 'SubheadingProject'),
                       paragraph(f"Given: {item['given']}\nWhen: {item['when']}\nThen: {item['then']}"),
                       paragraph('Linked criteria: ' + ', '.join(item['acceptance_ids']), 'SmallProject')])
    for name in ['checkpoints.md', 'content-review.md', 'design.md']:
        if name != 'design.md':
            report.append(PageBreak())
        report.extend(markdown(read(name)))
    report.extend([paragraph('Editable diagram sources', 'SubheadingProject'),
                   paragraph('The following Mermaid sources and SVG wireframes are included in 02_Source/docs/diagrams. Their editable originals are part of the submission source.')])
    report.append(PageBreak())
    for name, title in [('use-cases', 'Use-case diagram'), ('components', 'Component diagram')]:
        report.append(paragraph(title, 'SubheadingProject'))
        report.append(Image(str(ROOT / 'docs/diagrams' / (name + '.png')), width=480, height=248))
        report.append(paragraph(f'Editable source: docs/diagrams/{name}.mmd', 'SmallProject'))
    report.extend([PageBreak(), paragraph('Desktop and mobile wireframes', 'HeadingProject')])
    wireframes = Table([[Image(str(ROOT / 'docs/diagrams/wireframe-desktop.png'), width=330, height=247.5),
                         Image(str(ROOT / 'docs/diagrams/wireframe-mobile.png'), width=135, height=422.3)]], colWidths=[345, 135])
    wireframes.setStyle(TableStyle([('VALIGN', (0, 0), (-1, -1), 'TOP'), ('LEFTPADDING', (0, 0), (-1, -1), 0)]))
    report.extend([wireframes, Spacer(1, 15), paragraph('Editable SVG sources are included. Desktop uses two columns; mobile stacks the same information into one column. The enhanced menu collapses only when JavaScript is available.')])
    report.extend([PageBreak(), paragraph('Implementation and multilingual behaviour', 'HeadingProject'),
                   paragraph('The generator validates matching translation structure and escapes all personal strings. It emits Russian at the root, English in en/ and Kazakh in kk/, each with UTF-8, the correct html lang, localized title and description, semantic landmarks, a unique main heading and alternate-language links.'),
                   paragraph('One profile.json stores the shared identity, source URLs and localized content. CSS is shared. JavaScript enhances the mobile menu, focus handling and language links, preserving the current URL fragment. The content and core links still work without JavaScript. No browser storage is used.'),
                   paragraph('The first usable implementation is Git commit 1fa00c8. Later commits retain the actual corrections. The repository stays on local main, with no new branches or worktrees. Generated files are committed for direct static upload.'),
                   paragraph('Public contacts use the CV email, GitHub and LinkedIn. Phone, Telegram, full CV download, grades, documents and home address are excluded. External links stay in the current tab, so the browser Back action remains natural.'),
                   paragraph('Desktop and Kazakh mobile preview', 'SubheadingProject')])
    image_table = Table([[Image(str(OUTPUT / 'preview-desktop.png'), width=335, height=232.64),
                          Image(str(OUTPUT / 'preview-mobile.png'), width=101.4, height=390)]], colWidths=[345, 135])
    image_table.setStyle(TableStyle([('VALIGN', (0, 0), (-1, -1), 'TOP'), ('LEFTPADDING', (0, 0), (-1, -1), 0)]))
    report.append(image_table)
    report.extend([PageBreak(), paragraph('Executed verification', 'HeadingProject'),
                   paragraph(f'{python_results["tests_run"]} Python checks passed. Browser result groups passed: {sum(r["status"] == "PASS" for r in browser["results"])}/{len(browser["results"])}. All {len(links)} external links returned HTTP 200. Local uncompressed website size: {site_size:,} bytes.'),
                   paragraph('Both Chromium and WebKit were executed against the real local server. Layout coverage is 3 locales × 4 widths × 2 engines = 24 combinations. Language testing covers six sections and three locale transitions per engine. Runtime errors were not observed. WebKit uses macOS Option+Tab for link traversal.'),
                   paragraph('These results do not prove hosted HTTPS, physical-device compatibility, perfect translation or a full accessibility conformance audit. Reachable source links do not independently certify the CV’s project metrics.')])
    if (ROOT / 'docs/axe-results.json').exists():
        audits = json.loads(read('axe-results.json'))
        report.append(paragraph('axe automated accessibility scan: ' + '; '.join(f"{a['route']} — {len(a['violations'])} violations in selected WCAG rule sets" for a in audits) + '. Incomplete/manual checks remain in the raw evidence.'))
    if (ROOT / 'docs/lighthouse-results.json').exists():
        lighthouse = json.loads(read('lighthouse-results.json'))
        report.append(paragraph('Local Lighthouse mobile diagnostic: ' + ', '.join(f'{key} {value}/100' for key, value in lighthouse['scores'].items()) + '. This is a local simulated run, not a guarantee for the public host.'))
    report.extend(markdown(read('testing.md')))
    for name in ['review.md', 'ai-workflow.md', 'deployment.md']:
        report.append(PageBreak())
        report.extend(markdown(read(name)))

    reflection = """This project began with an assignment that required a personal website and evidence of an engineering process. The initial plan therefore covered requirements, privacy, design, implementation, testing, review and deployment. The important distinction was between building a visually complete page and producing a submission whose decisions and results could be checked. The present version reaches the local implementation stage, while its launch and some personal-content decisions remain open.

The supplied CV provided project descriptions, technologies, employment history and links to public work. An additional owner message supplied the university major, course and previous school. These sources were enough to build a substantial portfolio without inventing achievements. They also revealed a point requiring clarification: the owner described the third year of study, while the CV listed dates from 2024 to 2028. The site follows the explicit course statement and leaves the dates out until confirmation.

The architecture became simpler during implementation. Instead of relying on JavaScript to replace every translated string at runtime, a small Python generator creates three complete HTML pages from one content source. This keeps the languages consistent and makes the text, metadata and navigation available before scripts run. The trade-off is that editing content requires rebuilding the pages, which is reasonable for a small static portfolio on InfinityFree.

AI assistance helped produce the layout, translations, tests and documentation. Those outputs still required inspection. One measured defect was insufficient contrast for project numbers on light backgrounds. The color was darkened and checked again. Another issue was a test that always expected release validation to fail. It was corrected to reflect the actual content-approval state rather than assuming the project would remain a draft. The multilingual error page was also changed to use a single main heading.

Browser testing introduced a useful distinction between a product defect and a test assumption. A keyboard test initially failed in WebKit because macOS Safari uses Option+Tab to traverse links under its native settings. A focused check showed that the skip link and main-content focus worked with that shortcut. The test was corrected instead of adding redundant tabindex attributes to every anchor. Both browser engines then passed the tested navigation flows.

The remaining work matters to the final claim of completion. A second person must test usability, the owner must review personal details and Kazakh wording, and real teacher feedback must be recorded. The AI evidence also needs complete original exchanges rather than a reconstructed dialogue. Finally, the site must be uploaded to InfinityFree and checked through its actual HTTPS address. The next improvement is to close these evidence gaps and replace this provisional reflection with a final account of the verified launch."""
    count = len(reflection.split())
    (ROOT / 'docs/reflection-draft.txt').write_text(reflection + '\n', encoding='utf-8')
    report.extend([PageBreak(), paragraph('Provisional reflection', 'HeadingProject'),
                   paragraph(f'{count} words. AI-assisted draft for owner review and adaptation. This describes the local prototype, not an already completed public launch.', 'SmallProject')])
    report.extend(paragraph(part.strip()) for part in reflection.split('\n\n'))
    document(OUTPUT / '01_Report.pdf', report)

    evidence = json.loads(read('ai/conversation.json'))
    ai = [paragraph('AI workflow evidence draft', 'TitleProject'),
          paragraph('Available conversation and verification register', 'HeadingProject'),
          paragraph('This file contains an actual available snapshot of user and assistant text plus a workflow register. It does not claim six completed technical exchanges. Original complete prompts and responses for implementation, testing, debugging, refactoring and review must be exported and added before submission.'),
          paragraph('Tool: Codex desktop. Exact model identifier is not visible in the exported conversation. Date: 04 December 2026. Private tool outputs, hidden reasoning and source CV contents are intentionally excluded.'),
          paragraph('First usable code is preserved at Git commit 1fa00c8. The initial user request and available planning response appear below. Source code files and tool activity are not presented as fabricated assistant prose.'),
          *markdown(read('ai-workflow.md')), paragraph('Actual available conversation', 'HeadingProject')]
    for index, turn in enumerate(evidence['turns'], 1):
        ai.append(paragraph(f'Turn {index} / {turn["status"]}', 'SubheadingProject'))
        for message in turn['messages']:
            ai.append(paragraph(f'{message["role"].upper()} {message["phase"]}', 'SubheadingProject'))
            for part in message['text'].split('\n\n'):
                if part.strip():
                    ai.append(paragraph(part, 'TranscriptProject'))
    document(OUTPUT / '03_AI_Evidence.pdf', ai)
    print(f'Created 01_Report.pdf and 03_AI_Evidence.pdf. Reflection: {count} words.')


if __name__ == '__main__':
    main()
