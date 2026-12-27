# Day 2 · RTL design and hardware protocols

[Portfolio](README.md) · [Project tracker](PROJECT_TRACKER.md) · [Day 1 results](DAY_1_RESULTS.md)

All five designs passed their self-checking benches on Icarus Verilog 12.0 and Verilator 5.032. Yosys 0.52 synthesized each top, then Icarus replayed the bench on the generic netlist. All 15 baseline simulations passed and the benches rejected 15 deliberately faulty variants. Counts below are per run.

| Project | Implementation | Verification | Test result | Scope | Next experiment |
|---|---|---|---|---|---|
| [ALU32-RTL-Design](https://github.com/CircuitSage25/ALU32-RTL-Design) | Implemented | [Passed](https://github.com/CircuitSage25/ALU32-RTL-Design/actions/runs/52076743775) | 66,560 vectors across 12 operations and four reserved opcodes | 32-bit regression | Exhaustively test W=4 |
| [UART-Controller-RTL](https://github.com/CircuitSage25/UART-Controller-RTL) | Implemented | [Passed](https://github.com/CircuitSage25/UART-Controller-RTL/actions/runs/52076743606) | 258 TX and 259 RX frames, including recovery after a framing error | 8N1 with single-point sampling | Sweep sampling phase and baud error |
| [SPI-I2C-Protocol-Controllers](https://github.com/CircuitSage25/SPI-I2C-Protocol-Controllers) | Implemented | [Passed](https://github.com/CircuitSage25/SPI-I2C-Protocol-Controllers/actions/runs/52076956039) | 256 SPI exchanges and 48 I²C write attempts, including 24 stretched clocks | SPI mode 0 and single-controller I²C writes | Add repeated-START reads |
| [Asynchronous-FIFO-Design](https://github.com/CircuitSage25/Asynchronous-FIFO-Design) | Implemented | [Passed](https://github.com/CircuitSage25/Asynchronous-FIFO-Design/actions/runs/52077046892) | 745 ordered reads across three clock pairs and all 17 occupancy levels | Digital simulation with offset clock edges | Prove pointer safety for arbitrary clock order |
| [AXI4-Lite-Controller](https://github.com/CircuitSage25/AXI4-Lite-Controller) | Implemented | [Passed](https://github.com/CircuitSage25/AXI4-Lite-Controller/actions/runs/52076871602) | 288 writes and 576 reads with independent response stalls | One outstanding access per direction | Check sustained back-to-back requests |

## Reading the evidence

The six screenshots show measured intervals of simulated RTL signals. Each console excerpt covers the entire test. The source and log links target the tested commits. Use `make verify` in a project to rebuild both GTKWave traces, `build/trace.vcd` and `build/netlist.vcd`. See [tool setup](TOOLS_AND_SETUP.md).

The comparisons check the defined cases and protocol subsets. Generic synthesis and digital simulation cannot establish physical timing, metastability tolerance, compliance certification or board operation.

<a name="project-6"></a>

## 06 · 32-bit ALU

[RTL](https://github.com/CircuitSage25/ALU32-RTL-Design/blob/5dd27cb647ce90ba207b63660e86b1448e66293b/rtl/design.v) · [Bench](https://github.com/CircuitSage25/ALU32-RTL-Design/blob/5dd27cb647ce90ba207b63660e86b1448e66293b/tb/bench.sv) · [Coverage](https://github.com/CircuitSage25/ALU32-RTL-Design/blob/5dd27cb647ce90ba207b63660e86b1448e66293b/results/coverage.txt) · [Synthesis](https://github.com/CircuitSage25/ALU32-RTL-Design/blob/5dd27cb647ce90ba207b63660e86b1448e66293b/results/synthesis.txt) · [Faults](https://github.com/CircuitSage25/ALU32-RTL-Design/blob/5dd27cb647ce90ba207b63660e86b1448e66293b/results/faults.txt) · [CI for `5dd27cb`](https://github.com/CircuitSage25/ALU32-RTL-Design/actions/runs/52076743775)

At 16 ns, adding one to `0x7FFFFFFF` changes the sign without generating an unsigned carry. The next operation subtracts one and sets the no-borrow flag.

![32-bit ALU simulation](evidence/06.png)

<a name="project-7"></a>

## 07 · UART

[RTL](https://github.com/CircuitSage25/UART-Controller-RTL/blob/8e00227025c1a4ca86c32db1bc4c684e2f87fef1/rtl/design.v) · [Bench](https://github.com/CircuitSage25/UART-Controller-RTL/blob/8e00227025c1a4ca86c32db1bc4c684e2f87fef1/tb/bench.sv) · [Coverage](https://github.com/CircuitSage25/UART-Controller-RTL/blob/8e00227025c1a4ca86c32db1bc4c684e2f87fef1/results/coverage.txt) · [Synthesis](https://github.com/CircuitSage25/UART-Controller-RTL/blob/8e00227025c1a4ca86c32db1bc4c684e2f87fef1/results/synthesis.txt) · [Faults](https://github.com/CircuitSage25/UART-Controller-RTL/blob/8e00227025c1a4ca86c32db1bc4c684e2f87fef1/results/faults.txt) · [CI for `8e00227`](https://github.com/CircuitSage25/UART-Controller-RTL/actions/runs/52076743606)

TX sends `A5` while RX receives `FF`. Both keep eight clocks per bit after the programmed divisor changes at 110 ns. Two additional trials use peer bit periods of 31 and 33 clocks against a local 32.

![UART simulation](evidence/07.png)

<a name="project-8"></a>

## 08 · SPI and I²C

[RTL](https://github.com/CircuitSage25/SPI-I2C-Protocol-Controllers/blob/d19afaabb668f0cfc52a2b75f1ba6eed29460866/rtl/design.v) · [Bench](https://github.com/CircuitSage25/SPI-I2C-Protocol-Controllers/blob/d19afaabb668f0cfc52a2b75f1ba6eed29460866/tb/bench.sv) · [Coverage](https://github.com/CircuitSage25/SPI-I2C-Protocol-Controllers/blob/d19afaabb668f0cfc52a2b75f1ba6eed29460866/results/coverage.txt) · [Synthesis](https://github.com/CircuitSage25/SPI-I2C-Protocol-Controllers/blob/d19afaabb668f0cfc52a2b75f1ba6eed29460866/results/synthesis.txt) · [Faults](https://github.com/CircuitSage25/SPI-I2C-Protocol-Controllers/blob/d19afaabb668f0cfc52a2b75f1ba6eed29460866/results/faults.txt) · [CI for `d19afaa`](https://github.com/CircuitSage25/SPI-I2C-Protocol-Controllers/actions/runs/52076956039)

The SPI monitor checks both pins at each rising edge. The I²C target acknowledges 16 transfers, rejects 16 addresses and rejects 16 payloads. The writer generates STOP in all three cases.

![SPI and I²C simulation](evidence/08.png)

The writer releases SCL at 169155 ns. The target stretches the low interval until 169189 ns and then acknowledges the address on the ninth clock.

![I²C target stretching the clock](evidence/08-i2c.png)

<a name="project-9"></a>

## 09 · Asynchronous FIFO

[RTL](https://github.com/CircuitSage25/Asynchronous-FIFO-Design/blob/35b7872e1e97f90e0bd724068647173073db06ca/rtl/design.v) · [Bench](https://github.com/CircuitSage25/Asynchronous-FIFO-Design/blob/35b7872e1e97f90e0bd724068647173073db06ca/tb/bench.sv) · [Coverage](https://github.com/CircuitSage25/Asynchronous-FIFO-Design/blob/35b7872e1e97f90e0bd724068647173073db06ca/results/coverage.txt) · [Synthesis](https://github.com/CircuitSage25/Asynchronous-FIFO-Design/blob/35b7872e1e97f90e0bd724068647173073db06ca/results/synthesis.txt) · [Faults](https://github.com/CircuitSage25/Asynchronous-FIFO-Design/blob/35b7872e1e97f90e0bd724068647173073db06ca/results/faults.txt) · [CI for `35b7872`](https://github.com/CircuitSage25/Asynchronous-FIFO-Design/actions/runs/52077046892)

The first pop returns `A9`. Write readiness returns later because the read pointer passes through two synchronizer stages. The independent queue model checked every accepted transfer, including repeated pointer wraps.

![Asynchronous FIFO simulation](evidence/09.png)

<a name="project-10"></a>

## 10 · AXI4-Lite

[RTL](https://github.com/CircuitSage25/AXI4-Lite-Controller/blob/7aa0225bb1b8a4ab34894cd873235d9c763d6ad2/rtl/design.v) · [Bench](https://github.com/CircuitSage25/AXI4-Lite-Controller/blob/7aa0225bb1b8a4ab34894cd873235d9c763d6ad2/tb/bench.sv) · [Coverage](https://github.com/CircuitSage25/AXI4-Lite-Controller/blob/7aa0225bb1b8a4ab34894cd873235d9c763d6ad2/results/coverage.txt) · [Synthesis](https://github.com/CircuitSage25/AXI4-Lite-Controller/blob/7aa0225bb1b8a4ab34894cd873235d9c763d6ad2/results/synthesis.txt) · [Faults](https://github.com/CircuitSage25/AXI4-Lite-Controller/blob/7aa0225bb1b8a4ab34894cd873235d9c763d6ad2/results/faults.txt) · [CI for `7aa0225`](https://github.com/CircuitSage25/AXI4-Lite-Controller/actions/runs/52076871602)

When the read address handshakes on the write commit edge, the response contains the old value. A second read returns `1234ABCD`. The regression also tests an interrupted write, all byte strobes and misaligned addresses.

![AXI4-Lite simulation](evidence/10.png)
