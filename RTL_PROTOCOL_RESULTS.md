# RTL design and hardware protocols

[Portfolio](README.md) · [Project tracker](PROJECT_TRACKER.md) · [Digital logic results](DIGITAL_LOGIC_RESULTS.md) · [Tested revisions](evidence/rtl_revisions.json)

**5 projects · 25 passing simulations · 15 injected faults detected**

Each project has two self-checking benches. The standalone Verilog-2005 bench runs in Icarus on both RTL and the synthesized netlist. The SystemVerilog bench runs on RTL in Icarus and Verilator and on the netlist in Icarus. The counts below describe one execution of each bench.

| Project | SystemVerilog bench | Verilog-2005 bench | GitHub Actions |
|---|---|---|---|
| [32-bit ALU](https://github.com/CircuitSage25/ALU32-RTL-Design) | 66,560 vectors at W=32 | All 4,096 cases at W=4 | [Passed · `383b399`](https://github.com/CircuitSage25/ALU32-RTL-Design/actions/runs/52449971953) |
| [UART](https://github.com/CircuitSage25/UART-Controller-RTL) | 258 TX and 259 RX frames | 256 gapless RX bytes and mid-TX reset | [Passed · `c73b0dd`](https://github.com/CircuitSage25/UART-Controller-RTL/actions/runs/52449971990) |
| [SPI and I²C](https://github.com/CircuitSage25/SPI-I2C-Protocol-Controllers) | 256 SPI exchanges, 48 raw I²C attempts, 256 register writes and 256 reads | Concurrent traffic and a stretched STOP | [Passed · `6a37458`](https://github.com/CircuitSage25/SPI-I2C-Protocol-Controllers/actions/runs/52449974749) |
| [Asynchronous FIFO](https://github.com/CircuitSage25/Asynchronous-FIFO-Design) | 745 ordered reads with three clock pairs | Reset at full and 128 ordered bytes on coincident edges | [Passed · `a2abe9c`](https://github.com/CircuitSage25/Asynchronous-FIFO-Design/actions/runs/52449975056) |
| [AXI4-Lite](https://github.com/CircuitSage25/AXI4-Lite-Controller) | 288 writes and 576 reads with independent stalls | 64 writes and 64 reads under sustained VALID | [Passed · `4390ce9`](https://github.com/CircuitSage25/AXI4-Lite-Controller/actions/runs/52449974745) |

## Reproduce the checks

Run `python3 scripts/verify_rtl.py` from this portfolio with Git, Python 3 and Icarus Verilog installed. The [runner](scripts/verify_rtl.py) fetches the five exact revisions into temporary directories, runs each standalone Verilog test and compares all seven annotated screenshots with the source repositories. It requires network access.

For a full regression, follow the [tool setup](TOOLS_AND_SETUP.md) and run `make verify` in a design repository. Inspect `build/trace.vcd` and `build/netlist.vcd` with GTKWave. The annotated references include console summaries. The native GTKWave screenshots show the same RTL simulation at the selected markers.

## Waveform comparison

[Compare the VCD files](scripts/compare_traces.py) with `python3 scripts/compare_traces.py ../` after running `make verify` in the five sibling directories. You can also pass the extracted `Waveforms` directory as the argument.

All 39 monitored output signals matched between RTL and netlist at every recorded timestamp after settling. The comparison begins at time zero for the ALU and at the first reset edge for the clocked designs. AXI response bits can differ before reset because synthesis ties constant bits low. The traces cover the SystemVerilog regression and contain no physical delay model.

Local tools were Icarus Verilog 12.0, Verilator 5.032 and Yosys 0.52. This evidence covers functional simulation and generic synthesis. Physical timing, CDC signoff, electrical compliance and board testing remain separate tasks.

<a name="project-6"></a>

## 06 · 32-bit ALU

[RTL](https://github.com/CircuitSage25/ALU32-RTL-Design/blob/383b399c12e30619422799d6da76ca61110ada3d/rtl/design.v) · [Verilog test](https://github.com/CircuitSage25/ALU32-RTL-Design/blob/383b399c12e30619422799d6da76ca61110ada3d/tb/check_v.v) · [SystemVerilog bench](https://github.com/CircuitSage25/ALU32-RTL-Design/blob/383b399c12e30619422799d6da76ca61110ada3d/tb/bench.sv) · [Coverage](https://github.com/CircuitSage25/ALU32-RTL-Design/blob/383b399c12e30619422799d6da76ca61110ada3d/results/coverage.txt) · [Synthesis](https://github.com/CircuitSage25/ALU32-RTL-Design/blob/383b399c12e30619422799d6da76ca61110ada3d/results/synthesis.txt) · [Fault log](https://github.com/CircuitSage25/ALU32-RTL-Design/blob/383b399c12e30619422799d6da76ca61110ada3d/results/faults.txt)

At 16 ns, adding one to `0x7FFFFFFF` sets signed overflow without unsigned carry. The smaller four-bit build also checks every operand and opcode combination, including the four reserved opcodes.

[Verilog-2005 result](https://github.com/CircuitSage25/ALU32-RTL-Design/blob/383b399c12e30619422799d6da76ca61110ada3d/results/verilog.txt) · `PASS W=4 | 4096 exhaustive operand and opcode combinations | all five flags`

### Simulation Results (Required)

Adding `0x7FFFFFFF` and `1` must produce `0x80000000` with signed overflow and no unsigned carry.

![32-bit ALU RTL simulation with full test summaries](evidence/06.png)

### Simulation Results (Observed)

**16.5 ns** · `result=80000000`, `overflow=1`, `negative=1` and `carry=0`.

![GTKWave capture of ALU – signed overflow](evidence/native/06.png)

[GTKWave replay instructions](https://github.com/CircuitSage25/ALU32-RTL-Design/tree/383b399c12e30619422799d6da76ca61110ada3d#simulation-results-observed)

**Scope** · Exhaustive only at four bits. **Next experiment** · Compare mapped 8-, 16- and 32-bit adders.

<a name="project-7"></a>

## 07 · UART

[RTL](https://github.com/CircuitSage25/UART-Controller-RTL/blob/c73b0dd367b9145f35d9f804b35093ad3c9f23ba/rtl/design.v) · [Verilog test](https://github.com/CircuitSage25/UART-Controller-RTL/blob/c73b0dd367b9145f35d9f804b35093ad3c9f23ba/tb/check_v.v) · [SystemVerilog bench](https://github.com/CircuitSage25/UART-Controller-RTL/blob/c73b0dd367b9145f35d9f804b35093ad3c9f23ba/tb/bench.sv) · [Coverage](https://github.com/CircuitSage25/UART-Controller-RTL/blob/c73b0dd367b9145f35d9f804b35093ad3c9f23ba/results/coverage.txt) · [Synthesis](https://github.com/CircuitSage25/UART-Controller-RTL/blob/c73b0dd367b9145f35d9f804b35093ad3c9f23ba/results/synthesis.txt) · [Fault log](https://github.com/CircuitSage25/UART-Controller-RTL/blob/c73b0dd367b9145f35d9f804b35093ad3c9f23ba/results/faults.txt)

The divider changes at 110 ns while TX sends `A5` and RX receives `FF`. Both frames keep eight clocks per bit. The second bench drives all 256 bytes without additional idle clocks and resets the transmitter in the middle of a byte.

[Verilog-2005 result](https://github.com/CircuitSage25/UART-Controller-RTL/blob/c73b0dd367b9145f35d9f804b35093ad3c9f23ba/results/verilog.txt) · `PASS 256 gapless RX bytes | divisors 0 through 7 clamped | mid-TX reset and restart`

### Simulation Results (Required)

A divider change during a frame must leave the active bit period unchanged. The receiver must accept `FF` without a framing error.

![UART RTL simulation with full test summaries](evidence/07.png)

### Simulation Results (Observed)

**820 ns** · `rx_valid=1`, `rx_data=FF` and `framing_error=0` after the divider changed at 110 ns.

![GTKWave capture of UART – independent transmit and receive](evidence/native/07.png)

[GTKWave replay instructions](https://github.com/CircuitSage25/UART-Controller-RTL/tree/c73b0dd367b9145f35d9f804b35093ad3c9f23ba#simulation-results-observed)

**Scope** · 8N1 with single-point sampling. **Next experiment** · Sweep RX sampling phase and baud error.

<a name="project-8"></a>

## 08 · SPI and I²C

[RTL](https://github.com/CircuitSage25/SPI-I2C-Protocol-Controllers/blob/6a37458910f6f34674e85bcaf52690acf78888c6/rtl/design.v) · [Verilog test](https://github.com/CircuitSage25/SPI-I2C-Protocol-Controllers/blob/6a37458910f6f34674e85bcaf52690acf78888c6/tb/check_v.v) · [SystemVerilog bench](https://github.com/CircuitSage25/SPI-I2C-Protocol-Controllers/blob/6a37458910f6f34674e85bcaf52690acf78888c6/tb/bench.sv) · [Coverage](https://github.com/CircuitSage25/SPI-I2C-Protocol-Controllers/blob/6a37458910f6f34674e85bcaf52690acf78888c6/results/coverage.txt) · [Synthesis](https://github.com/CircuitSage25/SPI-I2C-Protocol-Controllers/blob/6a37458910f6f34674e85bcaf52690acf78888c6/results/synthesis.txt) · [Fault log](https://github.com/CircuitSage25/SPI-I2C-Protocol-Controllers/blob/6a37458910f6f34674e85bcaf52690acf78888c6/results/faults.txt)

The two SPI endpoints exchange `A5` and `C3`. A pin-level target also stores 256 I²C register writes. The controller reads the registers in reverse order using repeated START. Separate trials check NACK, a stuck SCL timeout and a subsequent transaction without system reset.

[Verilog-2005 result](https://github.com/CircuitSage25/SPI-I2C-Protocol-Controllers/blob/6a37458910f6f34674e85bcaf52690acf78888c6/results/verilog.txt) · `PASS concurrent SPI and I2C | 12 samples with SCL held low before STOP`

### Simulation Results (Required)

**SPI mode 0 – byte exchange** · In SPI mode 0, each endpoint must sample the other byte on rising SCLK edges, starting with the most significant bit.

![SPI and I²C RTL simulation with full test summaries](evidence/08.png)

**I²C clock stretching** · The controller must wait while the target holds SCL low, then sample the address acknowledgment on the ninth clock.

![I²C target stretching SCL and acknowledging the address](evidence/08-i2c.png)

**I²C register readback** · The read must issue a repeated START and return `A5` from register `FF` without a timeout.

![I²C register read](evidence/08-read.png)

### Simulation Results (Observed)

**SPI mode 0 – byte exchange** · **680 ns** · The master received `C3` and the slave received `A5`. The master signals completion with `master_done=1`.

![GTKWave capture of SPI mode 0 – byte exchange](evidence/native/08.png)

**I²C clock stretching** · **169170 ns** · `scl_low=0` shows that the controller released SCL. The target still holds `scl_i=0` with `stretch=1` until 169189 ns.

![GTKWave capture of I²C clock stretching](evidence/native/08-i2c.png)

**I²C register readback** · **500870 ns** · Following the repeated START at 500095 ns, `read_data=A5` and `done=1` with `nack=0` and `timeout=0`.

![GTKWave capture of I²C register readback](evidence/native/08-read.png)

[GTKWave replay instructions](https://github.com/CircuitSage25/SPI-I2C-Protocol-Controllers/tree/6a37458910f6f34674e85bcaf52690acf78888c6#simulation-results-observed)

**Scope** · Mode 0 SPI and single-controller I²C with byte payloads. **Next experiment** · Add multi-byte reads and bus recovery.

<a name="project-9"></a>

## 09 · Asynchronous FIFO

[RTL](https://github.com/CircuitSage25/Asynchronous-FIFO-Design/blob/a2abe9cf3c80e62e1a81922188d0c068705c1392/rtl/design.v) · [Verilog test](https://github.com/CircuitSage25/Asynchronous-FIFO-Design/blob/a2abe9cf3c80e62e1a81922188d0c068705c1392/tb/check_v.v) · [SystemVerilog bench](https://github.com/CircuitSage25/Asynchronous-FIFO-Design/blob/a2abe9cf3c80e62e1a81922188d0c068705c1392/tb/bench.sv) · [Coverage](https://github.com/CircuitSage25/Asynchronous-FIFO-Design/blob/a2abe9cf3c80e62e1a81922188d0c068705c1392/results/coverage.txt) · [Synthesis](https://github.com/CircuitSage25/Asynchronous-FIFO-Design/blob/a2abe9cf3c80e62e1a81922188d0c068705c1392/results/synthesis.txt) · [Fault log](https://github.com/CircuitSage25/Asynchronous-FIFO-Design/blob/a2abe9cf3c80e62e1a81922188d0c068705c1392/results/faults.txt)

The first pop returns `A9`. The write side sees the freed space only after the read pointer crosses domains. Reset asserts asynchronously and releases separately on each clock. A second test flushes a full queue, stops the read clock during release and then transfers 128 fresh bytes, including 124 simultaneous push/pop pairs.

[Verilog-2005 result](https://github.com/CircuitSage25/Asynchronous-FIFO-Design/blob/a2abe9cf3c80e62e1a81922188d0c068705c1392/results/verilog.txt) · `PASS reset at full | stopped read clock | 128 ordered bytes | 124 simultaneous transfers`

### Simulation Results (Required)

The first pop must return the oldest byte, `A9`. The write side must wait for the synchronized read pointer before accepting another write.

![Asynchronous FIFO RTL simulation with full test summaries](evidence/09.png)

### Simulation Results (Observed)

**320 ns** · `rdata=A9` and `rvalid=1` while the write domain still reports `full=1` and `wready=0`.

![GTKWave capture of Dual-clock FIFO – draining a full queue](evidence/native/09.png)

[GTKWave replay instructions](https://github.com/CircuitSage25/Asynchronous-FIFO-Design/tree/a2abe9cf3c80e62e1a81922188d0c068705c1392#simulation-results-observed)

**Scope** · Digital simulation without analog metastability. **Next experiment** · Prove pointer safety across arbitrary clock interleavings.

<a name="project-10"></a>

## 10 · AXI4-Lite

[RTL](https://github.com/CircuitSage25/AXI4-Lite-Controller/blob/4390ce9d574c5a651b21f4dd31c03ef9d54428d2/rtl/design.v) · [Verilog test](https://github.com/CircuitSage25/AXI4-Lite-Controller/blob/4390ce9d574c5a651b21f4dd31c03ef9d54428d2/tb/check_v.v) · [SystemVerilog bench](https://github.com/CircuitSage25/AXI4-Lite-Controller/blob/4390ce9d574c5a651b21f4dd31c03ef9d54428d2/tb/bench.sv) · [Coverage](https://github.com/CircuitSage25/AXI4-Lite-Controller/blob/4390ce9d574c5a651b21f4dd31c03ef9d54428d2/results/coverage.txt) · [Synthesis](https://github.com/CircuitSage25/AXI4-Lite-Controller/blob/4390ce9d574c5a651b21f4dd31c03ef9d54428d2/results/synthesis.txt) · [Fault log](https://github.com/CircuitSage25/AXI4-Lite-Controller/blob/4390ce9d574c5a651b21f4dd31c03ef9d54428d2/results/faults.txt)

A read accepted on the write commit edge returns the previous word. A later read returns `1234ABCD`. The main test varies byte strobes, arrival order and response stalls. The second test keeps requests pending while the manager applies backpressure.

[Verilog-2005 result](https://github.com/CircuitSage25/AXI4-Lite-Controller/blob/4390ce9d574c5a651b21f4dd31c03ef9d54428d2/results/verilog.txt) · `PASS sustained VALID | 64 writes and 64 reads | one response per request`

### Simulation Results (Required)

A read on the write commit edge must see the old value. A subsequent read must return the new word, `0x1234ABCD`.

![AXI4-Lite RTL simulation with full test summaries](evidence/10.png)

### Simulation Results (Observed)

**130 ns** · The second response shows `rdata=1234ABCD` while both `rvalid` and `rready` are high.

![GTKWave capture of AXI4-Lite – write and read responses](evidence/native/10.png)

[GTKWave replay instructions](https://github.com/CircuitSage25/AXI4-Lite-Controller/tree/4390ce9d574c5a651b21f4dd31c03ef9d54428d2#simulation-results-observed)

**Scope** · One outstanding transaction per direction. **Next experiment** · Prove response stability for arbitrary stalls.
