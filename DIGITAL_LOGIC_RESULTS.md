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

The annotated references combine Icarus traces with console output. The native GTKWave screenshots show the same tests at the selected markers. Recreate the traces with `make verify` in each repository. Inspect `build/trace.vcd` and `build/netlist.vcd` in GTKWave. The simulations use ideal digital timing. No physical FPGA, silicon or PCB measurements were made.

### 1. Priority, routing and comparison

[Verilog-Digital-Logic-Library](https://github.com/CircuitSage25/Verilog-Digital-Logic-Library) · `PASS 2048 vectors | all 11 input bits | 4 select codes | 16 request masks`

#### Simulation Results (Required)

For request mask `0100`, the priority encoder must select bit 2 and assert `valid`.

![Priority, routing and comparison](evidence/01.png)

#### Simulation Results (Observed)

**512.5 ns** · `a=4` selects `index=2` with `valid=1`. The comparator also reports `gt=1` for `b=0`.

![GTKWave capture of Routing and priority encoding](evidence/native/01.png)

[GTKWave replay instructions](https://github.com/CircuitSage25/Verilog-Digital-Logic-Library/tree/07d654f65c59c85a33483343612a71f6f96eee93#simulation-results-observed)

### 2. Add, subtract and flags

[Verilog-Arithmetic-Circuits](https://github.com/CircuitSage25/Verilog-Arithmetic-Circuits) · `PASS 1024 vectors | 512 add | 512 subtract | carry, borrow, overflow, zero`

#### Simulation Results (Required)

Adding `0xF` and `0x1` with no carry in must produce zero in four bits, a carry and no signed overflow.

![Add, subtract and flags](evidence/02.png)

#### Simulation Results (Observed)

**964.5 ns** · Both adders show `0x10`. The low nibble is `0`, `carry_borrow=1`, `zero=1` and `overflow=0`.

![GTKWave capture of Four-bit arithmetic](evidence/native/02.png)

[GTKWave replay instructions](https://github.com/CircuitSage25/Verilog-Arithmetic-Circuits/tree/450143dce830e9bd8248b88097634eb7f60f4486#simulation-results-observed)

### 3. Latch transparency and wraparound

[Verilog-Sequential-Circuits](https://github.com/CircuitSage25/Verilog-Sequential-Circuits) · `PASS 274 cycles | 64 controls | up wraps 4 | down wraps 4`

#### Simulation Results (Required)

A downward count from zero must wrap to `0xF`. A parallel load must take priority over the serial shift.

![Latch transparency and wraparound](evidence/03.png)

#### Simulation Results (Observed)

**176 ns** · After the 175 ns edge, `count=F` and `shift=81` with `load=1`.

![GTKWave capture of Storage and counter rollover](evidence/native/03.png)

[GTKWave replay instructions](https://github.com/CircuitSage25/Verilog-Sequential-Circuits/tree/a0a258e3b119da0306a94fd3ca7a80991df8378a#simulation-results-observed)

### 4. Five HDLBits exercises

[HDLBits-Verilog-Solutions](https://github.com/CircuitSage25/HDLBits-Verilog-Solutions) · `PASS 512 cycles | 5 exercises | 256 bytes | 128 adder inputs | 5 reset edges`

#### Simulation Results (Required)

The decade counter must wrap after nine. The register must capture the input byte on the rising edge.

![Five HDLBits exercises](evidence/04.png)

#### Simulation Results (Observed)

**106 ns** · After the 105 ns edge, `decade=0` and `q=0A`. Reversing the bits of `0A` gives `50`.

![GTKWave capture of Five HDLBits exercises](evidence/native/04.png)

[GTKWave replay instructions](https://github.com/CircuitSage25/HDLBits-Verilog-Solutions/tree/f425dc0304edca61705449a35dcea5e30f502a6d#simulation-results-observed)

### 5. Sequence, traffic and vending control

[FSM-Design-Collection](https://github.com/CircuitSage25/FSM-Design-Collection) · `PASS 2339 cycles | 206 matches | 528 sales | 5 change | 12 credit/coin pairs`

#### Simulation Results (Required)

The stream `10101` must yield two overlapping matches. The Mealy output leads the Moore output at each match.

![Sequence, traffic and vending control](evidence/05.png)

#### Simulation Results (Observed)

**37 ns** · After the first matching edge at 35 ns, `moore=1` and `mealy=0`. The next matching edge is at 55 ns.

![GTKWave capture of Sequence, traffic and payment control](evidence/native/05.png)

[GTKWave replay instructions](https://github.com/CircuitSage25/FSM-Design-Collection/tree/d33bc9e4381f413041cc487adf9e1097c140fbab#simulation-results-observed)
