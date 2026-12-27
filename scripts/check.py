"""Check relative document links and required repository files offline."""
from pathlib import Path
import re
import json

for item in ('LICENSE', 'README.md', '.github/metadata.txt', '.gitignore'):
    assert Path(item).stat().st_size, item
for doc in Path('.').rglob('*.md'):
    for link in re.findall(r'\]\(([^)]+)\)', doc.read_text()):
        if not link.startswith(('https://', '#')):
            assert (doc.parent / link.split('#')[0]).exists(), (doc, link)
print('PASS documentation and local links')

rows = [r.split('|')[1:-1] for r in Path('PROJECT_TRACKER.md').read_text().splitlines()
        if re.match(r'^\| \d+ ', r)]
assert len(rows) == 50
roadmap = Path('PORTFOLIO_ROADMAP.md').read_text()
assert len({r[2] for r in rows}) == 50
for i, row in enumerate(rows):
    assert len(row) == 13 and int(row[0]) == i + 1 and int(row[1]) == i // 5 + 1
    assert row[2].strip() in roadmap
    assert (row[11].strip() == 'PUBLISHED') == row[10].strip().startswith('https://github.com/CircuitSage25/')
print('PASS 50 unique projects in 10 phases')

manifest = json.loads(Path("evidence/day2.json").read_text())
day2 = Path("DAY_2_RESULTS.md").read_text()
for number in range(6, 11):
    project = manifest[str(number)]
    row = rows[number-1]
    assert row[2].strip() == project["repository"] and row[11].strip() == "PUBLISHED"
    assert f'{row[10].strip()}/blob/{project["commit"]}/rtl/design.v' in day2
    assert f'{row[10].strip()}/actions/runs/{project["run"]}' in day2
    assert f'<a name="project-{number}"></a>' in day2
    assert f'(evidence/{number:02}.png)' in day2
assert '(evidence/08-i2c.png)' in day2 and '(evidence/08-read.png)' in day2
print("PASS Day 2 repository, revision, run and screenshot references")
