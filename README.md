# ECE Engineering Portfolio

**Lawish Bhatia · IIIT Una · CircuitSage25**

**5/50 projects verified locally** · 5 published · 10 phases

This index separates implementation, verification and publication so a reader can tell what was actually measured. The first phase covers combinational logic, arithmetic, storage, HDL exercises and controllers.

[Roadmap](PORTFOLIO_ROADMAP.md) · [Project tracker](PROJECT_TRACKER.md) · [Skills matrix](SKILLS_MATRIX.md) · [Toolchain](TOOLS_AND_SETUP.md) · [Interview guide](INTERVIEW_PREPARATION.md)

```mermaid
flowchart LR
  A[Specification] --> B[Design]
  A --> C[Reference model]
  B --> D[Compare outputs]
  C --> D
  D --> E[Archive evidence]
  E --> F[Update tracker]
```

## Verification and navigation

[Day 1 verification report and waveform gallery](DAY_1_RESULTS.md) · Five testbenches, 15 clean simulation runs and 15 detected faults.

Run `python3 scripts/check.py` with Python 3.10+ from this repository. It checks local document paths, numbering, phase sizes and roadmap consistency. GitHub links are added after publication. Local projects are sibling directories named exactly as in the tracker.

## Recommended future pins

`RISC-V-Pipelined-Processor`, `UVM-Verification-Lab`, `RTL-to-GDSII-OpenLane`, `Asynchronous-FIFO-Design`, `FIR-Filter-Hardware-Accelerator`, `OFDM-Communication-System`.

After each has a verified release, use **GitHub profile → Customize your pins** and select the completed repositories. No board testing or physical design sign-off is implied.

See the [contribution guide](CONTRIBUTING.md), [project outline](templates/PROJECT.md) and [MIT license](LICENSE).
