# SystemVerilog verification

[Portfolio](README.md) · [Tracker](PROJECT_TRACKER.md) · [Tested revisions](evidence/systemverilog.json) · [Setup](TOOLS_AND_SETUP.md)

Five labs exercise SystemVerilog interfaces, classes, concurrent assertions, constrained randomization and functional coverage. Each test deliberately corrupts a sample or protocol signal before running the clean simulation. Across the five labs, nine negative tests produced the expected diagnostics.

| Lab | Clean simulation | Published revision and CI |
|---|---|---|
| [Packet decoder](https://github.com/CircuitSage25/SystemVerilog-Fundamentals) | 65,536 words, then 131,072 netlist inputs | [Passed · `cf140ea`](https://github.com/CircuitSage25/SystemVerilog-Fundamentals/actions/runs/52228344684) |
| [Register bank](https://github.com/CircuitSage25/SystemVerilog-OOP-Lab) | 128 masked writes and 264 reads | [Passed · `f09a477`](https://github.com/CircuitSage25/SystemVerilog-OOP-Lab/actions/runs/52228541845) |
| [Protocol assertions](https://github.com/CircuitSage25/SystemVerilog-Assertions) | 259 accepts, 258 retirements and one cancellation | [Passed · `09583fd`](https://github.com/CircuitSage25/SystemVerilog-Assertions/actions/runs/52228261264) |
| [Constrained ALU](https://github.com/CircuitSage25/Constrained-Random-Verification) | 576 directed and 512 constrained cases per run | [Passed · `96bfcb2`](https://github.com/CircuitSage25/Constrained-Random-Verification/actions/runs/52228461221) |
| [FIFO coverage](https://github.com/CircuitSage25/Functional-Coverage-Lab) | 20 of 20 command × depth bins and 12 ordered reads | [Passed · `9956078`](https://github.com/CircuitSage25/Functional-Coverage-Lab/actions/runs/52228262008) |

## Reproduce the measurements

From a lab checkout, use a Python 3.12 virtual environment, install `requirements.txt` and run `make verify`. The launcher selects the pinned Verilator binary directly, even with an older installation on PATH. Verilator 5.054 uses timed execution, assertions and VCD tracing. The constrained lab uses Z3 4.15.4. The coverage lab also enables native user coverage. Open `build/trace.vcd` in GTKWave. The screenshots show selected times from the clean runs.

The linked Actions jobs reproduce simulation and compare the checked-in summaries. Locally, `make synth` ran Yosys 0.52 on each hardware module and checked the generic netlist. The decoder also uses sv2v 0.0.13 and `make netlist` with Icarus 12.0. The class, constraint, assertion and coverage code runs in simulation. These checks do not establish FPGA timing, physical behavior or formal correctness.

<a name="lab-11"></a>

## Packet decoder

[Design](https://github.com/CircuitSage25/SystemVerilog-Fundamentals/blob/cf140eae83e84a0294758903187a00471bdc708a/rtl/decoder.sv) · [Testbench](https://github.com/CircuitSage25/SystemVerilog-Fundamentals/blob/cf140eae83e84a0294758903187a00471bdc708a/tb/bench.sv) · [Summary](https://github.com/CircuitSage25/SystemVerilog-Fundamentals/blob/cf140eae83e84a0294758903187a00471bdc708a/results/summary.txt) · [Synthesis](https://github.com/CircuitSage25/SystemVerilog-Fundamentals/blob/cf140eae83e84a0294758903187a00471bdc708a/results/synthesis.txt)

The two words `2A5C` and `2A5D` differ by one bit. Only `2A5D` routes A5 to lane 2. A separate Icarus test checks all valid and invalid encodings of the synthesized interface.

![Packet decoder simulation](evidence/11.png)

**Scope** · Single-cycle decoder with no buffering. **Next experiment** · Add a ready/valid input buffer.

<a name="lab-12"></a>

## Register bank

[Design](https://github.com/CircuitSage25/SystemVerilog-OOP-Lab/blob/f09a477d1c55b832dfbcfbe9e1d7839e40af8b7a/rtl/register_bank.sv) · [Testbench](https://github.com/CircuitSage25/SystemVerilog-OOP-Lab/blob/f09a477d1c55b832dfbcfbe9e1d7839e40af8b7a/tb/bench.sv) · [Summary](https://github.com/CircuitSage25/SystemVerilog-OOP-Lab/blob/f09a477d1c55b832dfbcfbe9e1d7839e40af8b7a/results/summary.txt) · [Synthesis](https://github.com/CircuitSage25/SystemVerilog-OOP-Lab/blob/f09a477d1c55b832dfbcfbe9e1d7839e40af8b7a/results/synthesis.txt)

The driver accepts a base transaction handle. Its derived writes use byte strobes. Mask 10 writes A7 into the high byte while preserving the earlier low byte 38.

![Register bank simulation](evidence/12.png)

**Scope** · Single-port register bank. **Next experiment** · Queue multiple outstanding transactions.

<a name="lab-13"></a>

## Protocol assertions

[Design](https://github.com/CircuitSage25/SystemVerilog-Assertions/blob/09583fd5ff11aff70ec13a64415b759215785fbd/rtl/responder.sv) · [Testbench](https://github.com/CircuitSage25/SystemVerilog-Assertions/blob/09583fd5ff11aff70ec13a64415b759215785fbd/tb/bench.sv) · [Summary](https://github.com/CircuitSage25/SystemVerilog-Assertions/blob/09583fd5ff11aff70ec13a64415b759215785fbd/results/summary.txt) · [Synthesis](https://github.com/CircuitSage25/SystemVerilog-Assertions/blob/09583fd5ff11aff70ec13a64415b759215785fbd/results/synthesis.txt)

The producer holds a response during a stall and accepts a replacement on the retirement edge. Each of five independent fault runs must fail with its own assertion signature.

![Protocol assertions simulation](evidence/13.png)

**Scope** · Simulation over finite traces. **Next experiment** · Prove response stability for arbitrary stalls.

<a name="lab-14"></a>

## Constrained ALU

[Design](https://github.com/CircuitSage25/Constrained-Random-Verification/blob/96bfcb24ced7c43e2d8fc336423e32ca827a93a9/rtl/alu.sv) · [Testbench](https://github.com/CircuitSage25/Constrained-Random-Verification/blob/96bfcb24ced7c43e2d8fc336423e32ca827a93a9/tb/bench.sv) · [Summary](https://github.com/CircuitSage25/Constrained-Random-Verification/blob/96bfcb24ced7c43e2d8fc336423e32ca827a93a9/results/summary.txt) · [Synthesis](https://github.com/CircuitSage25/Constrained-Random-Verification/blob/96bfcb24ced7c43e2d8fc336423e32ca827a93a9/results/synthesis.txt)

One unconstrained opcode selection run missed a shift. The first 12 randomized transactions now target one legal opcode each. The remaining 500 let the solver choose. Two runs of seed 42 give identical CSV output. Seed 73 gives a different stream.

![Constrained ALU simulation](evidence/14.png)

**Scope** · Eight-bit ALU configuration. **Next experiment** · Measure operand bias across more seeds.

<a name="lab-15"></a>

## FIFO coverage

[Design](https://github.com/CircuitSage25/Functional-Coverage-Lab/blob/9956078b7f2095a133da77ec44a6ecf175a18998/rtl/fifo.sv) · [Testbench](https://github.com/CircuitSage25/Functional-Coverage-Lab/blob/9956078b7f2095a133da77ec44a6ecf175a18998/tb/bench.sv) · [Summary](https://github.com/CircuitSage25/Functional-Coverage-Lab/blob/9956078b7f2095a133da77ec44a6ecf175a18998/results/summary.txt) · [Synthesis](https://github.com/CircuitSage25/Functional-Coverage-Lab/blob/9956078b7f2095a133da77ec44a6ecf175a18998/results/synthesis.txt)

Fill and drain reach 10 of 20 cross bins. Adding idle and simultaneous requests at all five depths reaches 20. The native per-bin counts match the independent matrix. A queue separately checks data order.

![FIFO coverage simulation](evidence/15.png)

**Scope** · One four-entry synchronous FIFO. **Next experiment** · Cross resets with pointer wraparound.
