"""Run the five published Verilog-2005 tests from pinned GitHub revisions."""
from pathlib import Path
import json
import re
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = json.loads((ROOT / "evidence/rtl_revisions.json").read_text())
REPORT = (ROOT / "RTL_PROTOCOL_RESULTS.md").read_text()


def check(number, name, sha, folder):
    if not re.fullmatch(r"[A-Za-z0-9-]+", name) or not re.fullmatch(r"[0-9a-f]{40}", sha):
        raise ValueError("Invalid repository name or revision")
    url = f"https://github.com/CircuitSage25/{name}"
    if f"{url}/blob/{sha}/tb/check_v.v" not in REPORT:
        raise ValueError(f"{name} is missing a matching report link")
    folder.mkdir()

    def run(*args):
        return subprocess.check_output(args, cwd=folder, text=True, timeout=120).strip()

    run("git", "init", "--quiet")
    run("git", "fetch", "--quiet", "--depth=1", url + ".git", sha)
    run("git", "checkout", "--quiet", "--detach", "FETCH_HEAD")
    if run("git", "rev-parse", "HEAD") != sha:
        raise RuntimeError(f"{name} checkout mismatch")

    # Build only Verilog files. No SystemVerilog bench or generated binary is required.
    run("iverilog", "-g2005", "-Wall", "-s", "check_v", "-o", "sim",
        "rtl/design.v", "tb/check_v.v")
    actual = [line for line in run("vvp", "-N", "sim").splitlines() if line.startswith("PASS ")]
    expected = (folder / "results/verilog.txt").read_text().splitlines()[-1]
    if actual != [expected]:
        raise RuntimeError(f"{name}: {actual!r} differs from {expected!r}")
    images = {"simulation.png": f"{number:02}.png"}
    if number == 8:
        images["i2c.png"] = "08-i2c.png"
        images["read.png"] = "08-read.png"
    for source, copy in images.items():
        if (folder / "results" / source).read_bytes() != (ROOT / "evidence" / copy).read_bytes():
            raise RuntimeError(f"Gallery differs from {name}/{source}")
    print(f"{number:02} {name} ({sha[:7]}) · {expected}", flush=True)


if __name__ == "__main__":
    if set(MANIFEST) != {"6", "7", "8", "9", "10"}:
        raise ValueError("Expected projects 6 through 10")
    with tempfile.TemporaryDirectory() as tmp:
        for number in range(6, 11):
            row = MANIFEST[str(number)]
            check(number, row["repository"], row["commit"], Path(tmp) / str(number))
