# Electronics & Communication Engineering

**Lawish Bhatia** · B.Tech ECE, IIIT Una · [CircuitSage25](https://github.com/CircuitSage25)

Verilog RTL · SystemVerilog and UVM · CMOS · Physical design · RISC-V · FPGA · Embedded C · Communications

[**Verification record**](VERIFICATION.md) · [SystemVerilog results](SYSTEMVERILOG_RESULTS.md) · [RTL and protocol results](RTL_PROTOCOL_RESULTS.md) · [Digital logic results](DIGITAL_LOGIC_RESULTS.md) · [Project tracker](PROJECT_TRACKER.md) · [Roadmap](PORTFOLIO_ROADMAP.md) · [Toolchain](TOOLS_AND_SETUP.md)

## Communication systems

[Compare native MATLAB figures with theory and independent Python simulations](COMMUNICATION_SYSTEMS_RESULTS.md). In MATLAB, an eight-sample cyclic prefix cut the two-path OFDM bit error rate from 3.90% to 1.73% at 12 dB. A longer prefix used more airtime without lowering the error count.

[Analog modulation](https://github.com/CircuitSage25/Analog-Communication-Lab) · [Digital modulation](https://github.com/CircuitSage25/Digital-Modulation-Simulator) · [OFDM](https://github.com/CircuitSage25/OFDM-Communication-System) · [Error correction](https://github.com/CircuitSage25/Error-Correction-Coding-Lab) · [Information theory](https://github.com/CircuitSage25/Information-Theory-Toolkit)

## Embedded systems and microcontrollers

[Explore the circuit diagrams, tests and native GTKWave captures](EMBEDDED_SYSTEMS_RESULTS.md). The Arduino projects include editable Wokwi circuits and firmware tests in simavr.

| Project | What I checked |
|---|---|
| [31 · FreeRTOS priority inheritance](https://github.com/CircuitSage25/FreeRTOS-Embedded-Projects) | [64 intervening work units with a semaphore, zero with a mutex, and safe queue reuse](EMBEDDED_SYSTEMS_RESULTS.md#project-31) |
| [32 · Arduino sensor interface](https://github.com/CircuitSage25/Arduino-Sensor-Interfacing) | [2,064 conversions covering every ADC code, both directions and disarming](EMBEDDED_SYSTEMS_RESULTS.md#project-32) |
| [33 · MPU6050 posture monitor](https://github.com/CircuitSage25/IMU-Based-Posture-Monitoring) | [112 reports covering tilt, interrupted calibration and I²C recovery](EMBEDDED_SYSTEMS_RESULTS.md#project-33) |
| [34 · 8085 assembly](https://github.com/CircuitSage25/8085-Assembly-Programming-Lab) | [327,680 arithmetic and logic cases plus 3,072 copy and sort tests](EMBEDDED_SYSTEMS_RESULTS.md#project-34) |
| [35 · 8051 peripherals](https://github.com/CircuitSage25/8051-Microcontroller-Lab) | [80 timer interrupts, nine serial bytes and five register checks](EMBEDDED_SYSTEMS_RESULTS.md#project-35) |

## Computer architecture, FPGA and embedded C

[Compare expected behavior with native waveforms](ARCHITECTURE_AND_FPGA_RESULTS.md). FPGA routing and AVR emulation are software results. Physical measurements remain open.

| Project | What I checked |
|---|---|
| [26 · Cache replacement](https://github.com/CircuitSage25/Cache-Memory-Simulator) | [Three hits under LRU and two under FIFO on the policy trace](ARCHITECTURE_AND_FPGA_RESULTS.md#project-26) |
| [27 · Branch prediction](https://github.com/CircuitSage25/Branch-Prediction-Architecture) | [Gshare predicted 1,021 of 1,024 alternating branches correctly](ARCHITECTURE_AND_FPGA_RESULTS.md#project-27) |
| [28 · AES-128 core](https://github.com/CircuitSage25/AES128-Hardware-Accelerator) | [136 completed transactions and reset at every round boundary](ARCHITECTURE_AND_FPGA_RESULTS.md#project-28) |
| [29 · FPGA front panel](https://github.com/CircuitSage25/FPGA-Digital-System-Design) | [All 65,536 counter values across four digits and a routed 12 MHz HX1K design](ARCHITECTURE_AND_FPGA_RESULTS.md#project-29) |
| [30 · AVR interrupts](https://github.com/CircuitSage25/Embedded-C-Programming-Lab) | [Two input traces covering 92 timer ticks and a 200 µs bounce](ARCHITECTURE_AND_FPGA_RESULTS.md#project-30) |

## VLSI and computer architecture

[View waveforms, layout and test logs](VLSI_AND_ARCHITECTURE_RESULTS.md)

| Project | What I checked |
|---|---|
| [21 · RTL synthesis](https://github.com/CircuitSage25/RTL-Synthesis-Laboratory) | [Three widths mapped to Nangate45 and replayed against unsigned addition](VLSI_AND_ARCHITECTURE_RESULTS.md#project-21) |
| [22 · RTL to GDSII](https://github.com/CircuitSage25/RTL-to-GDSII-OpenLane) | [SKY130 GDS with zero Magic DRC violations and zero LVS errors](VLSI_AND_ARCHITECTURE_RESULTS.md#project-22) |
| [23 · Static timing analysis](https://github.com/CircuitSage25/Static-Timing-Analysis-Lab) | [Positive nominal timing slack and a controlled setup violation](VLSI_AND_ARCHITECTURE_RESULTS.md#project-23) |
| [24 · Single-cycle RISC-V](https://github.com/CircuitSage25/RISC-V-Single-Cycle-Processor) | [31 operations, 814 retirements and 99 stores](VLSI_AND_ARCHITECTURE_RESULTS.md#project-24) |
| [25 · Pipelined RISC-V](https://github.com/CircuitSage25/RISC-V-Pipelined-Processor) | [Five load stalls, 13 redirects and two younger slots flushed on a taken branch](VLSI_AND_ARCHITECTURE_RESULTS.md#project-25) |

## Design verification and CMOS

[View the five simulations](VERIFICATION_AND_CMOS_RESULTS.md). Each project pairs **Simulation Results (Required)** with **Simulation Results (Observed)** so you can compare the expected behavior with a native GTKWave or ngspice capture.

| Project | What I checked |
|---|---|
| [16 · Dual-port RAM](https://github.com/CircuitSage25/Dual-Port-RAM-Verification) | [2,304 command and address cases, 17 write collisions and all 18 bins](VERIFICATION_AND_CMOS_RESULTS.md#project-16) |
| [17 · UVM adder](https://github.com/CircuitSage25/UVM-Verification-Lab) | [65,536 unique operand pairs, four directed cases and an injected bad response](VERIFICATION_AND_CMOS_RESULTS.md#project-17) |
| [18 · AXI4-Lite verification](https://github.com/CircuitSage25/AXI4-Lite-Protocol-Verification) | [644 writes, 1,287 reads and all 96 combinations of channel order, strobes and stalls](VERIFICATION_AND_CMOS_RESULTS.md#project-18) |
| [19 · CMOS inverter](https://github.com/CircuitSage25/CMOS-Circuit-Simulation) | [0.9000 V switching point and 0.6655 V noise margins in a 1.8 V Level 1 model](VERIFICATION_AND_CMOS_RESULTS.md#project-19) |
| [20 · Low-power multiplier](https://github.com/CircuitSage25/Low-Power-RTL-Design) | [69.8% fewer sampled product bit flips at 25% enable duty across 4,096 inputs](VERIFICATION_AND_CMOS_RESULTS.md#project-20) |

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
| [06 · 32-bit ALU](https://github.com/CircuitSage25/ALU32-RTL-Design) | [66,560 vectors at W=32](RTL_PROTOCOL_RESULTS.md#project-6) | [Check](https://github.com/CircuitSage25/ALU32-RTL-Design/blob/383b399c12e30619422799d6da76ca61110ada3d/tb/check_v.v) · [CI](https://github.com/CircuitSage25/ALU32-RTL-Design/actions/runs/52449971953) |
| [07 · UART](https://github.com/CircuitSage25/UART-Controller-RTL) | [258 TX and 259 RX frames](RTL_PROTOCOL_RESULTS.md#project-7) | [Check](https://github.com/CircuitSage25/UART-Controller-RTL/blob/c73b0dd367b9145f35d9f804b35093ad3c9f23ba/tb/check_v.v) · [CI](https://github.com/CircuitSage25/UART-Controller-RTL/actions/runs/52449971990) |
| [08 · SPI and I²C](https://github.com/CircuitSage25/SPI-I2C-Protocol-Controllers) | [256 SPI exchanges, 48 raw I²C attempts, 256 register writes and 256 reads](RTL_PROTOCOL_RESULTS.md#project-8) | [Check](https://github.com/CircuitSage25/SPI-I2C-Protocol-Controllers/blob/6a37458910f6f34674e85bcaf52690acf78888c6/tb/check_v.v) · [CI](https://github.com/CircuitSage25/SPI-I2C-Protocol-Controllers/actions/runs/52449974749) |
| [09 · Asynchronous FIFO](https://github.com/CircuitSage25/Asynchronous-FIFO-Design) | [745 ordered reads with three clock pairs](RTL_PROTOCOL_RESULTS.md#project-9) | [Check](https://github.com/CircuitSage25/Asynchronous-FIFO-Design/blob/a2abe9cf3c80e62e1a81922188d0c068705c1392/tb/check_v.v) · [CI](https://github.com/CircuitSage25/Asynchronous-FIFO-Design/actions/runs/52449975056) |
| [10 · AXI4-Lite](https://github.com/CircuitSage25/AXI4-Lite-Controller) | [288 writes and 576 reads with independent stalls](RTL_PROTOCOL_RESULTS.md#project-10) | [Check](https://github.com/CircuitSage25/AXI4-Lite-Controller/blob/4390ce9d574c5a651b21f4dd31c03ef9d54428d2/tb/check_v.v) · [CI](https://github.com/CircuitSage25/AXI4-Lite-Controller/actions/runs/52449974745) |

## Digital logic and sequential circuits

| Verilog project | One result to inspect |
|---|---|
| [01 · Digital logic](https://github.com/CircuitSage25/Verilog-Digital-Logic-Library) | [Priority changes at 512 ns](https://github.com/CircuitSage25/Verilog-Digital-Logic-Library/blob/main/results/simulation.png) when the input mask moves from 0011 to 0100. |
| [02 · Arithmetic](https://github.com/CircuitSage25/Verilog-Arithmetic-Circuits) | [Four-bit addition wraps at 961 ns](https://github.com/CircuitSage25/Verilog-Arithmetic-Circuits/blob/main/results/simulation.png) with carry set and signed overflow clear. |
| [03 · Sequential logic](https://github.com/CircuitSage25/Verilog-Sequential-Circuits) | [Two rollovers in opposite directions](https://github.com/CircuitSage25/Verilog-Sequential-Circuits/blob/main/results/simulation.png) occur on consecutive clock edges. |
| [04 · HDLBits](https://github.com/CircuitSage25/HDLBits-Verilog-Solutions) | [The decade counter returns to zero](https://github.com/CircuitSage25/HDLBits-Verilog-Solutions/blob/main/results/simulation.png) after ten active cycles. |
| [05 · State machines](https://github.com/CircuitSage25/FSM-Design-Collection) | [Two overlapping matches](https://github.com/CircuitSage25/FSM-Design-Collection/blob/main/results/simulation.png) show the difference between Mealy and Moore outputs. |

## How the results were checked

The [five SystemVerilog labs](SYSTEMVERILOG_RESULTS.md) combine reference models, protocol checks and nine negative tests. Each includes both waveform views and generic synthesis results for its hardware module.

The first ten Verilog projects compare 78 output signals across their RTL and generic netlists. They have **40 passing simulation runs** across RTL and generic netlists. Each project also rejected three deliberately faulty implementations. See the [digital logic](DIGITAL_LOGIC_RESULTS.md) and [RTL and protocol](RTL_PROTOCOL_RESULTS.md) reports for the test conditions and limits.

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

The script fetches the [tested revisions](evidence/rtl_revisions.json), runs their Verilog-2005 benches and compares the seven annotated screenshots with this gallery. In an individual project, use `make verilog` for the standalone test or `make verify` for the [full toolchain](TOOLS_AND_SETUP.md).

<details>
<summary><strong>Portfolio maintenance and planned highlights</strong></summary>

Run `python3 scripts/check.py` with Python 3.10+ to check local links, project numbering and roadmap coverage. Update the [tracker](PROJECT_TRACKER.md) after a project passes its checks and the remote commit is confirmed.

The [asynchronous FIFO](https://github.com/CircuitSage25/Asynchronous-FIFO-Design) and [UVM lab](https://github.com/CircuitSage25/UVM-Verification-Lab) are ready to pin. Two more candidates are the [RISC-V pipeline](https://github.com/CircuitSage25/RISC-V-Pipelined-Processor) and [OpenLane flow](https://github.com/CircuitSage25/RTL-to-GDSII-OpenLane). Select completed projects under **GitHub profile → Customize your pins**.

[Contribution guide](CONTRIBUTING.md) · [Project outline](templates/PROJECT.md)

</details>

[Skills matrix](SKILLS_MATRIX.md) · [Interview guide](INTERVIEW_PREPARATION.md) · [MIT license](LICENSE)
