# RTL design and hardware protocols

[Portfolio](README.md) · [Project tracker](PROJECT_TRACKER.md) · [Digital logic results](DIGITAL_LOGIC_RESULTS.md) · [Tested revisions](evidence/rtl_revisions.json)

**5 projects · 25 passing simulations · 15 injected faults detected**

Each project has two self-checking benches. The standalone Verilog-2005 bench runs in Icarus on both RTL and the synthesized netlist. The SystemVerilog bench runs on RTL in Icarus and Verilator and on the netlist in Icarus. The counts below describe one execution of each bench.

| Project | SystemVerilog bench | Verilog-2005 bench | GitHub Actions |
|---|---|---|---|
| [32-bit ALU](https://github.com/CircuitSage25/ALU32-RTL-Design) | 66,560 vectors at W=32 | All 4,096 cases at W=4 | [Passed · `d8c34bc`](https://github.com/CircuitSage25/ALU32-RTL-Design/actions/runs/52228530737) |
| [UART](https://github.com/CircuitSage25/UART-Controller-RTL) | 258 TX and 259 RX frames | 256 gapless RX bytes and mid-TX reset | [Passed · `7bddb97`](https://github.com/CircuitSage25/UART-Controller-RTL/actions/runs/52228283444) |
| [SPI and I²C](https://github.com/CircuitSage25/SPI-I2C-Protocol-Controllers) | 256 SPI exchanges, 48 raw I²C attempts, 256 register writes and 256 reads | Concurrent traffic and a stretched STOP | [Passed · `dabaa8a`](https://github.com/CircuitSage25/SPI-I2C-Protocol-Controllers/actions/runs/52228468693) |
| [Asynchronous FIFO](https://github.com/CircuitSage25/Asynchronous-FIFO-Design) | 745 ordered reads with three clock pairs | Reset at full and 128 ordered bytes on coincident edges | [Passed · `c64483d`](https://github.com/CircuitSage25/Asynchronous-FIFO-Design/actions/runs/52228555731) |
| [AXI4-Lite](https://github.com/CircuitSage25/AXI4-Lite-Controller) | 288 writes and 576 reads with independent stalls | 64 writes and 64 reads under sustained VALID | [Passed · `e82c86f`](https://github.com/CircuitSage25/AXI4-Lite-Controller/actions/runs/52228492354) |

## Reproduce the checks

Run `python3 scripts/verify_rtl.py` from this portfolio with Git, Python 3 and Icarus Verilog installed. The [runner](scripts/verify_rtl.py) fetches the five exact revisions into temporary directories, runs each standalone Verilog test and compares all seven screenshots with the source repositories. It requires network access.

For a full regression, follow the [tool setup](TOOLS_AND_SETUP.md) and run `make verify` in a design repository. Inspect `build/trace.vcd` and `build/netlist.vcd` with GTKWave. Each screenshot shows an interval of the RTL simulation with the console summaries below it.

## Waveform comparison

[Compare the VCD files](scripts/compare_traces.py) with `python3 scripts/compare_traces.py ../` after running `make verify` in the five sibling directories. You can also pass the extracted `Waveforms` directory as the argument.

All 39 monitored output signals matched between RTL and netlist at every recorded timestamp after settling. The comparison begins at time zero for the ALU and at the first reset edge for the clocked designs. AXI response bits can differ before reset because synthesis ties constant bits low. The traces cover the SystemVerilog regression and contain no physical delay model.

Local tools were Icarus Verilog 12.0, Verilator 5.032 and Yosys 0.52. This evidence covers functional simulation and generic synthesis. Physical timing, CDC signoff, electrical compliance and board testing remain separate tasks.

<a name="project-6"></a>

## 06 · 32-bit ALU

[RTL](https://github.com/CircuitSage25/ALU32-RTL-Design/blob/d8c34bcc5eb116535043e635b4bc0e52b0e9743d/rtl/design.v) · [Verilog test](https://github.com/CircuitSage25/ALU32-RTL-Design/blob/d8c34bcc5eb116535043e635b4bc0e52b0e9743d/tb/check_v.v) · [SystemVerilog bench](https://github.com/CircuitSage25/ALU32-RTL-Design/blob/d8c34bcc5eb116535043e635b4bc0e52b0e9743d/tb/bench.sv) · [Coverage](https://github.com/CircuitSage25/ALU32-RTL-Design/blob/d8c34bcc5eb116535043e635b4bc0e52b0e9743d/results/coverage.txt) · [Synthesis](https://github.com/CircuitSage25/ALU32-RTL-Design/blob/d8c34bcc5eb116535043e635b4bc0e52b0e9743d/results/synthesis.txt) · [Fault log](https://github.com/CircuitSage25/ALU32-RTL-Design/blob/d8c34bcc5eb116535043e635b4bc0e52b0e9743d/results/faults.txt)

At 16 ns, adding one to `0x7FFFFFFF` sets signed overflow without unsigned carry. The smaller four-bit build also checks every operand and opcode combination, including the four reserved opcodes.

[Verilog-2005 result](https://github.com/CircuitSage25/ALU32-RTL-Design/blob/d8c34bcc5eb116535043e635b4bc0e52b0e9743d/results/verilog.txt) · `PASS W=4 | 4096 exhaustive operand and opcode combinations | all five flags`

![32-bit ALU RTL simulation with full test summaries](evidence/06.png)

**Scope** · Exhaustive only at four bits. **Next experiment** · Compare mapped 8-, 16- and 32-bit adders.

<a name="project-7"></a>

## 07 · UART

[RTL](https://github.com/CircuitSage25/UART-Controller-RTL/blob/7bddb97bee73a6e8b876bd3bf4027a757b858a2a/rtl/design.v) · [Verilog test](https://github.com/CircuitSage25/UART-Controller-RTL/blob/7bddb97bee73a6e8b876bd3bf4027a757b858a2a/tb/check_v.v) · [SystemVerilog bench](https://github.com/CircuitSage25/UART-Controller-RTL/blob/7bddb97bee73a6e8b876bd3bf4027a757b858a2a/tb/bench.sv) · [Coverage](https://github.com/CircuitSage25/UART-Controller-RTL/blob/7bddb97bee73a6e8b876bd3bf4027a757b858a2a/results/coverage.txt) · [Synthesis](https://github.com/CircuitSage25/UART-Controller-RTL/blob/7bddb97bee73a6e8b876bd3bf4027a757b858a2a/results/synthesis.txt) · [Fault log](https://github.com/CircuitSage25/UART-Controller-RTL/blob/7bddb97bee73a6e8b876bd3bf4027a757b858a2a/results/faults.txt)

The divider changes at 110 ns while TX sends `A5` and RX receives `FF`. Both frames keep eight clocks per bit. The second bench drives all 256 bytes without additional idle clocks and resets the transmitter in the middle of a byte.

[Verilog-2005 result](https://github.com/CircuitSage25/UART-Controller-RTL/blob/7bddb97bee73a6e8b876bd3bf4027a757b858a2a/results/verilog.txt) · `PASS 256 gapless RX bytes | divisors 0 through 7 clamped | mid-TX reset and restart`

![UART RTL simulation with full test summaries](evidence/07.png)

**Scope** · 8N1 with single-point sampling. **Next experiment** · Sweep RX sampling phase and baud error.

<a name="project-8"></a>

## 08 · SPI and I²C

[RTL](https://github.com/CircuitSage25/SPI-I2C-Protocol-Controllers/blob/dabaa8aa7a7e41bae1ec0e591949d32cae6c37c3/rtl/design.v) · [Verilog test](https://github.com/CircuitSage25/SPI-I2C-Protocol-Controllers/blob/dabaa8aa7a7e41bae1ec0e591949d32cae6c37c3/tb/check_v.v) · [SystemVerilog bench](https://github.com/CircuitSage25/SPI-I2C-Protocol-Controllers/blob/dabaa8aa7a7e41bae1ec0e591949d32cae6c37c3/tb/bench.sv) · [Coverage](https://github.com/CircuitSage25/SPI-I2C-Protocol-Controllers/blob/dabaa8aa7a7e41bae1ec0e591949d32cae6c37c3/results/coverage.txt) · [Synthesis](https://github.com/CircuitSage25/SPI-I2C-Protocol-Controllers/blob/dabaa8aa7a7e41bae1ec0e591949d32cae6c37c3/results/synthesis.txt) · [Fault log](https://github.com/CircuitSage25/SPI-I2C-Protocol-Controllers/blob/dabaa8aa7a7e41bae1ec0e591949d32cae6c37c3/results/faults.txt)

The two SPI endpoints exchange `A5` and `C3`. A pin-level target also stores 256 I²C register writes. The controller reads the registers in reverse order using repeated START. Separate trials check NACK, a stuck SCL timeout and a subsequent transaction without system reset.

[Verilog-2005 result](https://github.com/CircuitSage25/SPI-I2C-Protocol-Controllers/blob/dabaa8aa7a7e41bae1ec0e591949d32cae6c37c3/results/verilog.txt) · `PASS concurrent SPI and I2C | 12 samples with SCL held low before STOP`

![SPI and I²C RTL simulation with full test summaries](evidence/08.png)

The controller releases SCL at 169155 ns. The target keeps SCL low until 169189 ns and acknowledges the address on clock nine.

![I²C target stretching SCL and acknowledging the address](evidence/08-i2c.png)

The repeated START occurs at 500095 ns. Register `FF` returns `A5`.

![I²C register read](evidence/08-read.png)

**Scope** · Mode 0 SPI and single-controller I²C with byte payloads. **Next experiment** · Add multi-byte reads and bus recovery.

<a name="project-9"></a>

## 09 · Asynchronous FIFO

[RTL](https://github.com/CircuitSage25/Asynchronous-FIFO-Design/blob/c64483d57e6c54e6098924e0667f81c4ef2da09f/rtl/design.v) · [Verilog test](https://github.com/CircuitSage25/Asynchronous-FIFO-Design/blob/c64483d57e6c54e6098924e0667f81c4ef2da09f/tb/check_v.v) · [SystemVerilog bench](https://github.com/CircuitSage25/Asynchronous-FIFO-Design/blob/c64483d57e6c54e6098924e0667f81c4ef2da09f/tb/bench.sv) · [Coverage](https://github.com/CircuitSage25/Asynchronous-FIFO-Design/blob/c64483d57e6c54e6098924e0667f81c4ef2da09f/results/coverage.txt) · [Synthesis](https://github.com/CircuitSage25/Asynchronous-FIFO-Design/blob/c64483d57e6c54e6098924e0667f81c4ef2da09f/results/synthesis.txt) · [Fault log](https://github.com/CircuitSage25/Asynchronous-FIFO-Design/blob/c64483d57e6c54e6098924e0667f81c4ef2da09f/results/faults.txt)

The first pop returns `A9`. The write side sees the freed space only after the read pointer crosses domains. Reset asserts asynchronously and releases separately on each clock. A second test flushes a full queue, stops the read clock during release and then transfers 128 fresh bytes, including 124 simultaneous push/pop pairs.

[Verilog-2005 result](https://github.com/CircuitSage25/Asynchronous-FIFO-Design/blob/c64483d57e6c54e6098924e0667f81c4ef2da09f/results/verilog.txt) · `PASS reset at full | stopped read clock | 128 ordered bytes | 124 simultaneous transfers`

![Asynchronous FIFO RTL simulation with full test summaries](evidence/09.png)

**Scope** · Digital simulation without analog metastability. **Next experiment** · Prove pointer safety across arbitrary clock interleavings.

<a name="project-10"></a>

## 10 · AXI4-Lite

[RTL](https://github.com/CircuitSage25/AXI4-Lite-Controller/blob/e82c86f9a48a26b646fffa0bc2564f0d72a1262e/rtl/design.v) · [Verilog test](https://github.com/CircuitSage25/AXI4-Lite-Controller/blob/e82c86f9a48a26b646fffa0bc2564f0d72a1262e/tb/check_v.v) · [SystemVerilog bench](https://github.com/CircuitSage25/AXI4-Lite-Controller/blob/e82c86f9a48a26b646fffa0bc2564f0d72a1262e/tb/bench.sv) · [Coverage](https://github.com/CircuitSage25/AXI4-Lite-Controller/blob/e82c86f9a48a26b646fffa0bc2564f0d72a1262e/results/coverage.txt) · [Synthesis](https://github.com/CircuitSage25/AXI4-Lite-Controller/blob/e82c86f9a48a26b646fffa0bc2564f0d72a1262e/results/synthesis.txt) · [Fault log](https://github.com/CircuitSage25/AXI4-Lite-Controller/blob/e82c86f9a48a26b646fffa0bc2564f0d72a1262e/results/faults.txt)

A read accepted on the write commit edge returns the previous word. A later read returns `1234ABCD`. The main test varies byte strobes, arrival order and response stalls. The second test keeps requests pending while the manager applies backpressure.

[Verilog-2005 result](https://github.com/CircuitSage25/AXI4-Lite-Controller/blob/e82c86f9a48a26b646fffa0bc2564f0d72a1262e/results/verilog.txt) · `PASS sustained VALID | 64 writes and 64 reads | one response per request`

![AXI4-Lite RTL simulation with full test summaries](evidence/10.png)

**Scope** · One outstanding transaction per direction. **Next experiment** · Prove response stability for arbitrary stalls.
