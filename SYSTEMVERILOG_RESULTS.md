# SystemVerilog verification

[Portfolio](README.md) · [Tracker](PROJECT_TRACKER.md) · [Tested revisions](evidence/systemverilog.json) · [Setup](TOOLS_AND_SETUP.md)

Five labs exercise SystemVerilog interfaces, classes, concurrent assertions, constrained randomization and functional coverage. Each test deliberately corrupts a sample or protocol signal before running the clean simulation. Across the five labs, nine negative tests produced the expected diagnostics.

| Lab | Clean simulation | Published revision and CI |
|---|---|---|
| [Packet decoder](https://github.com/CircuitSage25/SystemVerilog-Fundamentals) | 65,536 words, then 131,072 netlist inputs | [Passed · `b041b31`](https://github.com/CircuitSage25/SystemVerilog-Fundamentals/actions/runs/52449981672) |
| [Register bank](https://github.com/CircuitSage25/SystemVerilog-OOP-Lab) | 128 masked writes and 264 reads | [Passed · `ea9ab67`](https://github.com/CircuitSage25/SystemVerilog-OOP-Lab/actions/runs/52449982054) |
| [Protocol assertions](https://github.com/CircuitSage25/SystemVerilog-Assertions) | 259 accepts, 258 retirements and one cancellation | [Passed · `a1f472e`](https://github.com/CircuitSage25/SystemVerilog-Assertions/actions/runs/52449984959) |
| [Constrained ALU](https://github.com/CircuitSage25/Constrained-Random-Verification) | 576 directed and 512 constrained cases per run | [Passed · `d13515f`](https://github.com/CircuitSage25/Constrained-Random-Verification/actions/runs/52449985524) |
| [FIFO coverage](https://github.com/CircuitSage25/Functional-Coverage-Lab) | 20 of 20 command × depth bins and 12 ordered reads | [Passed · `1cfd96e`](https://github.com/CircuitSage25/Functional-Coverage-Lab/actions/runs/52449985262) |

## Reproduce the measurements

From a lab checkout, use a Python 3.12 virtual environment, install `requirements.txt` and run `make verify`. The launcher selects the pinned Verilator binary directly, even with an older installation on PATH. Verilator 5.054 uses timed execution, assertions and VCD tracing. The constrained lab uses Z3 4.15.4. The coverage lab also enables native user coverage. Open `build/trace.vcd` in GTKWave. The annotated references include run summaries. The native GTKWave screenshots show the clean Verilator traces at the selected markers.

The linked Actions jobs reproduce simulation and compare the checked-in summaries. Locally, `make synth` ran Yosys 0.52 on each hardware module and checked the generic netlist. The decoder also uses sv2v 0.0.13 and `make netlist` with Icarus 12.0. The class, constraint, assertion and coverage code runs in simulation. These checks do not establish FPGA timing, physical behavior or formal correctness.

<a name="lab-11"></a>

## Packet decoder

[Design](https://github.com/CircuitSage25/SystemVerilog-Fundamentals/blob/b041b31db8b258b313e46b60b7c5124e9c698bc6/rtl/decoder.sv) · [Testbench](https://github.com/CircuitSage25/SystemVerilog-Fundamentals/blob/b041b31db8b258b313e46b60b7c5124e9c698bc6/tb/bench.sv) · [Summary](https://github.com/CircuitSage25/SystemVerilog-Fundamentals/blob/b041b31db8b258b313e46b60b7c5124e9c698bc6/results/summary.txt) · [Synthesis](https://github.com/CircuitSage25/SystemVerilog-Fundamentals/blob/b041b31db8b258b313e46b60b7c5124e9c698bc6/results/synthesis.txt)

The two words `2A5C` and `2A5D` differ by one bit. Only `2A5D` routes A5 to lane 2. A separate Icarus test checks all valid and invalid encodings of the synthesized interface.

### Simulation Results (Required)

The valid word `2A5D` must route `A5` to lane 2 alone. Changing the checksum to `C` must suppress every lane and raise an error.

![Packet decoder simulation](evidence/11.png)

### Simulation Results (Observed)

**10846.5 ns** · For `word=2A5D`, the decoder shows `enable=4`, `bytes_out[2]=A5` and `error=0`.

![GTKWave capture of Packet decoder – one valid checksum](evidence/native/11.png)

[GTKWave replay instructions](https://github.com/CircuitSage25/SystemVerilog-Fundamentals/tree/b041b31db8b258b313e46b60b7c5124e9c698bc6#simulation-results-observed)

**Scope** · Single-cycle decoder with no buffering. **Next experiment** · Add a ready/valid input buffer.

<a name="lab-12"></a>

## Register bank

[Design](https://github.com/CircuitSage25/SystemVerilog-OOP-Lab/blob/ea9ab677f0e3959361d1a8bf0fff01f88b81e4d3/rtl/register_bank.sv) · [Testbench](https://github.com/CircuitSage25/SystemVerilog-OOP-Lab/blob/ea9ab677f0e3959361d1a8bf0fff01f88b81e4d3/tb/bench.sv) · [Summary](https://github.com/CircuitSage25/SystemVerilog-OOP-Lab/blob/ea9ab677f0e3959361d1a8bf0fff01f88b81e4d3/results/summary.txt) · [Synthesis](https://github.com/CircuitSage25/SystemVerilog-OOP-Lab/blob/ea9ab677f0e3959361d1a8bf0fff01f88b81e4d3/results/synthesis.txt)

The driver accepts a base transaction handle. Its derived writes use byte strobes. Mask 10 writes A7 into the high byte while preserving the earlier low byte 38.

### Simulation Results (Required)

With byte mask `10` in binary, writing `A739` over `0038` must replace only the upper byte.

![Register bank simulation](evidence/12.png)

### Simulation Results (Observed)

**506 ns** · Address 0 reads `A738`. The new high byte is `A7` and the low byte remains `38`.

![GTKWave capture of Register bank – byte enables](evidence/native/12.png)

[GTKWave replay instructions](https://github.com/CircuitSage25/SystemVerilog-OOP-Lab/tree/ea9ab677f0e3959361d1a8bf0fff01f88b81e4d3#simulation-results-observed)

**Scope** · Single-port register bank. **Next experiment** · Queue multiple outstanding transactions.

<a name="lab-13"></a>

## Protocol assertions

[Design](https://github.com/CircuitSage25/SystemVerilog-Assertions/blob/a1f472ef124abfcdc4f5496fbe8a913b877db4d8/rtl/responder.sv) · [Testbench](https://github.com/CircuitSage25/SystemVerilog-Assertions/blob/a1f472ef124abfcdc4f5496fbe8a913b877db4d8/tb/bench.sv) · [Summary](https://github.com/CircuitSage25/SystemVerilog-Assertions/blob/a1f472ef124abfcdc4f5496fbe8a913b877db4d8/results/summary.txt) · [Synthesis](https://github.com/CircuitSage25/SystemVerilog-Assertions/blob/a1f472ef124abfcdc4f5496fbe8a913b877db4d8/results/synthesis.txt)

The producer holds a response during a stall and accepts a replacement on the retirement edge. Each of five independent fault runs must fail with its own assertion signature.

### Simulation Results (Required)

A pending reply must remain valid and stable until the consumer accepts it, even if the request tag changes.

![Protocol assertions simulation](evidence/13.png)

### Simulation Results (Observed)

**25 ns** · `reply=A5` and `valid=1` remain stable while `take=0` and the incoming `tag` is already `37`.

![GTKWave capture of Response channel – backpressure](evidence/native/13.png)

[GTKWave replay instructions](https://github.com/CircuitSage25/SystemVerilog-Assertions/tree/a1f472ef124abfcdc4f5496fbe8a913b877db4d8#simulation-results-observed)

**Scope** · Simulation over finite traces. **Next experiment** · Prove response stability for arbitrary stalls.

<a name="lab-14"></a>

## Constrained ALU

[Design](https://github.com/CircuitSage25/Constrained-Random-Verification/blob/d13515fbce8560e2844e99fd2756562f47edbedd/rtl/alu.sv) · [Testbench](https://github.com/CircuitSage25/Constrained-Random-Verification/blob/d13515fbce8560e2844e99fd2756562f47edbedd/tb/bench.sv) · [Summary](https://github.com/CircuitSage25/Constrained-Random-Verification/blob/d13515fbce8560e2844e99fd2756562f47edbedd/results/summary.txt) · [Synthesis](https://github.com/CircuitSage25/Constrained-Random-Verification/blob/d13515fbce8560e2844e99fd2756562f47edbedd/results/synthesis.txt)

One unconstrained opcode selection run missed a shift. The first 12 randomized transactions now target one legal opcode each. The remaining 500 let the solver choose. Two runs of seed 42 give identical CSV output. Seed 73 gives a different stream.

### Simulation Results (Required)

For opcode 2, the ALU must compute a bitwise AND. The operands `7A` and `4B` should yield `4A` with all five flags clear.

![Constrained ALU simulation](evidence/14.png)

### Simulation Results (Observed)

**578.5 ns** · The seeded transaction shows `op=2`, `a=7A`, `b=4B` and `result=4A`. All five flags are low.

![GTKWave capture of ALU – random stimulus](evidence/native/14.png)

[GTKWave replay instructions](https://github.com/CircuitSage25/Constrained-Random-Verification/tree/d13515fbce8560e2844e99fd2756562f47edbedd#simulation-results-observed)

**Scope** · Eight-bit ALU configuration. **Next experiment** · Measure operand bias across more seeds.

<a name="lab-15"></a>

## FIFO coverage

[Design](https://github.com/CircuitSage25/Functional-Coverage-Lab/blob/1cfd96e30f063bb73de1f3aaf262496310e8fa68/rtl/fifo.sv) · [Testbench](https://github.com/CircuitSage25/Functional-Coverage-Lab/blob/1cfd96e30f063bb73de1f3aaf262496310e8fa68/tb/bench.sv) · [Summary](https://github.com/CircuitSage25/Functional-Coverage-Lab/blob/1cfd96e30f063bb73de1f3aaf262496310e8fa68/results/summary.txt) · [Synthesis](https://github.com/CircuitSage25/Functional-Coverage-Lab/blob/1cfd96e30f063bb73de1f3aaf262496310e8fa68/results/synthesis.txt)

Fill and drain reach 10 of 20 cross bins. Adding idle and simultaneous requests at all five depths reaches 20. The native per-bin counts match the independent matrix. A queue separately checks data order.

### Simulation Results (Required)

A full four-entry FIFO must reject the fifth push. The next successful pop must return the oldest byte, `0B`.

![FIFO coverage simulation](evidence/15.png)

### Simulation Results (Observed)

**76 ns** · After the pop, `dout=0B`, `read_ok=1` and `level=3`. The rejected write did not overwrite the oldest byte.

![GTKWave capture of FIFO – full boundary](evidence/native/15.png)

[GTKWave replay instructions](https://github.com/CircuitSage25/Functional-Coverage-Lab/tree/1cfd96e30f063bb73de1f3aaf262496310e8fa68#simulation-results-observed)

**Scope** · One four-entry synchronous FIFO. **Next experiment** · Cross resets with pointer wraparound.
