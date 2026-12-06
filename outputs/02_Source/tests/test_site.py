import importlib.util
import json
import re
import subprocess
import sys
import unittest
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / 'site'


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__(convert_charrefs=True)
        self.path = path
        self.elements = []
        self.text = []
        self.feed(path.read_text(encoding='utf-8'))

    def handle_starttag(self, tag, attrs):
        self.elements.append((tag, dict(attrs)))

    def handle_data(self, data):
        self.text.append(data)

    def select(self, tag):
        return [attrs for item, attrs in self.elements if item == tag]


class SiteTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pages = {code: Page(SITE / path) for code, path in (
            ('ru', 'index.html'), ('en', 'en/index.html'), ('kk', 'kk/index.html'))}
        cls.content = json.loads((ROOT / 'content/profile.json').read_text())

    def test_T01_identity_and_unique_heading(self):
        for page in self.pages.values():
            self.assertEqual(len(page.select('h1')), 1)
            self.assertIn('Ruslan', ''.join(page.text))
            self.assertIn('Rakhimov', ''.join(page.text))

    def test_T02_education_and_school(self):
        for code, page in self.pages.items():
            text = ''.join(page.text)
            self.assertIn('Information Systems', text)
            self.assertIn('48', text)
            self.assertIn(self.content['locales'][code]['education']['year'], text)

    def test_T03_learning(self):
        for page in self.pages.values():
            text = ''.join(page.text)
            for name in ('Machine Learning', 'ML System Design', 'Natural Language Processing', 'Architecture Unity Games'):
                self.assertIn(name, text)

    def test_T04_projects_and_source_links(self):
        for page in self.pages.values():
            text = ''.join(page.text)
            for name in self.content['common']['project_names']:
                self.assertIn(name, text)
            hrefs = {a.get('href') for a in page.select('a')}
            for links in self.content['common']['project_links']:
                for _, href in links:
                    self.assertIn(href, hrefs)

    def test_T05_work_and_team_attribution(self):
        for code, page in self.pages.items():
            text = ''.join(page.text)
            for name in ('True Bots', 'Hagaki Party', 'Garden of Dreams'):
                self.assertIn(name, text)
            self.assertIn(self.content['locales'][code]['experience']['intro'], text)

    def test_T07_contact_and_privacy(self):
        for code, page in self.pages.items():
            hrefs = [a.get('href') for a in page.select('a')]
            self.assertIn('mailto:' + self.content['common']['email'], hrefs)
            for link in self.content['common']['links'].values():
                self.assertIn(link, hrefs)

    def test_T08_language_and_metadata(self):
        for code, page in self.pages.items():
            self.assertEqual(page.select('html')[0]['lang'], code)
            self.assertTrue(any(a.get('charset') == 'utf-8' for a in page.select('meta')))
            self.assertTrue(any(a.get('name') == 'description' and a.get('content') for a in page.select('meta')))
            self.assertIn(self.content['locales'][code]['meta']['title'], ''.join(page.text))
        self.assertRegex(''.join(self.pages['kk'].text), '[ӘәҒғҚқҢңӨөҰұҮүҺһІі]')

    def test_T09_all_language_links_resolve(self):
        for page in self.pages.values():
            language_links = [a for a in page.select('a') if 'data-language' in a]
            self.assertEqual({a['data-language'] for a in language_links}, {'ru', 'kk', 'en'})
            self.assertEqual(sum(a.get('aria-current') == 'page' for a in language_links), 1)
            for link in language_links:
                target = (page.path.parent / link['href']).resolve()
                self.assertTrue(target.is_file(), str(target))

    def test_T10_anchors_and_unique_ids(self):
        for page in self.pages.values():
            ids = [a['id'] for _, a in page.elements if 'id' in a]
            self.assertEqual(len(ids), len(set(ids)))
            self.assertTrue({'education', 'projects', 'experience', 'about', 'plans', 'contact'} <= set(ids))
            for link in page.select('a'):
                href = link.get('href', '')
                if href.startswith('#'):
                    self.assertIn(href[1:], ids)

    def test_T12_accessible_landmarks(self):
        for page in self.pages.values():
            self.assertEqual(len(page.select('main')), 1)
            self.assertEqual(len(page.select('header')), 1)
            self.assertEqual(len(page.select('footer')), 1)
            self.assertTrue(any(a.get('href') == '#main' for a in page.select('a')))
            self.assertTrue(all('alt' in image for image in page.select('img')))
            menu = page.select('button')[0]
            self.assertIn('aria-expanded', menu)
            self.assertIn('aria-controls', menu)

    def test_T14_no_private_data_or_external_runtime(self):
        for file in SITE.rglob('*'):
            if file.is_file():
                self.assertNotEqual(file.suffix.lower(), '.pdf')
                if file.suffix.lower() in ('.woff2', '.webp', '.png', '.jpg', '.jpeg', '.ico'):
                    continue
                text = file.read_text(encoding='utf-8')
                self.assertNotRegex(text, r'\+7[\s(-]*\d{3}[\s)-]*\d{3}[\s-]*\d{2}[\s-]*\d{2}')
                self.assertNotRegex(text, r'gh[pousr]_[A-Za-z0-9]{20,}|-----BEGIN .*PRIVATE KEY-----')
        for page in self.pages.values():
            self.assertFalse(page.select('form'))
            for tag in ('script', 'img'):
                for item in page.select(tag):
                    self.assertFalse(urlsplit(item.get('src', '')).netloc)
            for item in page.select('link'):
                if item.get('rel') in ('stylesheet', 'icon'):
                    self.assertFalse(urlsplit(item['href']).netloc)

    def test_T15_asset_budget_and_local_files(self):
        self.assertLess(sum(p.stat().st_size for p in SITE.rglob('*') if p.is_file()), 500_000)
        for page in self.pages.values():
            assets = [a['src'] for a in page.select('script')]
            assets += [a['href'] for a in page.select('link') if a.get('rel') in ('stylesheet', 'icon')]
            for asset in assets:
                self.assertTrue((page.path.parent / unquote(asset)).is_file())

    def test_T16_build_instructions_and_diagrams(self):
        for name in ('README.md', 'AGENTS.md', 'docs/diagrams/components.mmd', 'docs/diagrams/use-cases.mmd'):
            self.assertTrue((ROOT / name).is_file())

    def test_release_respects_actual_content_approval(self):
        result = subprocess.run([sys.executable, str(ROOT / 'tools/build.py'), '--release'], capture_output=True, text=True)
        common = self.content['common']
        if common['approved'] and not common['open_items'] and common['site_url']:
            self.assertEqual(result.returncode, 0, result.stderr)
        else:
            self.assertNotEqual(result.returncode, 0)
            self.assertIn('Release blocked', result.stderr)

    def test_visible_language_labels_match_accessible_names(self):
        for page in self.pages.values():
            for link in page.select('a'):
                if 'data-language' in link:
                    self.assertIn(link['data-language'].upper(), link['aria-label'])

    def test_untrusted_text_and_url_handling(self):
        spec = importlib.util.spec_from_file_location('builder', ROOT / 'tools/build.py')
        builder = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(builder)
        self.assertEqual(builder.escape('<script>"&'), '&lt;script&gt;&quot;&amp;')
        for invalid in ('javascript:alert(1)', 'http://example.org', 'https://user:pass@example.org'):
            with self.assertRaises(ValueError):
                builder.url(invalid)


if __name__ == '__main__':
    unittest.main()
