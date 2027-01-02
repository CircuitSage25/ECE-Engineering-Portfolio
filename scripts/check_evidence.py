"""Compare gallery files and simulation logs with the exact published revisions.

Use sibling Git checkouts by default. With --fetch, download each pinned Git
tree into a temporary directory. No project code is executed by this check.
"""
import argparse
import hashlib
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import re
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
GALLERY = ROOT / "evidence"


def projects():
    combined = {}
    for start, filename in ((1, "digital_logic"), (6, "rtl_revisions"), (11, "systemverilog"), (16, "verification_cmos"), (21, "vlsi_architecture"), (26, "architecture_fpga"), (31, "embedded"), (36, "communications")):
        rows = json.loads((GALLERY / (filename + ".json")).read_text())
        if set(rows) != {str(i) for i in range(start, start + 5)}:
            raise ValueError(filename + " has incorrect project numbers")
        combined.update({int(k): row for k, row in rows.items()})
    return combined


def check(item, base, fetch):
    number, entry = item
    name, revision = entry["repository"], entry["commit"]
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9-]+", name) or not re.fullmatch(r"[0-9a-f]{40}", revision):
        raise ValueError("Invalid project name or revision")
    folder = base / name

    def git(*args):
        return subprocess.check_output(["git", *args], cwd=folder, timeout=120)

    if fetch:
        folder.mkdir()
        git("init", "--bare", "-q")
        git("fetch", "-q", "--depth=1", f"https://github.com/CircuitSage25/{name}.git", revision)

    def result(file):
        return git("show", f"{revision}:results/{file}")

    if 16 <= number <= 20:
        gallery = (ROOT / "VERIFICATION_AND_CMOS_RESULTS.md").read_text()
        section = gallery.split(f'<a name="project-{number}"></a>')[1].split('<a name=')[0]
        if result("summary.txt").decode().strip() not in section:
            raise ValueError(f"Published measurements differ from the gallery for {name}")
    screenshots = {"simulation.png": f"{number:02}.png"}
    if number == 8:
        screenshots.update({"i2c.png": "08-i2c.png", "read.png": "08-read.png"})
    readme = git("show", f"{revision}:README.md").decode()
    required, separator, observed = readme.partition("## Simulation Results (Observed)")
    if not separator or "## Simulation Results (Required)" not in required:
        raise ValueError(f"Missing simulation sections in {name}")
    required = required.split("## Simulation Results (Required)", 1)[1]
    if 36 <= number <= 40:
        page = (ROOT / "COMMUNICATION_SYSTEMS_RESULTS.md").read_text()
        section = page.split(f'<a name="project-{number}"></a>')[1].split('<a name=')[0]
        for file, target, part in (
            ("expected.png", f"{number}.png", required),
            ("observed.png", f"observed/{number}.png", observed),
            ("matlab/observed.png", f"matlab/{number}.png", observed),
        ):
            if f"](results/{file})" not in part or result(file) != (GALLERY / target).read_bytes():
                raise ValueError(f"Plot differs in {name}/{file}")
        summary = result("summary.txt").decode().strip()
        if not summary or summary not in section or summary not in observed:
            raise ValueError(f"Simulation log differs in {name}")
        native = result("matlab/summary.txt").decode().strip()
        if not native.startswith("MATLAB R2025b") or native not in section:
            raise ValueError(f"Missing MATLAB runtime and measurements in {name}")
        if len(result("matlab/measurements.csv").splitlines()) != len(result("measurements.csv").splitlines()):
            raise ValueError(f"MATLAB and Python measurement grids differ in size for {name}")
        manifest = result("matlab/SHA256SUMS").decode().splitlines()
        files = {"matlab/run_lab.m": git("show", f"{revision}:matlab/run_lab.m")}
        for filename in ("observed.png", "measurements.csv", "summary.txt"):
            files[f"build/matlab/{filename}"] = result(f"matlab/{filename}")
        hashes = {key: hashlib.sha256(data).hexdigest() for key, data in files.items()}
        if {key: value for value, key in (line.split() for line in manifest)} != hashes:
            raise ValueError(f"MATLAB job checksums do not match {name}")
        count = len(result("measurements.csv").splitlines()) - 1
        if count != (51, 30, 25, 8, 20)[number - 36]:
            raise ValueError(f"Incorrect number of measurements in {name}")
        return f"PASS {number} {name} {revision[:7]} | reference, MATLAB and Python with {count} measurements each"
    if 26 <= number <= 35:
        filename = "EMBEDDED_SYSTEMS_RESULTS.md" if number >= 31 else "ARCHITECTURE_AND_FPGA_RESULTS.md"
        page = (ROOT / filename).read_text()
        section = page.split(f'<a name="project-{number}"></a>')[1].split('<a name=')[0]
        for file, target, text in (
            ("simulation.png", f"{number}.png", required),
            ("gtkwave.png", f"native/{number}.png", observed),
        ):
            if f"](results/{file})" not in text or result(file) != (GALLERY / target).read_bytes():
                raise ValueError(f"Figure differs in {name}/{file}")
        if b"[timestart]" not in result("view.gtkw") or not result("gtkwave.rc"):
            raise ValueError(f"Incomplete GTKWave setup in {name}")
        log = result("summary.txt").decode().strip()
        assert log in section and log in readme
        if 31 <= number <= 35:
            assert b"$enddefinitions" in result("trace.vcd")
            assert log.count("DETECTED ") == 1
            assert git("show", f"{revision}:tests/negative.py")
            if number in (32, 33):
                if result("wiring.png") != (GALLERY / "wiring" / f"{number}.png").read_bytes():
                    raise ValueError(f"Circuit image differs for {name}")
                assert result("WOKWI-LICENSE.txt") == (GALLERY / "wiring" / "LICENSE.txt").read_bytes()
                assert "](results/wiring.png)" in readme
                circuit = json.loads(git("show", f"{revision}:diagram.json"))
                assert any(p["type"] == "wokwi-arduino-uno" for p in circuit["parts"])
                assert "PASS Wokwi diagram" in log
                report, count = ("sweep.csv", 2048) if number == 32 else ("recovery.csv", 39)
                assert len(result(report).splitlines()) == count
                assert f"(https://github.com/CircuitSage25/{name}/blob/{revision}/results/{report})" in section
                assert f"](results/{report})" in readme
            return f"PASS {number} {name} {revision[:7]} | traces, test log and negative control"
        if number in (26, 27):
            assert git("show", f"{revision}:scripts/test_trace.py")
        if number == 28:
            assert "Held start: 2 more completions" in log
        if number == 29:
            assert "all 65536 counter values" in log
        if number == 30:
            assert "ticks 12, 32 and 45" in log
            assert "PASS 16 MHz ATmega328P" in log and "ticks 12 and 33" in log
        else:
            assert "PASS Icarus RTL, Verilator and synthesized netlist agree" in log
            assert b"Number of cells" in result("synthesis.txt")
            if number == 29:
                assert b"PASS at 12.00 MHz" in result("route.txt")
        return f"PASS {number} {name} {revision[:7]} | paired waveforms and verified log"
    if 21 <= number <= 25:
        for file, target, section in (
            ("simulation.png", f"{number}.png", required),
            ("gtkwave.png", f"native/{number}.png", observed),
        ):
            if f"](results/{file})" not in section or result(file) != (GALLERY/target).read_bytes():
                raise ValueError(f"Gallery mismatch in {name}/{file}")
        log = result("summary.txt").decode()
        gallery = (ROOT/"VLSI_AND_ARCHITECTURE_RESULTS.md").read_text()
        if log.strip() not in gallery:
            raise ValueError(f"Summary mismatch in {name}")
        if number == 21:
            assert log.count("PASS W=") == 6
            assert result("area.txt").count(b"Chip area") == 6
        elif number == 22:
            assert "PASS 540 cycles" in log
            assert result("layout.png") == (GALLERY/"layout/22.png").read_bytes()
            for field in ("tritonRoute_violations","Magic_violations","lvs_total_errors"):
                assert f"{field} = 0" in result("metrics.txt").decode().splitlines()
            assert result("timing.rpt").count(b"worst slack") == 2
        elif number == 23:
            assert "PASS nominal setup and hold" in log
            assert b"VIOLATED" in result("stress.rpt")
            assert result("nominal.rpt").count(b"slack (MET)") == 4
        else:
            stalls = 0 if number == 24 else 5
            assert log.count(f"retired=814 stores=99 stalls={stalls} redirects=13") == 15
            assert "DETECTED changed register value" in log
            assert b"Number of cells" in result("synthesis.txt")
            assert b"cycle pc write" in result("retirement.txt")
        return f"PASS {number} {name} {revision[:7]} | waveforms and reports"
    if number == 19:
        expected = {"simulation.png": "19.png", "dc.png": "native/19-dc.png",
                    "tran.png": "native/19-tran.png"}
        for source, target in expected.items():
            section = required if source == "simulation.png" else observed
            if f"](results/{source})" not in section or result(source) != (GALLERY / target).read_bytes():
                raise ValueError(f"Missing or different analog image in {name}/{source}")
        if b"PASS CMOS " not in result("summary.txt") or not git("show", f"{revision}:spice/inverter.cir"):
            raise ValueError("Incomplete inverter measurements")
        return f"PASS 19 {name} {revision[:7]} | images=3 | DC and transient"
    if not result("gtkwave.rc").strip():
        raise ValueError(f"Missing viewer settings in {name}")
    for source, target in list(screenshots.items()):
        stem = "gtkwave" if source == "simulation.png" else "gtkwave-" + Path(source).stem
        if f"](results/{source})" not in required or f"](results/{stem}.png)" not in observed:
            raise ValueError(f"Missing waveform pair in {name}/{source}")
        if b"[timestart]" not in result(stem + ".gtkw") or f"results/{stem}.gtkw" not in observed:
            raise ValueError(f"Missing GTKWave layout in {name}/{stem}")
        screenshots[stem + ".png"] = "native/" + target
    for source, target in screenshots.items():
        if result(source) != (GALLERY / target).read_bytes():
            raise ValueError(f"Screenshot differs: {name}/{source}")
    log = result("summary.txt").decode().splitlines()
    passed = [line for line in log if line.startswith("PASS ")]
    if len(passed) != (3 if number <= 10 else 1) or len(set(passed)) != 1:
        raise ValueError(f"Unexpected simulation summary in {name}")
    if 6 <= number <= 10 and not result("verilog.txt").decode().splitlines()[-1].startswith("PASS "):
        raise ValueError(f"Missing standalone Verilog result in {name}")
    faults = result("faults.txt").decode().splitlines() if number <= 10 else log
    expected = 3 if number <= 10 else {13: 5, 18: 2}.get(number, 1)
    if sum(line.startswith("DETECTED ") for line in faults) != expected:
        raise ValueError(f"Unexpected negative test count in {name}")
    if not result("synthesis.txt").strip():
        raise ValueError(f"Missing synthesis report in {name}")
    return f"PASS {number:02} {name} {revision[:7]} | screenshots={len(screenshots)} | negative tests={expected}"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fetch", action="store_true", help="fetch the pinned commits from GitHub")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as tmp, ThreadPoolExecutor(3) as pool:
        base = Path(tmp) if args.fetch else ROOT.parent
        for line in pool.map(lambda item: check(item, base, args.fetch), sorted(projects().items())):
            print(line, flush=True)
