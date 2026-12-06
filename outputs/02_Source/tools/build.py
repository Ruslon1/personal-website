"""Generate a portable, dependency-free, multilingual static website."""

import argparse
import html
import json
from pathlib import Path
from urllib.parse import urlsplit


ROOT = Path(__file__).resolve().parents[1]
LANGUAGES = {'ru': 'Русский', 'kk': 'Қазақша', 'en': 'English'}
SECTIONS = ('about', 'education', 'projects', 'experience', 'life', 'contact')
ARROW = '<span class="arrow" aria-hidden="true">↗</span>'


def escape(value):
    return html.escape(str(value), quote=True)


def lines(value):
    return '<br>'.join(escape(part) for part in value.split('\n'))


def url(value):
    parsed = urlsplit(value)
    if parsed.scheme != 'https' or not parsed.netloc or parsed.username or parsed.password:
        raise ValueError(f'Expected a public HTTPS URL: {value}')
    return escape(value)


def shape(value):
    if isinstance(value, dict):
        return {key: shape(item) for key, item in value.items()}
    if isinstance(value, list):
        return [shape(item) for item in value]
    if not isinstance(value, str) or not value.strip():
        raise ValueError('Every localized text must be a non-empty string')
    return 'text'


def locale_path(current, target):
    prefix = '' if current == 'ru' else '../'
    return prefix + ('index.html' if target == 'ru' else f'{target}/index.html')


def external(href, label, class_name='text-link'):
    return f'<a class="{class_name}" href="{url(href)}" rel="noopener">{escape(label)}{ARROW}</a>'


def heading(data, title_id):
    intro = f'<p class="section-intro">{escape(data["intro"])}</p>' if 'intro' in data else ''
    return (f'<div class="section-heading"><p class="eyebrow">{escape(data["label"])}</p>'
            f'<h2 id="{title_id}">{lines(data["title"])}</h2>{intro}</div>')


def bullets(items, class_name='bullets'):
    return f'<ul class="{class_name}">' + ''.join(f'<li>{escape(item)}</li>' for item in items) + '</ul>'


def section(key, class_name, body):
    return (f'<section class="section {class_name}" id="{key}" aria-labelledby="{key}-title">'
            f'<div class="container">{body}</div></section>')


def render_hero(data, common, prefix):
    hero = data['hero']
    stats = ''.join(f'<li><strong>{escape(s["value"])}</strong><span>{escape(s["label"])}</span></li>' for s in hero['stats'])
    links = common['links']
    quick = ''.join(external(href, label, 'chip') for label, href in (
        ('GitHub', links['github']), ('LinkedIn', links['linkedin']),
        ('Telegram', links['telegram']), ('Hugging Face', links['huggingface'])))
    return f'''<section class="hero" id="home" aria-labelledby="hero-title">
      <img class="hero-art" src="{prefix}assets/img/hero.webp" alt="{escape(hero['art_alt'])}" width="1600" height="893" fetchpriority="high">
      <div class="container hero-inner">
        <div class="hero-copy">
          <p class="eyebrow">{escape(hero['eyebrow'])}</p>
          <h1 id="hero-title">{lines(hero['title'])}</h1>
          <p class="hero-intro">{escape(hero['intro'])}</p>
          <div class="hero-actions"><a class="button button-primary" href="#projects">{escape(hero['primary'])}<span aria-hidden="true">→</span></a><a class="button button-ghost" href="#contact">{escape(hero['secondary'])}</a></div>
          <p class="hero-meta"><span class="pulse" aria-hidden="true"></span>{escape(hero['location'])}<span class="sep" aria-hidden="true">/</span><a href="mailto:{escape(common['email'])}">{escape(common['email'])}</a></p>
          <div class="chips">{quick}</div>
        </div>
        <ul class="stats">{stats}</ul>
      </div>
    </section>'''


def render_about(data):
    about = data['about']
    return section('about', 'about-section', f'''<div class="split">{heading(about, 'about-title')}
      <div class="about-body"><p class="lead">{escape(about['text'])}</p>
        <div class="about-cards"><article class="card"><h3>{escape(about['now_title'])}</h3>{bullets(about['now'])}</article>
        <article class="card"><h3>{escape(about['languages_title'])}</h3><p>{escape(about['languages'])}</p></article></div>
      </div></div>''')


def course_list(items, with_links=False):
    out = ''
    for item in items:
        link = external(item['link'], item['link_label']) if with_links else ''
        out += (f'<li class="course"><div class="course-head"><h4>{escape(item["name"])}</h4>'
                f'<span class="tag">{escape(item["source"])}</span></div>'
                f'<p>{escape(item["description"])}</p>{link}</li>')
    return f'<ul class="course-list">{out}</ul>'


def render_education(data):
    edu = data['education']
    return section('education', 'education-section', f'''{heading(edu, 'education-title')}
      <div class="education-grid">
        <div class="timeline">
          <article class="timeline-item current"><span class="dot" aria-hidden="true"></span><p class="period">{escape(edu['period'])}</p>
            <h3>{escape(edu['university'])}</h3><p class="degree">{escape(edu['degree'])}</p><p class="muted">{escape(edu['year'])}</p></article>
          <article class="timeline-item"><span class="dot" aria-hidden="true"></span><p class="period">{escape(edu['school_label'])}</p>
            <h3>{escape(edu['school'])}</h3><p class="muted">{escape(edu['school_place'])}</p></article>
        </div>
        <div class="learning">
          <h3 class="sub">{escape(edu['kbtu_title'])}</h3>{course_list(edu['kbtu_courses'], True)}
          <h3 class="sub">{escape(edu['external_title'])}</h3>{course_list(edu['courses'])}
        </div>
      </div>''')


def render_projects(data, common, ui):
    proj = data['projects']
    cards = ''
    for index, item in enumerate(proj['items']):
        links = ''.join(external(href, label) for label, href in common['project_links'][index])
        featured = index == 0
        badge = f'<span class="badge">{escape(ui["featured"])}</span>' if featured else ''
        cards += f'''<article class="project{' project-featured' if featured else ''}">
          <div class="project-top"><span class="eyebrow">{escape(item['category'])}</span>{badge}</div>
          <h3>{escape(common['project_names'][index])}</h3>
          <p class="project-description">{escape(item['description'])}</p>
          <div class="project-metric"><strong>{escape(item['metric'])}</strong><span>{escape(item['detail'])}</span></div>
          {bullets(item['points'], 'bullets small')}
          <p class="stack">{escape(common['project_stacks'][index])}</p>
          <div class="project-bottom"><span class="muted">{escape(item['date'])}</span><div class="project-links">{links}</div></div>
        </article>'''
    repos = ''.join(
        f'<li><a href="{url(href)}" rel="noopener"><span class="repo-name">{escape(name)}{ARROW}</span>'
        f'<span class="repo-text">{escape(text)}</span><span class="tag">{escape(stack)}</span></a></li>'
        for (name, href, stack), text in zip(common['more_repos'], proj['more'])
    )
    return section('projects', 'projects-section', f'''{heading(proj, 'projects-title')}
      <div class="project-grid">{cards}</div>
      <div class="more"><h3 class="sub">{escape(proj['more_title'])}</h3><ul class="repo-list">{repos}</ul>
      {external(common['links']['github'], 'github.com/Ruslon1')}</div>''')


def render_experience(data):
    exp = data['experience']
    items = ''.join(
        f'''<article class="job"><div class="job-meta"><p class="period">{escape(item['period'])}</p><p class="role">{escape(item['role'])}</p></div>
        <div class="job-body"><h3>{escape(item['company'])}</h3><p>{escape(item['text'])}</p>{bullets(item['points'], 'bullets small')}{external(item['link'], item['link_label'])}</div></article>'''
        for item in exp['items']
    )
    return section('experience', 'experience-section', f'{heading(exp, "experience-title")}<div class="jobs">{items}</div>')


def render_skills(data, common):
    skills = data['skills']
    groups = ''.join(
        f'<article class="card"><h3>{escape(skills[key])}</h3><ul class="pills">'
        + ''.join(f'<li>{escape(skill)}</li>' for skill in common['skills'][key]) + '</ul></article>'
        for key in ('code', 'ml', 'se')
    )
    return (f'<section class="section skills-section" id="skills" aria-labelledby="skills-title"><div class="container">'
            f'{heading(skills, "skills-title")}<div class="skill-grid">{groups}</div></div></section>')


def render_life(data):
    life = data['life']
    return section('life', 'life-section', f'''{heading(life, 'life-title')}
      <div class="life-grid">
        <article class="card card-accent"><span class="card-index" aria-hidden="true">01</span><h3>{escape(life['hobby_title'])}</h3><p>{escape(life['hobby'])}</p></article>
        <article class="card"><span class="card-index" aria-hidden="true">02</span><h3>{escape(life['achievement_title'])}</h3>{bullets(life['achievements'], 'bullets small')}</article>
        <article class="card" id="plans"><span class="card-index" aria-hidden="true">03</span><h3>{escape(life['plans_title'])}</h3><p>{escape(life['plans'])}</p></article>
      </div>''')


def render_contact(data, common):
    contact, links = data['contact'], common['links']
    rows = ''.join(
        f'<li><span class="muted">{escape(label)}</span>{external(href, text)}</li>'
        for label, href, text in (
            ('Telegram', links['telegram'], '@rusloner'),
            ('LinkedIn', links['linkedin'], 'in/ruslon'),
            ('GitHub', links['github'], 'Ruslon1'),
            ('Hugging Face', links['huggingface'], 'rruslan1'),
        ))
    return section('contact', 'contact-section', f'''<div class="contact-grid">
      <div>{heading(contact, 'contact-title')}<p class="section-intro">{escape(contact['text'])}</p>
        <a class="email-link" href="mailto:{escape(common['email'])}" aria-label="{escape(contact['email'])}: {escape(common['email'])}">{escape(common['email'])}{ARROW}</a></div>
      <div><ul class="link-table">{rows}</ul>
        <div class="privacy"><h3>{escape(contact['privacy_title'])}</h3><p>{escape(contact['privacy'])}</p></div></div>
    </div>''')


def render(locale, data, common):
    prefix = '' if locale == 'ru' else '../'
    ui = data['ui']
    nav = ''.join(f'<a href="#{key}">{escape(data["nav"][key])}</a>' for key in SECTIONS)
    languages = ''.join(
        f'<a href="{locale_path(locale, code)}" lang="{code}" hreflang="{code}" '
        f'aria-label="{code.upper()} — {name}" data-language="{code}"'
        + (' aria-current="page"' if code == locale else '')
        + f'>{code.upper()}</a>'
        for code, name in LANGUAGES.items()
    )
    head_links = ''
    if common['site_url']:
        origin = url(common['site_url'].rstrip('/'))
        head_links = ''.join(f'<link rel="alternate" hreflang="{code}" href="{origin}/{"" if code == "ru" else code + "/"}">' for code in LANGUAGES)
        head_links += f'<link rel="canonical" href="{origin}/{"" if locale == "ru" else locale + "/"}">'
    meta = data['meta']
    return f'''<!doctype html>
<html lang="{locale}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(meta['title'])}</title>
  <meta name="description" content="{escape(meta['description'])}">
  <meta name="color-scheme" content="dark">
  <meta name="theme-color" content="#0d0e11">
  <meta property="og:title" content="{escape(meta['title'])}">
  <meta property="og:description" content="{escape(meta['description'])}">
  <meta property="og:type" content="website">
  <meta http-equiv="Content-Security-Policy" content="default-src 'self'; style-src 'self'; script-src 'self'; img-src 'self'; font-src 'self'; connect-src 'none'; object-src 'none'; base-uri 'none'; form-action 'none'">
  <meta name="referrer" content="strict-origin-when-cross-origin">
  {head_links}
  <link rel="icon" href="{prefix}assets/favicon.svg" type="image/svg+xml">
  <link rel="preload" href="{prefix}assets/fonts/inter-latin.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="{prefix}assets/style.css">
  <script src="{prefix}assets/app.js" defer></script>
</head>
<body>
  <a class="skip-link" href="#main">{escape(ui['skip'])}</a>
  <header class="site-header">
    <div class="header-inner container">
      <a class="wordmark" href="#home"><span class="monogram" aria-hidden="true">RR</span><span class="wordmark-text">Ruslan Rakhimov</span></a>
      <nav class="main-nav" id="main-navigation" aria-label="{escape(ui['menu'])}">{nav}</nav>
      <nav class="language-switch" aria-label="{escape(ui['language'])}">{languages}</nav>
      <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="main-navigation" data-open-label="{escape(ui['menu'])}" data-close-label="{escape(ui['close'])}" hidden><span class="menu-label">{escape(ui['menu'])}</span><span class="menu-icon" aria-hidden="true"></span></button>
    </div>
  </header>
  <main id="main" tabindex="-1">
    {render_hero(data, common, prefix)}
    {render_about(data)}
    {render_education(data)}
    {render_projects(data, common, ui)}
    {render_experience(data)}
    {render_skills(data, common)}
    {render_life(data)}
    {render_contact(data, common)}
  </main>
  <footer class="site-footer"><div class="container footer-inner"><p>© 2026 {escape(data['footer']['name'])}</p><p class="muted">{escape(data['footer']['built'])}</p><a href="#home">{escape(ui['back'])} ↑</a></div></footer>
</body>
</html>
'''


def build(release=False):
    document = json.loads((ROOT / 'content/profile.json').read_text(encoding='utf-8'))
    common, locales = document['common'], document['locales']
    if set(locales) != set(LANGUAGES):
        raise ValueError('Russian, Kazakh and English are required')
    expected = shape(locales['ru'])
    for code, content in locales.items():
        if shape(content) != expected:
            raise ValueError(f'Incomplete translation structure: {code}')
    if release and (not common['approved'] or common['open_items'] or not common['site_url']):
        raise ValueError('Release blocked: owner approval, content questions or public HTTPS URL are outstanding')
    for code, content in locales.items():
        directory = ROOT / 'site' / ('' if code == 'ru' else code)
        directory.mkdir(parents=True, exist_ok=True)
        (directory / 'index.html').write_text(render(code, content, common), encoding='utf-8')
    error_text = ''.join(
        f'<section lang="{code}"><h2>{escape(content["ui"]["not_found"])}</h2><p>{escape(content["ui"]["not_found_text"])}</p><a class="text-link" href="/{"" if code == "ru" else code + "/"}">{LANGUAGES[code]} →</a></section>'
        for code, content in locales.items()
    )
    (ROOT / 'site/404.html').write_text(
        '<!doctype html><html lang="ru"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width, initial-scale=1">'
        '<meta name="robots" content="noindex"><title>404 — Ruslan Rakhimov</title>'
        '<link rel="stylesheet" href="/assets/style.css"></head><body>'
        f'<main class="error-page container"><h1>404</h1>{error_text}</main></body></html>',
        encoding='utf-8',
    )
    print('Built RU, KK, EN and 404. ' + ('Release approved.' if release else 'Draft build.'))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--release', action='store_true')
    try:
        build(parser.parse_args().release)
    except ValueError as error:
        raise SystemExit(str(error))
