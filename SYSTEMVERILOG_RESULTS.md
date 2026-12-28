# SystemVerilog verification

[Portfolio](README.md) · [Tracker](PROJECT_TRACKER.md) · [Tested revisions](evidence/systemverilog.json) · [Setup](TOOLS_AND_SETUP.md)

Five labs exercise SystemVerilog interfaces, classes, concurrent assertions, constrained randomization and functional coverage. Each test deliberately corrupts a sample or protocol signal before running the clean simulation. Across the five labs, nine negative tests produced the expected diagnostics.

| Lab | Clean simulation | Published revision and CI |
|---|---|---|
| [Packet decoder](https://github.com/CircuitSage25/SystemVerilog-Fundamentals) | 65,536 words, then 131,072 netlist inputs | [Passed · `d07ad3f`](https://github.com/CircuitSage25/SystemVerilog-Fundamentals/actions/runs/52226757041) |
| [Register bank](https://github.com/CircuitSage25/SystemVerilog-OOP-Lab) | 128 masked writes and 264 reads | [Passed · `00aac07`](https://github.com/CircuitSage25/SystemVerilog-OOP-Lab/actions/runs/52226747375) |
| [Protocol assertions](https://github.com/CircuitSage25/SystemVerilog-Assertions) | 259 accepts, 258 retirements and one cancellation | [Passed · `3c18dd6`](https://github.com/CircuitSage25/SystemVerilog-Assertions/actions/runs/52226588919) |
| [Constrained ALU](https://github.com/CircuitSage25/Constrained-Random-Verification) | 576 directed and 512 constrained cases per run | [Passed · `676f7d7`](https://github.com/CircuitSage25/Constrained-Random-Verification/actions/runs/52226587777) |
| [FIFO coverage](https://github.com/CircuitSage25/Functional-Coverage-Lab) | 20 of 20 command × depth bins and 12 ordered reads | [Passed · `412685a`](https://github.com/CircuitSage25/Functional-Coverage-Lab/actions/runs/52226586319) |

## Reproduce the measurements

From a lab checkout, use a Python 3.12 virtual environment, install `requirements.txt` and run `make verify`. Verilator 5.054 uses timed execution, assertions and VCD tracing. The constrained lab uses Z3 4.15.4. The coverage lab also enables native user coverage. Open `build/trace.vcd` in GTKWave. The screenshots show selected times from the clean runs.

The linked Actions jobs reproduce simulation and compare the checked-in summaries. Locally, `make synth` ran Yosys 0.52 on each hardware module and checked the generic netlist. The decoder also uses sv2v 0.0.13 and `make netlist` with Icarus 12.0. The class, constraint, assertion and coverage code runs in simulation. These checks do not establish FPGA timing, physical behavior or formal correctness.

<a name="lab-11"></a>

## Packet decoder

[Design](https://github.com/CircuitSage25/SystemVerilog-Fundamentals/blob/d07ad3f7f82e1765134886a91a6c4f26dbf399d0/rtl/decoder.sv) · [Testbench](https://github.com/CircuitSage25/SystemVerilog-Fundamentals/blob/d07ad3f7f82e1765134886a91a6c4f26dbf399d0/tb/bench.sv) · [Summary](https://github.com/CircuitSage25/SystemVerilog-Fundamentals/blob/d07ad3f7f82e1765134886a91a6c4f26dbf399d0/results/summary.txt) · [Synthesis](https://github.com/CircuitSage25/SystemVerilog-Fundamentals/blob/d07ad3f7f82e1765134886a91a6c4f26dbf399d0/results/synthesis.txt)

The two words `2A5C` and `2A5D` differ by one bit. Only `2A5D` routes A5 to lane 2. A separate Icarus test checks all valid and invalid encodings of the synthesized interface.

![Packet decoder simulation](evidence/11.png)

**Scope** · Single-cycle decoder with no buffering. **Next experiment** · Add a ready/valid input buffer.

<a name="lab-12"></a>

## Register bank

[Design](https://github.com/CircuitSage25/SystemVerilog-OOP-Lab/blob/00aac0773ec570e46ff54bb6be8dfc7fd6250f06/rtl/register_bank.sv) · [Testbench](https://github.com/CircuitSage25/SystemVerilog-OOP-Lab/blob/00aac0773ec570e46ff54bb6be8dfc7fd6250f06/tb/bench.sv) · [Summary](https://github.com/CircuitSage25/SystemVerilog-OOP-Lab/blob/00aac0773ec570e46ff54bb6be8dfc7fd6250f06/results/summary.txt) · [Synthesis](https://github.com/CircuitSage25/SystemVerilog-OOP-Lab/blob/00aac0773ec570e46ff54bb6be8dfc7fd6250f06/results/synthesis.txt)

The driver accepts a base transaction handle. Its derived writes use byte strobes. Mask 10 writes A7 into the high byte while preserving the earlier low byte 38.

![Register bank simulation](evidence/12.png)

**Scope** · Single-port register bank. **Next experiment** · Queue multiple outstanding transactions.

<a name="lab-13"></a>

## Protocol assertions

[Design](https://github.com/CircuitSage25/SystemVerilog-Assertions/blob/3c18dd607a91e03acde0f7ddd4899ed0d83a7df1/rtl/responder.sv) · [Testbench](https://github.com/CircuitSage25/SystemVerilog-Assertions/blob/3c18dd607a91e03acde0f7ddd4899ed0d83a7df1/tb/bench.sv) · [Summary](https://github.com/CircuitSage25/SystemVerilog-Assertions/blob/3c18dd607a91e03acde0f7ddd4899ed0d83a7df1/results/summary.txt) · [Synthesis](https://github.com/CircuitSage25/SystemVerilog-Assertions/blob/3c18dd607a91e03acde0f7ddd4899ed0d83a7df1/results/synthesis.txt)

The producer holds a response during a stall and accepts a replacement on the retirement edge. Each of five independent fault runs must fail with its own assertion signature.

![Protocol assertions simulation](evidence/13.png)

**Scope** · Simulation over finite traces. **Next experiment** · Prove response stability for arbitrary stalls.

<a name="lab-14"></a>

## Constrained ALU

[Design](https://github.com/CircuitSage25/Constrained-Random-Verification/blob/676f7d733d674bb900f48f8f2a009aeda8f1ccab/rtl/alu.sv) · [Testbench](https://github.com/CircuitSage25/Constrained-Random-Verification/blob/676f7d733d674bb900f48f8f2a009aeda8f1ccab/tb/bench.sv) · [Summary](https://github.com/CircuitSage25/Constrained-Random-Verification/blob/676f7d733d674bb900f48f8f2a009aeda8f1ccab/results/summary.txt) · [Synthesis](https://github.com/CircuitSage25/Constrained-Random-Verification/blob/676f7d733d674bb900f48f8f2a009aeda8f1ccab/results/synthesis.txt)

One unconstrained opcode selection run missed a shift. The first 12 randomized transactions now target one legal opcode each. The remaining 500 let the solver choose. Two runs of seed 42 give identical CSV output. Seed 73 gives a different stream.

![Constrained ALU simulation](evidence/14.png)

**Scope** · Eight-bit ALU configuration. **Next experiment** · Measure operand bias across more seeds.

<a name="lab-15"></a>

## FIFO coverage

[Design](https://github.com/CircuitSage25/Functional-Coverage-Lab/blob/412685a15ed0914edb39bba29e2e42f715a11b4d/rtl/fifo.sv) · [Testbench](https://github.com/CircuitSage25/Functional-Coverage-Lab/blob/412685a15ed0914edb39bba29e2e42f715a11b4d/tb/bench.sv) · [Summary](https://github.com/CircuitSage25/Functional-Coverage-Lab/blob/412685a15ed0914edb39bba29e2e42f715a11b4d/results/summary.txt) · [Synthesis](https://github.com/CircuitSage25/Functional-Coverage-Lab/blob/412685a15ed0914edb39bba29e2e42f715a11b4d/results/synthesis.txt)

Fill and drain reach 10 of 20 cross bins. Adding idle and simultaneous requests at all five depths reaches 20. The native per-bin counts match the independent matrix. A queue separately checks data order.

![FIFO coverage simulation](evidence/15.png)

**Scope** · One four-entry synchronous FIFO. **Next experiment** · Cross resets with pointer wraparound.
