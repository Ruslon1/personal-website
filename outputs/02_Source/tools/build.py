"""Generate a portable, dependency-free, multilingual static website."""

import argparse
import html
import json
from pathlib import Path
from urllib.parse import urlsplit


ROOT = Path(__file__).resolve().parents[1]
LANGUAGES = {'ru': 'Русский', 'kk': 'Қазақша', 'en': 'English'}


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


def heading(data):
    return (f'<div class="section-heading"><p class="eyebrow">{escape(data["label"])}</p>'
            f'<h2>{lines(data["title"])}</h2>'
            f'<p class="section-intro">{escape(data["intro"])}</p></div>')


def external(href, label, class_name='text-link'):
    return f'<a class="{class_name}" href="{url(href)}">{escape(label)} <span aria-hidden="true">↗</span></a>'


def render(locale, data, common):
    prefix = '' if locale == 'ru' else '../'
    ui, hero = data['ui'], data['hero']
    nav = ''.join(f'<a href="#{key}">{escape(label)}</a>' for key, label in data['nav'].items())
    languages = ''.join(
        f'<a href="{locale_path(locale, code)}" lang="{code}" hreflang="{code}" '
        f'aria-label="{code.upper()} — {name}" data-language="{code}"'
        + (' aria-current="page"' if code == locale else '')
        + f'>{code.upper()}</a>'
        for code, name in LANGUAGES.items()
    )
    alternates = ''
    if common['site_url']:
        origin = url(common['site_url'].rstrip('/'))
        alternates = ''.join(f'<link rel="alternate" hreflang="{code}" href="{origin}/{"" if code == "ru" else code + "/"}">' for code in LANGUAGES)
    education = data['education']
    courses = ''.join(
        f'<li><div><h4>{escape(item["name"])}</h4><p>{escape(item["description"])}</p></div>'
        f'<span class="course-source">{escape(item["source"])}</span></li>'
        for item in education['courses']
    )
    projects = ''
    for index, project in enumerate(data['projects']['items']):
        links = ''.join(external(link, label) for label, link in common['project_links'][index])
        projects += f'''<article class="project-card project-{index + 1}">
          <div class="project-top"><span class="eyebrow">{escape(project['category'])}</span><span class="project-index">0{index + 1}</span></div>
          <h3>{escape(common['project_names'][index])}</h3>
          <p class="project-description">{escape(project['description'])}</p>
          <div class="project-result"><strong>{escape(project['metric'])}</strong><span>{escape(project['detail'])}</span></div>
          <p class="stack">{escape(common['project_stacks'][index])}</p>
          <div class="project-bottom"><span>{escape(project['date'])}</span><div class="project-links">{links}</div></div>
        </article>'''
    experience = ''.join(
        f'''<article class="experience-item"><div class="experience-meta"><span class="timeline-dot" aria-hidden="true"></span><h3>{escape(item['company'])}</h3><p>{escape(item['period'])}</p></div>
        <div><p class="role">{escape(item['role'])}</p><p>{escape(item['text'])}</p>{external(item['link'], item['link_label'])}</div></article>'''
        for item in data['experience']['items']
    )
    about, contact, footer = data['about'], data['contact'], data['footer']
    skills = ''.join(f'<li>{escape(skill)}</li>' for skill in common['skills'])
    draft = '' if common['approved'] else f'<p class="draft-note">{escape(ui["draft"])}</p>'
    return f'''<!doctype html>
<html lang="{locale}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="{escape(data['meta']['description'])}">
  <meta name="color-scheme" content="light">
  <meta name="theme-color" content="#f7f7f2">
  <meta http-equiv="Content-Security-Policy" content="default-src 'self'; style-src 'self'; script-src 'self'; img-src 'self'; font-src 'self'; connect-src 'none'; object-src 'none'; base-uri 'none'; form-action 'none'">
  <meta name="referrer" content="strict-origin-when-cross-origin">
  <title>{escape(data['meta']['title'])}</title>
  {alternates}
  <link rel="icon" href="{prefix}assets/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="{prefix}assets/style.css">
  <script src="{prefix}assets/app.js" defer></script>
</head>
<body>
  <a class="skip-link" href="#main">{escape(ui['skip'])}</a>
  <header class="site-header">
    <div class="header-inner container">
      <a class="wordmark" href="#home" aria-label="ruslan rakhimov. — {escape(ui['home'])}"><span class="monogram" aria-hidden="true">rr.</span><span>ruslan rakhimov<span class="wordmark-dot">.</span></span></a>
      <nav class="main-nav" id="main-navigation" aria-label="{escape(ui['menu'])}">{nav}</nav>
      <nav class="language-switch" aria-label="{escape(ui['language'])}">{languages}</nav>
      <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="main-navigation" data-open-label="{escape(ui['menu'])}" data-close-label="{escape(ui['close'])}" hidden><span class="menu-label">{escape(ui['menu'])}</span><span class="menu-icon" aria-hidden="true"></span></button>
    </div>
  </header>
  <main id="main" tabindex="-1">
    <section class="hero container" id="home" aria-labelledby="hero-title">
      <div class="hero-copy"><p class="eyebrow hero-role">{escape(hero['eyebrow'])}</p><h1 id="hero-title">{lines(hero['title'])}</h1><p class="hero-intro">{escape(hero['intro'])}</p>
      <div class="hero-actions"><a class="button button-primary" href="#projects">{escape(hero['primary'])}<span aria-hidden="true">↗</span></a><a class="button button-secondary" href="#contact">{escape(hero['secondary'])}<span aria-hidden="true">↗</span></a></div>
      <p class="hero-location"><span class="small-square" aria-hidden="true"></span>{escape(hero['location'])}</p>{draft}</div>
      <div class="hero-visual" aria-hidden="true"><div class="visual-top"><span>{escape(hero['research'])}</span><span>2026 / 01</span></div><p class="visual-field">{escape(hero['field'])}</p><div class="translation-art"><span class="language-letter letter-kk">Қ</span><span class="art-connector">↗</span><span class="language-letter letter-ru">Я</span></div><div class="model-stat"><strong>202<span>M</span></strong><span>{escape(hero['model'])}</span></div><div class="visual-bottom"><strong>{escape(hero['pair'])}</strong><p>{escape(hero['caption'])}</p></div><span class="visual-registration">RR—001</span></div>
      <div class="hero-foot"><span>{escape(hero['note'])}</span><a href="#education">{escape(hero['scroll'])}<span aria-hidden="true">↓</span></a></div>
    </section>
    <section class="section education-section" id="education"><div class="container">{heading(education)}<div class="education-grid"><div class="education-profile"><div class="university-mark" aria-hidden="true">KBTU<span>EDUCATION</span></div><h3>{escape(education['university'])}</h3><p class="degree">{escape(education['degree'])}</p><p>{escape(education['year'])}</p><div class="school"><p class="eyebrow">{escape(education['school_label'])}</p><h3>{escape(education['school'])}</h3><p>{escape(education['school_place'])}</p></div></div><div class="learning"><h3>{escape(education['learning'])}</h3><ul class="course-list">{courses}</ul></div></div></div></section>
    <section class="section projects-section" id="projects"><div class="container">{heading(data['projects'])}<div class="project-grid">{projects}</div></div></section>
    <section class="section experience-section" id="experience"><div class="container">{heading(data['experience'])}<div class="experience-list">{experience}</div></div></section>
    <section class="section about-section" id="about"><div class="container"><div class="about-grid"><div><p class="eyebrow">{escape(about['label'])}</p><h2>{lines(about['title'])}</h2><p class="section-intro">{escape(about['text'])}</p><p class="spoken-languages">{escape(about['languages'])}</p></div><div class="skills"><h3>{escape(about['skills'])}</h3><ul>{skills}</ul></div></div><div class="personal-grid"><article><span class="personal-number" aria-hidden="true">01</span><h3>{escape(about['achievement_title'])}</h3><p>{escape(about['achievement'])}</p></article><article><span class="personal-number" aria-hidden="true">02</span><h3>{escape(about['personal_title'])}</h3><p>{escape(about['personal'])}</p></article><article id="plans"><span class="personal-number" aria-hidden="true">03</span><h3>{escape(about['plans_title'])}</h3><p>{escape(about['plans'])}</p></article></div></div></section>
    <section class="section contact-section" id="contact"><div class="container contact-grid"><div><p class="eyebrow">{escape(contact['label'])}</p><h2>{lines(contact['title'])}</h2><p class="section-intro">{escape(contact['text'])}</p></div><div class="contact-details"><a class="email-link" href="mailto:{escape(common['email'])}" aria-label="{escape(contact['email'])}: {escape(common['email'])}">{escape(common['email'])}<span aria-hidden="true">↗</span></a><div class="social-links">{external(common['links']['github'], 'GitHub')}{external(common['links']['linkedin'], 'LinkedIn')}</div><div class="privacy"><h3>{escape(contact['privacy_title'])}</h3><p>{escape(contact['privacy'])}</p></div></div></div></section>
  </main>
  <footer class="site-footer"><div class="container footer-inner"><p>© 2026 {escape(footer['name'])}</p><p>{escape(footer['built'])}</p><a href="#home">{escape(ui['back'])} ↑</a></div></footer>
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
        f'<section lang="{code}"><h2>{escape(content["ui"]["not_found"])}</h2><p>{escape(content["ui"]["not_found_text"])}</p><a href="/{"" if code == "ru" else code + "/"}">{LANGUAGES[code]}</a></section>'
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
    print('Built RU, KK, EN and 404. ' + ('Release approved.' if release else 'Draft: content review remains required.'))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--release', action='store_true')
    build(parser.parse_args().release)
