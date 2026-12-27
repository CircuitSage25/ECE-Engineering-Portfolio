# Electronics & Communication Engineering

**Lawish Bhatia** · B.Tech ECE, IIIT Una · [CircuitSage25](https://github.com/CircuitSage25)

**10 of 50 projects published** · 2 of 10 phases complete · Verilog RTL and hardware protocols

[**RTL and protocol results**](DAY_2_RESULTS.md) · [Digital logic results](DAY_1_RESULTS.md) · [Project tracker](PROJECT_TRACKER.md) · [Roadmap](PORTFOLIO_ROADMAP.md) · [Toolchain](TOOLS_AND_SETUP.md)

## RTL design and hardware protocols

| Project | Verification highlights |
|---|---|
| [06 · 32-bit ALU](https://github.com/CircuitSage25/ALU32-RTL-Design) | [66,560 vectors across 12 operations and four reserved opcodes](DAY_2_RESULTS.md#project-6) |
| [07 · UART](https://github.com/CircuitSage25/UART-Controller-RTL) | [258 TX and 259 RX frames, including recovery after a framing error](DAY_2_RESULTS.md#project-7) |
| [08 · SPI and I²C](https://github.com/CircuitSage25/SPI-I2C-Protocol-Controllers) | [256 SPI exchanges and 48 I²C write attempts, including 24 stretched clocks](DAY_2_RESULTS.md#project-8) |
| [09 · Asynchronous FIFO](https://github.com/CircuitSage25/Asynchronous-FIFO-Design) | [745 ordered reads across three clock pairs and all 17 occupancy levels](DAY_2_RESULTS.md#project-9) |
| [10 · AXI4-Lite](https://github.com/CircuitSage25/AXI4-Lite-Controller) | [288 writes and 576 reads with independent response stalls](DAY_2_RESULTS.md#project-10) |

## Digital logic and sequential circuits

| Verilog project | One result to inspect |
|---|---|
| [01 · Digital logic](https://github.com/CircuitSage25/Verilog-Digital-Logic-Library) | [Priority changes at 512 ns](https://github.com/CircuitSage25/Verilog-Digital-Logic-Library/blob/main/results/simulation.png) when the input mask moves from 0011 to 0100. |
| [02 · Arithmetic](https://github.com/CircuitSage25/Verilog-Arithmetic-Circuits) | [Four-bit addition wraps at 961 ns](https://github.com/CircuitSage25/Verilog-Arithmetic-Circuits/blob/main/results/simulation.png) with carry set and signed overflow clear. |
| [03 · Sequential logic](https://github.com/CircuitSage25/Verilog-Sequential-Circuits) | [Two rollovers in opposite directions](https://github.com/CircuitSage25/Verilog-Sequential-Circuits/blob/main/results/simulation.png) occur on consecutive clock edges. |
| [04 · HDLBits](https://github.com/CircuitSage25/HDLBits-Verilog-Solutions) | [The decade counter returns to zero](https://github.com/CircuitSage25/HDLBits-Verilog-Solutions/blob/main/results/simulation.png) after ten active cycles. |
| [05 · State machines](https://github.com/CircuitSage25/FSM-Design-Collection) | [Two overlapping matches](https://github.com/CircuitSage25/FSM-Design-Collection/blob/main/results/simulation.png) show the difference between Mealy and Moore outputs. |

## How the results were checked

All ten designs passed three simulation runs each. In a separate test, each bench rejected three deliberately faulty variants. The [Day 1](DAY_1_RESULTS.md) and [Day 2](DAY_2_RESULTS.md) reports record scope, limitations and results.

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

The [asynchronous FIFO](https://github.com/CircuitSage25/Asynchronous-FIFO-Design) is the first completed pin candidate. Future candidates include the RISC-V pipeline, UVM lab, OpenLane flow, FIR accelerator and OFDM system. Select completed projects under **GitHub profile → Customize your pins**.

[Contribution guide](CONTRIBUTING.md) · [Project outline](templates/PROJECT.md)

</details>

[Skills matrix](SKILLS_MATRIX.md) · [Interview guide](INTERVIEW_PREPARATION.md) · [MIT license](LICENSE)
