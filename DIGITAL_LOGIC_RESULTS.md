# Digital logic and sequential circuits

## Portfolio infrastructure

| Repository | GitHub | Implementation | Verification | Tools and checks | Result | Limit and next step |
|---|---|---|---|---|---|---|
| CircuitSage25 | [CircuitSage25](https://github.com/CircuitSage25/CircuitSage25) | IMPLEMENTED | VERIFIED | Python, Git, local link check and remote commit comparison | Profile and original SVG assets present | Refresh links as projects are published |
| ECE-Engineering-Portfolio | [ECE-Engineering-Portfolio](https://github.com/CircuitSage25/ECE-Engineering-Portfolio) | IMPLEMENTED | VERIFIED | Python, Git, numbering and local link checks | 50 unique projects in 10 phases | Maintain evidence for each subsequent phase |

## Verification results

[Revisions and CI runs](VERIFICATION.md) · [Tested commits](evidence/digital_logic.json)

The five waveform comparisons check 39 outputs against their synthesized counterparts. Each test also records its injected fault diagnostics in `build/faults.txt`.

Each suite runs against the Verilog source using **Icarus Verilog 12.0** and **Verilator 5.032**, then against a flattened **Yosys 0.52** generic netlist using Icarus. Each of the three runs must pass the testbench assertions. Counts below are per execution. Three intentionally faulty copies per project were also tested. All 15 faults were detected.

| Repository | GitHub | Implementation | Verification | Tests | Result | Limit | Next experiment |
|---|---|---|---|---|---|---|---|
| Verilog-Digital-Logic-Library | [Verilog-Digital-Logic-Library](https://github.com/CircuitSage25/Verilog-Digital-Logic-Library) | IMPLEMENTED | VERIFIED | All 2,048 binary inputs | 3/3 clean runs, 3/3 faults caught | Four-bit data | Parameterize width |
| Verilog-Arithmetic-Circuits | [Verilog-Arithmetic-Circuits](https://github.com/CircuitSage25/Verilog-Arithmetic-Circuits) | IMPLEMENTED | VERIFIED | 1,024 input vectors across both modes | 3/3 clean runs, 3/3 faults caught | Unmapped delay | Compare mapped delays |
| Verilog-Sequential-Circuits | [Verilog-Sequential-Circuits](https://github.com/CircuitSage25/Verilog-Sequential-Circuits) | IMPLEMENTED | VERIFIED | 274 cycles, all 64 control patterns | 3/3 clean runs, 3/3 faults caught | Ideal clock | Prove hold properties |
| HDLBits-Verilog-Solutions | [HDLBits-Verilog-Solutions](https://github.com/CircuitSage25/HDLBits-Verilog-Solutions) | IMPLEMENTED | VERIFIED | 512 cycles, all 128 adder inputs | 3/3 clean runs, 3/3 faults caught | No external acceptance | Expand the exercise set |
| FSM-Design-Collection | [FSM-Design-Collection](https://github.com/CircuitSage25/FSM-Design-Collection) | IMPLEMENTED | VERIFIED | 2,339 cycles, all 12 credit and payment pairs | 3/3 clean runs, 3/3 faults caught | Ideal tick source | Prove eventual service |

## Simulation screenshots

The following Chromium screenshots display selected intervals from actual Icarus VCD files, with console output from the complete runs. Recreate the traces with `make verify` in each repository. Inspect `build/trace.vcd` and `build/netlist.vcd` in GTKWave. The simulations use ideal digital timing. No physical FPGA, silicon or PCB measurements were made.

### 1. Priority, routing and comparison

[Verilog-Digital-Logic-Library](https://github.com/CircuitSage25/Verilog-Digital-Logic-Library) · `PASS 2048 vectors | all 11 input bits | 4 select codes | 16 request masks`

![Priority, routing and comparison](evidence/01.png)

### 2. Add, subtract and flags

[Verilog-Arithmetic-Circuits](https://github.com/CircuitSage25/Verilog-Arithmetic-Circuits) · `PASS 1024 vectors | 512 add | 512 subtract | carry, borrow, overflow, zero`

![Add, subtract and flags](evidence/02.png)

### 3. Latch transparency and wraparound

[Verilog-Sequential-Circuits](https://github.com/CircuitSage25/Verilog-Sequential-Circuits) · `PASS 274 cycles | 64 controls | up wraps 4 | down wraps 4`

![Latch transparency and wraparound](evidence/03.png)

### 4. Five HDLBits exercises

[HDLBits-Verilog-Solutions](https://github.com/CircuitSage25/HDLBits-Verilog-Solutions) · `PASS 512 cycles | 5 exercises | 256 bytes | 128 adder inputs | 5 reset edges`

![Five HDLBits exercises](evidence/04.png)

### 5. Sequence, traffic and vending control

[FSM-Design-Collection](https://github.com/CircuitSage25/FSM-Design-Collection) · `PASS 2339 cycles | 206 matches | 528 sales | 5 change | 12 credit/coin pairs`

![Sequence, traffic and vending control](evidence/05.png)
