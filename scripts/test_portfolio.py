import unittest
from xml.etree import ElementTree as ET

from dashboard import render
from metrics import collect


class PortfolioTests(unittest.TestCase):
    def test_pagination_and_filters(self):
        repo = dict(id=1, private=False, fork=False, language="SQL",
                    stargazers_count=2, forks_count=1)
        pages = {1: [repo] * 100, 2: [
            dict(repo, id=2, language=None), dict(repo, id=3, fork=True),
            dict(repo, id=4, private=True)]}
        result = collect(pages.__getitem__)
        result.pop("date")
        self.assertEqual(result, dict(repositories=2, stars=4, forks=2, languages=1))

    def test_invalid_snapshot(self):
        for value in ([], {"message": "rate limited"}):
            with self.assertRaises(ValueError):
                collect(lambda page: value)

    def test_render(self):
        output = render(dict(date="A&B", repositories=1234, languages=2, stars=0, forks=1))
        labels = list(ET.fromstring(output).itertext())
        self.assertIn("1,234", labels)
        self.assertIn("A&B UTC", labels)
        self.assertIn("0", labels)
