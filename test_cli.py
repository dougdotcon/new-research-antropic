import unittest
from xml.etree import ElementTree
from audit import report, ROOT
from figures import render


class TestReport(unittest.TestCase):
    def test_cc29(self):
        self.assertEqual(report(4,4,0,15,3), (ROOT/'REPORT.md').read_text(encoding='utf8'))
        self.assertIn('0.00077399381',report(4,4,0,15,3))

    def test_other_groups(self):
        self.assertIn('0.16666667',report(2,2,0,2))
        self.assertIn('-100.00',report(0,2,2,2))

    def test_invalid(self):
        for args in [(0,0,1,2), (3,2,1,1), (0,1,1,1,0)]:
            with self.assertRaises(ValueError):
                report(*args)

    def test_chart(self):
        svg = render()
        self.assertEqual((ROOT/'sensitivity.svg').read_text(encoding='utf8'),svg)
        self.assertTrue(ElementTree.fromstring(svg).tag.endswith('svg'))
        self.assertIn('77.5 pp',svg)
