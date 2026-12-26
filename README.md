# Electronics & Communication Engineering

**Lawish Bhatia** · B.Tech ECE, IIIT Una · [CircuitSage25](https://github.com/CircuitSage25)

**5 of 50 projects published** · Phase 1 of 10 · Verilog RTL and digital electronics

[**Waveform gallery**](DAY_1_RESULTS.md) · [Project tracker](PROJECT_TRACKER.md) · [Roadmap](PORTFOLIO_ROADMAP.md) · [Toolchain](TOOLS_AND_SETUP.md)

## Explore the designs

| Verilog project | One result to inspect |
|---|---|
| [01 · Digital logic](https://github.com/CircuitSage25/Verilog-Digital-Logic-Library) | [Priority changes at 512 ns](https://github.com/CircuitSage25/Verilog-Digital-Logic-Library/blob/main/results/simulation.png) when the input mask moves from 0011 to 0100. |
| [02 · Arithmetic](https://github.com/CircuitSage25/Verilog-Arithmetic-Circuits) | [Four-bit addition wraps at 961 ns](https://github.com/CircuitSage25/Verilog-Arithmetic-Circuits/blob/main/results/simulation.png) with carry set and signed overflow clear. |
| [03 · Sequential logic](https://github.com/CircuitSage25/Verilog-Sequential-Circuits) | [Two rollovers in opposite directions](https://github.com/CircuitSage25/Verilog-Sequential-Circuits/blob/main/results/simulation.png) occur on consecutive clock edges. |
| [04 · HDLBits](https://github.com/CircuitSage25/HDLBits-Verilog-Solutions) | [The decade counter returns to zero](https://github.com/CircuitSage25/HDLBits-Verilog-Solutions/blob/main/results/simulation.png) after ten active cycles. |
| [05 · State machines](https://github.com/CircuitSage25/FSM-Design-Collection) | [Two overlapping matches](https://github.com/CircuitSage25/FSM-Design-Collection/blob/main/results/simulation.png) show the difference between Mealy and Moore outputs. |

## How the results were checked

All five designs passed three simulation runs each. In a separate test, each bench rejected three deliberately faulty variants. The [verification report](DAY_1_RESULTS.md) records the test scope, limitations and results for each design.

```mermaid
flowchart TD
  A[Verilog RTL] --> B[Icarus and Verilator]
  A --> C[Yosys synthesis]
  C --> D[Icarus netlist replay]
  B --> E[Check against the reference model]
  D --> E
  E --> F[Compare summaries and inspect waveforms]
```

## Reproduce the overlapping matches

Install the [Linux toolchain](TOOLS_AND_SETUP.md), then run

```sh
git clone https://github.com/CircuitSage25/FSM-Design-Collection.git
cd FSM-Design-Collection
make verify
gtkwave build/trace.vcd
```

Inspect `clk`, `bit_in`, `mealy` and `moore` around 35 and 55 ns. The [testbench](https://github.com/CircuitSage25/FSM-Design-Collection/blob/main/tb/bench.sv) checks the Mealy signal before each rising edge and the Moore signal after it.

<details>
<summary><strong>Portfolio maintenance and planned highlights</strong></summary>

Run `python3 scripts/check.py` with Python 3.10+ to check local links, project numbering and the five projects in each phase. Update the [tracker](PROJECT_TRACKER.md) after a project passes its checks and the remote commit is confirmed.

Future pin candidates include the RISC-V pipeline, UVM lab, OpenLane flow, asynchronous FIFO, FIR accelerator and OFDM system. Select completed projects under **GitHub profile → Customize your pins**.

[Contribution guide](CONTRIBUTING.md) · [Project outline](templates/PROJECT.md)

</details>

[Skills matrix](SKILLS_MATRIX.md) · [Interview guide](INTERVIEW_PREPARATION.md) · [MIT license](LICENSE)
