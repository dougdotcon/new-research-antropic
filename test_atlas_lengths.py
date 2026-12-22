import io
import unittest
from atlas_lengths import summarize


class LengthTests(unittest.TestCase):
    header = 'smORF Coordinates,Microprotein Length\n'

    def test_boundary_and_mapped_exclusion(self):
        result = summarize(io.StringIO(self.header + 'mapped,42\n,41\n,42.0\n,43\n'))
        self.assertEqual(result, dict(rows=4, unmapped=3, lengths=[41,42,43], at_most_42=2))

    def test_invalid(self):
        for n in ['0', '42.2', 'NaN']:
            with self.assertRaises(ValueError):
                summarize(io.StringIO(self.header + ',' + n + '\n'))

    def test_columns(self):
        with self.assertRaises(ValueError):
            summarize(io.StringIO('wrong,header\n'))
