import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class BaselineTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.baseline = json.loads((ROOT / 'docs/requirements.json').read_text())
        cls.requirements = cls.baseline['requirements']

    def test_required_counts(self):
        self.assertGreaterEqual(sum(r['id'].startswith('FR-') for r in self.requirements), 8)
        self.assertGreaterEqual(sum(r['id'].startswith('NFR-') for r in self.requirements), 6)
        self.assertGreaterEqual(len(self.baseline['user_stories']), 6)

    def test_unique_traceability_ids(self):
        for key in ('id', 'acceptance_id', 'test_id'):
            ids = [r[key] for r in self.requirements]
            self.assertEqual(len(ids), len(set(ids)))

    def test_story_criteria_exist(self):
        criteria = {r['acceptance_id'] for r in self.requirements}
        for story in self.baseline['user_stories']:
            self.assertTrue(set(story['acceptance_ids']) <= criteria)
            for field in ('given', 'when', 'then'):
                self.assertTrue(story[field].strip())

    def test_source_has_no_private_cv(self):
        self.assertFalse(list(ROOT.rglob('*CV.pdf')))


if __name__ == '__main__':
    unittest.main()
