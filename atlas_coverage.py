"""Count published S1 annotations only. Accept the full CSV or its three-column projection."""
import csv
import json
import re
import sys

FIELDS = ('Parent Gene', 'smORF Coordinates', 'Annotation Status')
LABELS = {'LINC03112', 'ENSG00000289007', 'ENSG00000292360', 'LOC101928092'}
# NCBI Gene 101928092, GRCh38.p14, inclusive on both X and Y.
LEFT, RIGHT = 2566029, 2609167


def intersects(region, padding=0):
    match = re.fullmatch(r'chr(\w+):(\d+)-(\d+)', region)
    if not match:
        raise ValueError('Unrecognized interval')
    chrom, start, end = match.groups()
    start, end = int(start), int(end)
    if start > end:
        raise ValueError('Reversed interval')
    return chrom in ('X', 'Y') and start <= RIGHT + padding and end >= LEFT - padding


def summarize(stream):
    reader = csv.DictReader(stream)
    if not set(FIELDS).issubset(reader.fieldnames or []):
        raise ValueError('Missing annotation columns')
    counts = dict.fromkeys(('rows', 'parent_matches', 'mapped', 'missing', 'X', 'Y',
                            'overlap', 'overlap_pad1', 'MS', 'MS_mapped', 'MS_overlap'), 0)
    for row in reader:
        gene, region, status = (row[k].strip() for k in FIELDS)
        if status not in ('MS', 'RiboCode_SAM'):
            raise ValueError('Unknown annotation class')
        ms = status == 'MS'
        counts['rows'] += 1
        counts['MS'] += ms
        counts['parent_matches'] += bool(set(re.findall(r'[A-Z0-9_]+', gene.upper())) & LABELS)
        if not region:
            counts['missing'] += 1
            continue
        hit = intersects(region)
        counts['mapped'] += 1
        counts['MS_mapped'] += ms
        counts['overlap'] += hit
        counts['MS_overlap'] += hit and ms
        counts['overlap_pad1'] += intersects(region, 1)
        for chrom in ('X', 'Y'):
            counts[chrom] += region.startswith('chr' + chrom + ':')
    return counts


if __name__ == '__main__':
    with open(sys.argv[1], encoding='utf-8-sig', newline='') as source:
        print(json.dumps(summarize(source), indent=2, sort_keys=True))
