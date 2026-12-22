"""Check the reported lengths of S1 rows missing coordinates. No sequence inputs required."""
import csv
from decimal import Decimal
import json
import sys


def summarize(stream):
    rows = csv.DictReader(stream)
    required = {'smORF Coordinates', 'Microprotein Length'}
    if not required.issubset(rows.fieldnames or []):
        raise ValueError('Missing required columns')
    total = 0
    lengths = []
    for row in rows:
        total += 1
        if row['smORF Coordinates'].strip():
            continue
        n = Decimal(row['Microprotein Length'])
        if not n.is_finite() or n <= 0 or n != int(n):
            raise ValueError('Expected a positive whole length')
        lengths.append(int(n))
    return dict(rows=total, unmapped=len(lengths), lengths=sorted(lengths),
                at_most_42=sum(n <= 42 for n in lengths))


if __name__ == '__main__':
    with open(sys.argv[1], encoding='utf-8-sig', newline='') as source:
        print(json.dumps(summarize(source), sort_keys=True))
