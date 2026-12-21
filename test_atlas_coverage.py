import io
import unittest
from atlas_coverage import LEFT, RIGHT, intersects, summarize


class Coverage(unittest.TestCase):
    def test_boundaries(self):
        for x in (LEFT, RIGHT):
            self.assertTrue(intersects(f'chrX:{x}-{x}'))
            self.assertTrue(intersects(f'chrY:{x}-{x}'))
        self.assertFalse(intersects(f'chr1:{LEFT}-{RIGHT}'))
        self.assertFalse(intersects(f'chrX:1-{LEFT-1}'))
        self.assertTrue(intersects(f'chrX:1-{LEFT-1}', 1))

    def test_invalid(self):
        for region in ('chrX:9-8', 'bad'):
            with self.assertRaises(ValueError):
                intersects(region)
        with self.assertRaises(ValueError):
            summarize(io.StringIO('a,b,c\n'))

    def test_missing_and_labels(self):
        data = ('Parent Gene,smORF Coordinates,Annotation Status,extra\n'
                'LINC03112,,MS,unused\n'
                'ENSG00000289007.2,chrX:1-3000000,RiboCode_SAM,unused\n'
                'LINC031120,chrY:1-3000000,MS,unused\n')
        self.assertEqual(summarize(io.StringIO(data)), dict(
            rows=3, parent_matches=2, mapped=2, missing=1, X=1, Y=1,
            overlap=2, overlap_pad1=2, MS=2, MS_mapped=1, MS_overlap=1))
