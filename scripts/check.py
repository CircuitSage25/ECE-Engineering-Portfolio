"""Check relative document links and required repository files offline."""
from pathlib import Path
import re
import json
from check_evidence import projects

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
assert re.findall(r'^## Day (\d+) · ', roadmap, re.M) == [str(n) for n in range(1, 11)]
assert len({r[2] for r in rows}) == 50
for i, row in enumerate(rows):
    assert len(row) == 13 and int(row[0]) == i + 1 and int(row[1]) == i // 5 + 1
    assert row[2].strip() in roadmap
    assert (row[11].strip() == 'PUBLISHED') == row[10].strip().startswith('https://github.com/CircuitSage25/')
print('PASS 50 unique projects in 10 phases')

manifest = json.loads(Path("evidence/rtl_revisions.json").read_text())
rtl_report = Path("RTL_PROTOCOL_RESULTS.md").read_text()
for number in range(6, 11):
    project = manifest[str(number)]
    row = rows[number-1]
    assert row[2].strip() == project["repository"] and row[11].strip() == "PUBLISHED"
    assert f'{row[10].strip()}/blob/{project["commit"]}/rtl/design.v' in rtl_report
    assert f'{row[10].strip()}/actions/runs/{project["run"]}' in rtl_report
    assert f'<a name="project-{number}"></a>' in rtl_report
    assert f'(evidence/{number:02}.png)' in rtl_report
assert '(evidence/08-i2c.png)' in rtl_report and '(evidence/08-read.png)' in rtl_report
print("PASS RTL and protocol repository, revision, run and screenshot references")

# Keep the schedule in the roadmap, including when linking to reports.
assert not re.search(r'(?i)(?<![a-z])days?[ _-]*\d', Path('README.md').read_text()), 'README contains a schedule label'

sv_report = Path('SYSTEMVERILOG_RESULTS.md').read_text()
sv = json.loads(Path('evidence/systemverilog.json').read_text())
assert set(sv) == {str(i) for i in range(11, 16)}
for number in range(11, 16):
    item = sv[str(number)]
    row = rows[number - 1]
    repo = row[10].strip()
    assert row[2].strip() == item['repository'] and row[11].strip() == 'PUBLISHED'
    assert f'{repo}/blob/{item["commit"]}/tb/bench.sv' in sv_report
    assert f'{repo}/actions/runs/{item["run"]}' in sv_report
    assert f'<a name="lab-{number}"></a>' in sv_report
    assert f'(evidence/{number}.png)' in sv_report
print('PASS five SystemVerilog revisions, runs, screenshots and tracker entries')


record = Path("VERIFICATION.md").read_text()
for number, item in projects().items():
    row = rows[number-1]
    name, sha = item["repository"], item["commit"]
    assert row[2].strip() == name and row[11].strip() == "PUBLISHED"
    url = f"https://github.com/CircuitSage25/{name}"
    assert row[10].strip() == url and re.fullmatch(r"[0-9a-f]{40}", sha)
    assert f'{url}/actions/runs/{item["run"]}' in record
    assert f"{url}/tree/{sha}" in record
    for file in (["summary"] if number in (19, 21, 22, 23) or number >= 30 else ["summary", "synthesis"]):
        assert f"{url}/blob/{sha}/results/{file}.txt" in record
print(f"PASS verification record matches all {len(projects())} published revisions")

for filename in ["DIGITAL_LOGIC_RESULTS.md", "RTL_PROTOCOL_RESULTS.md", "SYSTEMVERILOG_RESULTS.md"]:
    report = Path(filename).read_text()
    references = re.findall(r"\(evidence/([0-9-]+[a-z0-9]*\.png)\)", report)
    captures = re.findall(r"\(evidence/native/([0-9-]+[a-z0-9]*\.png)\)", report)
    assert references == captures and len(captures) == (7 if filename.startswith("RTL") else 5), filename
    assert report.count("Simulation Results (Required)") == 5, filename
    assert report.count("Simulation Results (Observed)") == 5, filename
print("PASS 17 matched reference and GTKWave image pairs")

report = Path("VERIFICATION_AND_CMOS_RESULTS.md").read_text()
for number in range(16, 21):
    item = projects()[number]
    section = report.split(f'<a name="project-{number}"></a>')[1].split('<a name=')[0]
    required, observed = section.split("### Simulation Results (Observed)")
    assert "### Simulation Results (Required)" in required
    assert f"(evidence/{number}.png)" in required
    captures = ["19-dc", "19-tran"] if number == 19 else [str(number)]
    for capture in captures:
        assert f"(evidence/native/{capture}.png)" in observed
    url = "https://github.com/CircuitSage25/" + item["repository"]
    assert f'{url}/tree/{item["commit"]}' in section
    assert f'{url}/actions/runs/{item["run"]}' in section
print("PASS five verification and CMOS projects with six native screenshots")

vlsi = Path("VLSI_AND_ARCHITECTURE_RESULTS.md").read_text()
for n in range(21, 26):
    section = vlsi.split(f'<a name="project-{n}"></a>')[1].split('<a name=')[0]
    expected, observed = section.split("### Simulation Results (Observed)")
    assert "### Simulation Results (Required)" in expected
    assert f"(evidence/{n}.png)" in expected and f"(evidence/native/{n}.png)" in observed
    item = projects()[n]
    assert item["commit"] in section and str(item["run"]) in section
assert "(evidence/layout/22.png)" in vlsi
print("PASS five VLSI and architecture entries with ten waveforms and one layout")

panel = Path("ARCHITECTURE_AND_FPGA_RESULTS.md").read_text()
for number in range(26, 31):
    section = panel.split(f'<a name="project-{number}"></a>')[1].split('<a name=')[0]
    reference, capture = section.split("### Simulation Results (Observed)")
    assert "### Simulation Results (Required)" in reference
    assert f"(evidence/{number}.png)" in reference
    assert f"(evidence/native/{number}.png)" in capture
    item = projects()[number]
    assert item["commit"] in section and str(item["run"]) in section
    assert "PASS" in section
print("PASS five architecture, FPGA and embedded projects with paired traces")

embedded = Path("EMBEDDED_SYSTEMS_RESULTS.md").read_text()
for number in range(31, 36):
    item = projects()[number]
    url = "https://github.com/CircuitSage25/" + item["repository"]
    section = embedded.split(f'<a name="project-{number}"></a>')[1].split('<a name=')[0]
    reference, capture = section.split("### Simulation Results (Observed)")
    assert "### Simulation Results (Required)" in reference
    assert f"(evidence/{number}.png)" in reference
    assert f"(evidence/native/{number}.png)" in capture
    assert f'{url}/tree/{item["commit"]}' in section
    assert f'{url}/actions/runs/{item["run"]}' in section
    assert "PASS " in section and section.count("DETECTED ") == 1
    if number in (32, 33):
        assert f"(evidence/wiring/{number}.png)" in section
        assert f'{url}/blob/{item["commit"]}/diagram.json' in section
print("PASS five embedded projects with ten waveforms, five negative controls and two wiring diagrams")

communications = Path("COMMUNICATION_SYSTEMS_RESULTS.md").read_text()
for number in range(36, 41):
    entry = projects()[number]
    row = rows[number - 1]
    assert row[11].strip() == "PUBLISHED"
    section = communications.split(f'<a name="project-{number}"></a>')[1].split('<a name=')[0]
    reference, observed = section.split("### Simulation Results (Observed)")
    assert "### Simulation Results (Required)" in reference
    assert f"(evidence/{number}.png)" in reference
    assert f"(evidence/observed/{number}.png)" in observed
    url = row[10].strip()
    assert f'{url}/tree/{entry["commit"]}' in section
    assert f'{url}/blob/{entry["commit"]}/results/measurements.csv' in section
    assert f"(evidence/matlab/{number}.png)" in observed
    assert "MATLAB R2025b" in observed
    assert f'{url}/blob/{entry["matlab_commit"]}/matlab/run_lab.m' in section
    assert f'{url}/actions/runs/{entry["matlab_run"]}' in section
    assert f'{url}/blob/{entry["commit"]}/results/matlab/measurements.csv' in section
    assert f'{url}/actions/runs/{entry["run"]}' in section
    assert "PASS " in observed
print("PASS communications plots, data links and publication states")
