"""Import the user's reviewed workbook; never infer disputed migration digits."""
import argparse
import hashlib
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]


def read_workbook(path, expected):
    import openpyxl
    rows = list(openpyxl.load_workbook(path, read_only=True, data_only=True).active.iter_rows(values_only=True))
    formulas = list(openpyxl.load_workbook(path, read_only=True, data_only=False).active.iter_rows(values_only=True))
    approved, review, pairs = [], [], []
    for number, (row, formula) in enumerate(zip(rows[7:], formulas[7:]), 8):
        legacy, identity, digit, migrated, status = (row[i] for i in (4, 6, 8, 9, 10))
        assert re.fullmatch(r'[2-9]\d{6}', str(legacy)), (number, legacy)
        pairs.append((identity, legacy))
        if status == 'Review provider':
            assert migrated is None and digit is None
            review.append(dict(id=identity, legacy=legacy, reason=status))
            continue
        assert status == 'Prefix sources agree', (number, status)
        assert str(digit) in ('3', '5', '6', '7', '8')
        assert formula[9] == f'="+63 2 "&I{number}&E{number}'
        assert migrated == '+63 2 ' + str(digit) + legacy
        approved.append(dict(id=identity, legacy=legacy, tel='+632'+str(digit)+legacy,
                             provider=row[7], note=row[12]))
    assert len(pairs) == len(set(pairs)) == 247
    assert set(pairs) == {(r[5], r[3]) for r in expected}
    assert len(approved) == 245 and len(review) == 2
    return dict(source=Path(path).name, sha256=hashlib.sha256(Path(path).read_bytes()).hexdigest(),
                note='Historical migration; active line unverified. User-reviewed workbook; not facility confirmation.',
                approved=approved, review=review)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('workbook', type=Path)
    parser.add_argument('--expected', type=Path, required=True)
    parser.add_argument('--output', type=Path, default=ROOT/'data/locator/reviewed-phone-migrations.json')
    args = parser.parse_args()
    data = read_workbook(args.workbook, json.loads(args.expected.read_text()))
    args.output.write_text(json.dumps(data, ensure_ascii=False, indent=2)+'\n')
    print(f"Approved {len(data['approved'])} numbers / {len({r['id'] for r in data['approved']})} IDs; review {len(data['review'])}")


if __name__ == '__main__':
    main()
