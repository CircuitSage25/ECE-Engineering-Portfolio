# Electronics & Communication Engineering

**Lawish Bhatia** · B.Tech ECE, IIIT Una · [CircuitSage25](https://github.com/CircuitSage25)

**15 of 50 projects published** · Verilog RTL, hardware protocols and SystemVerilog verification

[**Verification record**](VERIFICATION.md) · [SystemVerilog results](SYSTEMVERILOG_RESULTS.md) · [RTL and protocol results](RTL_PROTOCOL_RESULTS.md) · [Digital logic results](DIGITAL_LOGIC_RESULTS.md) · [Project tracker](PROJECT_TRACKER.md) · [Roadmap](PORTFOLIO_ROADMAP.md) · [Toolchain](TOOLS_AND_SETUP.md)

## SystemVerilog verification

| Lab | Verification evidence |
|---|---|
| [11 · Packet decoder](https://github.com/CircuitSage25/SystemVerilog-Fundamentals) | [65,536 words, then 131,072 netlist inputs](SYSTEMVERILOG_RESULTS.md#lab-11) |
| [12 · Register bank](https://github.com/CircuitSage25/SystemVerilog-OOP-Lab) | [128 masked writes and 264 reads](SYSTEMVERILOG_RESULTS.md#lab-12) |
| [13 · Protocol assertions](https://github.com/CircuitSage25/SystemVerilog-Assertions) | [259 accepts, 258 retirements and one cancellation](SYSTEMVERILOG_RESULTS.md#lab-13) |
| [14 · Constrained ALU](https://github.com/CircuitSage25/Constrained-Random-Verification) | [576 directed and 512 constrained cases per run](SYSTEMVERILOG_RESULTS.md#lab-14) |
| [15 · FIFO coverage](https://github.com/CircuitSage25/Functional-Coverage-Lab) | [20 of 20 command × depth bins and 12 ordered reads](SYSTEMVERILOG_RESULTS.md#lab-15) |

## RTL design and hardware protocols

Each design includes a standalone Verilog-2005 test and a SystemVerilog regression. The [verification report](RTL_PROTOCOL_RESULTS.md) links each result to the exact commit tested.

| Project | Main simulation | Verilog test and CI |
|---|---|---|
| [06 · 32-bit ALU](https://github.com/CircuitSage25/ALU32-RTL-Design) | [66,560 vectors at W=32](RTL_PROTOCOL_RESULTS.md#project-6) | [Check](https://github.com/CircuitSage25/ALU32-RTL-Design/blob/d8c34bcc5eb116535043e635b4bc0e52b0e9743d/tb/check_v.v) · [CI](https://github.com/CircuitSage25/ALU32-RTL-Design/actions/runs/52228530737) |
| [07 · UART](https://github.com/CircuitSage25/UART-Controller-RTL) | [258 TX and 259 RX frames](RTL_PROTOCOL_RESULTS.md#project-7) | [Check](https://github.com/CircuitSage25/UART-Controller-RTL/blob/7bddb97bee73a6e8b876bd3bf4027a757b858a2a/tb/check_v.v) · [CI](https://github.com/CircuitSage25/UART-Controller-RTL/actions/runs/52228283444) |
| [08 · SPI and I²C](https://github.com/CircuitSage25/SPI-I2C-Protocol-Controllers) | [256 SPI exchanges, 48 raw I²C attempts, 256 register writes and 256 reads](RTL_PROTOCOL_RESULTS.md#project-8) | [Check](https://github.com/CircuitSage25/SPI-I2C-Protocol-Controllers/blob/dabaa8aa7a7e41bae1ec0e591949d32cae6c37c3/tb/check_v.v) · [CI](https://github.com/CircuitSage25/SPI-I2C-Protocol-Controllers/actions/runs/52228468693) |
| [09 · Asynchronous FIFO](https://github.com/CircuitSage25/Asynchronous-FIFO-Design) | [745 ordered reads with three clock pairs](RTL_PROTOCOL_RESULTS.md#project-9) | [Check](https://github.com/CircuitSage25/Asynchronous-FIFO-Design/blob/c64483d57e6c54e6098924e0667f81c4ef2da09f/tb/check_v.v) · [CI](https://github.com/CircuitSage25/Asynchronous-FIFO-Design/actions/runs/52228555731) |
| [10 · AXI4-Lite](https://github.com/CircuitSage25/AXI4-Lite-Controller) | [288 writes and 576 reads with independent stalls](RTL_PROTOCOL_RESULTS.md#project-10) | [Check](https://github.com/CircuitSage25/AXI4-Lite-Controller/blob/e82c86f9a48a26b646fffa0bc2564f0d72a1262e/tb/check_v.v) · [CI](https://github.com/CircuitSage25/AXI4-Lite-Controller/actions/runs/52228492354) |

## Digital logic and sequential circuits

| Verilog project | One result to inspect |
|---|---|
| [01 · Digital logic](https://github.com/CircuitSage25/Verilog-Digital-Logic-Library) | [Priority changes at 512 ns](https://github.com/CircuitSage25/Verilog-Digital-Logic-Library/blob/main/results/simulation.png) when the input mask moves from 0011 to 0100. |
| [02 · Arithmetic](https://github.com/CircuitSage25/Verilog-Arithmetic-Circuits) | [Four-bit addition wraps at 961 ns](https://github.com/CircuitSage25/Verilog-Arithmetic-Circuits/blob/main/results/simulation.png) with carry set and signed overflow clear. |
| [03 · Sequential logic](https://github.com/CircuitSage25/Verilog-Sequential-Circuits) | [Two rollovers in opposite directions](https://github.com/CircuitSage25/Verilog-Sequential-Circuits/blob/main/results/simulation.png) occur on consecutive clock edges. |
| [04 · HDLBits](https://github.com/CircuitSage25/HDLBits-Verilog-Solutions) | [The decade counter returns to zero](https://github.com/CircuitSage25/HDLBits-Verilog-Solutions/blob/main/results/simulation.png) after ten active cycles. |
| [05 · State machines](https://github.com/CircuitSage25/FSM-Design-Collection) | [Two overlapping matches](https://github.com/CircuitSage25/FSM-Design-Collection/blob/main/results/simulation.png) show the difference between Mealy and Moore outputs. |

## How the results were checked

The [five SystemVerilog labs](SYSTEMVERILOG_RESULTS.md) combine reference models, protocol checks and nine negative tests. Each includes a simulation screenshot and generic synthesis results for its hardware module.

The ten Verilog projects compare 78 output signals across their RTL and generic netlists. They have **40 passing simulation runs** across RTL and generic netlists. Each project also rejected three deliberately faulty implementations. See the [digital logic](DIGITAL_LOGIC_RESULTS.md) and [RTL and protocol](RTL_PROTOCOL_RESULTS.md) reports for the test conditions and limits.

```mermaid
flowchart TD
  A[Verilog RTL] --> B[Icarus and Verilator]
  A --> C[Yosys synthesis]
  C --> D[Icarus netlist replay]
  B --> E[Check against the reference model]
  D --> E
  E --> F[Compare summaries and inspect waveforms]
```

## Run the RTL and protocol tests

Install Git, Python 3 and Icarus Verilog. From this portfolio checkout, run

```sh
python3 scripts/verify_rtl.py
```

The script fetches the [tested revisions](evidence/rtl_revisions.json), runs their Verilog-2005 benches and compares the seven screenshots with this gallery. In an individual project, use `make verilog` for the standalone test or `make verify` for the [full toolchain](TOOLS_AND_SETUP.md).

<details>
<summary><strong>Portfolio maintenance and planned highlights</strong></summary>

Run `python3 scripts/check.py` with Python 3.10+ to check local links, project numbering and roadmap coverage. Update the [tracker](PROJECT_TRACKER.md) after a project passes its checks and the remote commit is confirmed.

The [asynchronous FIFO](https://github.com/CircuitSage25/Asynchronous-FIFO-Design) is the first completed pin candidate. Future candidates include the RISC-V pipeline, UVM lab, OpenLane flow, FIR accelerator and OFDM system. Select completed projects under **GitHub profile → Customize your pins**.

[Contribution guide](CONTRIBUTING.md) · [Project outline](templates/PROJECT.md)

</details>

[Skills matrix](SKILLS_MATRIX.md) · [Interview guide](INTERVIEW_PREPARATION.md) · [MIT license](LICENSE)
