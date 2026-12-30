# Project tracker

Local verification covers the tests in each README. Synthesis denotes generic logic unless the project identifies a target library. A dash indicates no published URL or no applicable RTL flow. Difficulty is an estimate.

| # | Phase | Repository | Domain | Level | Tools | Implementation | Verification | Synthesis | Docs | GitHub URL | Publication | Next improvement |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | Verilog-Digital-Logic-Library | Logic | Beginner | Icarus, Verilator, Yosys | IMPLEMENTED | VERIFIED | VERIFIED | IMPLEMENTED | https://github.com/CircuitSage25/Verilog-Digital-Logic-Library | PUBLISHED | Parameterize routing widths |
| 2 | 1 | Verilog-Arithmetic-Circuits | Datapaths | Intermediate | Icarus, Verilator, Yosys | IMPLEMENTED | VERIFIED | VERIFIED | IMPLEMENTED | https://github.com/CircuitSage25/Verilog-Arithmetic-Circuits | PUBLISHED | Compare mapped carry delays |
| 3 | 1 | Verilog-Sequential-Circuits | Storage | Beginner | Icarus, Verilator, Yosys | IMPLEMENTED | VERIFIED | VERIFIED | IMPLEMENTED | https://github.com/CircuitSage25/Verilog-Sequential-Circuits | PUBLISHED | Verify more register widths |
| 4 | 1 | HDLBits-Verilog-Solutions | HDL practice | Beginner | Icarus, Verilator, Yosys | IMPLEMENTED | VERIFIED | VERIFIED | IMPLEMENTED | https://github.com/CircuitSage25/HDLBits-Verilog-Solutions | PUBLISHED | Extend exercise set |
| 5 | 1 | FSM-Design-Collection | Controllers | Intermediate | Icarus, Verilator, Yosys | IMPLEMENTED | VERIFIED | VERIFIED | IMPLEMENTED | https://github.com/CircuitSage25/FSM-Design-Collection | PUBLISHED | Prove liveness formally |
| 6 | 2 | ALU32-RTL-Design | Datapaths | Intermediate | Icarus, Verilator, Yosys | IMPLEMENTED | VERIFIED | VERIFIED | IMPLEMENTED | https://github.com/CircuitSage25/ALU32-RTL-Design | PUBLISHED | Compare mapped 8-, 16- and 32-bit adders |
| 7 | 2 | UART-Controller-RTL | Serial RTL | Intermediate | Icarus, Verilator, Yosys | IMPLEMENTED | VERIFIED | VERIFIED | IMPLEMENTED | https://github.com/CircuitSage25/UART-Controller-RTL | PUBLISHED | Sweep RX sampling phase and baud error |
| 8 | 2 | SPI-I2C-Protocol-Controllers | Serial RTL | Advanced | Icarus, Verilator, Yosys | IMPLEMENTED | VERIFIED | VERIFIED | IMPLEMENTED | https://github.com/CircuitSage25/SPI-I2C-Protocol-Controllers | PUBLISHED | Add multi-byte reads and bus recovery |
| 9 | 2 | Asynchronous-FIFO-Design | CDC | Advanced | Icarus, Verilator, Yosys | IMPLEMENTED | VERIFIED | VERIFIED | IMPLEMENTED | https://github.com/CircuitSage25/Asynchronous-FIFO-Design | PUBLISHED | Prove pointer safety across arbitrary clock interleavings |
| 10 | 2 | AXI4-Lite-Controller | Bus RTL | Advanced | Icarus, Verilator, Yosys | IMPLEMENTED | VERIFIED | VERIFIED | IMPLEMENTED | https://github.com/CircuitSage25/AXI4-Lite-Controller | PUBLISHED | Prove response stability for arbitrary stalls |
| 11 | 3 | SystemVerilog-Fundamentals | SV types | Beginner | Verilator, Yosys, sv2v, Icarus | IMPLEMENTED | VERIFIED | VERIFIED | IMPLEMENTED | https://github.com/CircuitSage25/SystemVerilog-Fundamentals | PUBLISHED | Add a ready/valid input buffer |
| 12 | 3 | SystemVerilog-OOP-Lab | Verification | Intermediate | Verilator, Yosys | IMPLEMENTED | VERIFIED | VERIFIED | IMPLEMENTED | https://github.com/CircuitSage25/SystemVerilog-OOP-Lab | PUBLISHED | Queue multiple outstanding transactions |
| 13 | 3 | SystemVerilog-Assertions | Verification | Intermediate | Verilator, Yosys | IMPLEMENTED | VERIFIED | VERIFIED | IMPLEMENTED | https://github.com/CircuitSage25/SystemVerilog-Assertions | PUBLISHED | Prove response stability for arbitrary stalls |
| 14 | 3 | Constrained-Random-Verification | Verification | Intermediate | Verilator, Yosys, Z3 | IMPLEMENTED | VERIFIED | VERIFIED | IMPLEMENTED | https://github.com/CircuitSage25/Constrained-Random-Verification | PUBLISHED | Measure operand bias across more seeds |
| 15 | 3 | Functional-Coverage-Lab | Verification | Intermediate | Verilator, Yosys | IMPLEMENTED | VERIFIED | VERIFIED | IMPLEMENTED | https://github.com/CircuitSage25/Functional-Coverage-Lab | PUBLISHED | Cross resets with pointer wraparound |
| 16 | 4 | Dual-Port-RAM-Verification | Memory | Intermediate | Icarus, Verilator, Yosys | IMPLEMENTED | VERIFIED | VERIFIED | IMPLEMENTED | https://github.com/CircuitSage25/Dual-Port-RAM-Verification | PUBLISHED | Compare collision behavior with FPGA RAM primitives |
| 17 | 4 | UVM-Verification-Lab | UVM | Advanced | UVM 2020.3.1, Verilator, Icarus, Yosys | IMPLEMENTED | VERIFIED | VERIFIED | IMPLEMENTED | https://github.com/CircuitSage25/UVM-Verification-Lab | PUBLISHED | Add randomized idle gaps and queued prediction |
| 18 | 4 | AXI4-Lite-Protocol-Verification | AXI | Advanced | Verilator, Yosys | IMPLEMENTED | VERIFIED | VERIFIED | IMPLEMENTED | https://github.com/CircuitSage25/AXI4-Lite-Protocol-Verification | PUBLISHED | Randomize independent ready patterns and response latency |
| 19 | 4 | CMOS-Circuit-Simulation | CMOS | Intermediate | ngspice 44.2 | IMPLEMENTED | VERIFIED | — | IMPLEMENTED | https://github.com/CircuitSage25/CMOS-Circuit-Simulation | PUBLISHED | Sweep process and temperature corners with a PDK |
| 20 | 4 | Low-Power-RTL-Design | Low power | Advanced | Icarus, Verilator, Yosys | IMPLEMENTED | VERIFIED | VERIFIED | IMPLEMENTED | https://github.com/CircuitSage25/Low-Power-RTL-Design | PUBLISHED | Measure mapped activity and power with cell data |
| 21 | 5 | RTL-Synthesis-Laboratory | Synthesis | Intermediate | Icarus, Yosys, Nangate45 | IMPLEMENTED | VERIFIED | VERIFIED | IMPLEMENTED | https://github.com/CircuitSage25/RTL-Synthesis-Laboratory | PUBLISHED | Measure delay at fixed load and slew |
| 22 | 5 | RTL-to-GDSII-OpenLane | Physical design | Advanced | OpenLane, OpenROAD, SKY130 | IMPLEMENTED | VERIFIED | VERIFIED | IMPLEMENTED | https://github.com/CircuitSage25/RTL-to-GDSII-OpenLane | PUBLISHED | Compare die sizes and placement utilization |
| 23 | 5 | Static-Timing-Analysis-Lab | Timing | Advanced | Yosys, OpenSTA, Liberty | IMPLEMENTED | VERIFIED | VERIFIED | IMPLEMENTED | https://github.com/CircuitSage25/Static-Timing-Analysis-Lab | PUBLISHED | Repeat timing with extracted parasitics |
| 24 | 5 | RISC-V-Single-Cycle-Processor | RV32I | Advanced | Icarus, Verilator, Yosys | IMPLEMENTED | VERIFIED | VERIFIED | IMPLEMENTED | https://github.com/CircuitSage25/RISC-V-Single-Cycle-Processor | PUBLISHED | Add byte and halfword accesses |
| 25 | 5 | RISC-V-Pipelined-Processor | Pipeline | Advanced | Icarus, Verilator, Yosys | IMPLEMENTED | VERIFIED | VERIFIED | IMPLEMENTED | https://github.com/CircuitSage25/RISC-V-Pipelined-Processor | PUBLISHED | Add memory backpressure during redirects |
| 26 | 6 | Cache-Memory-Simulator | Architecture | Intermediate | Python, NumPy | PLANNED | PLANNED | — | PLANNED | — | PLANNED | Compare LRU and FIFO |
| 27 | 6 | Branch-Prediction-Architecture | Architecture | Intermediate | Python, NumPy | PLANNED | PLANNED | — | PLANNED | — | PLANNED | Measure predictor accuracy |
| 28 | 6 | AES128-Hardware-Accelerator | Crypto RTL | Advanced | Icarus, Verilator, Yosys | PLANNED | PLANNED | PLANNED | PLANNED | — | PLANNED | Check standard AES known answers |
| 29 | 6 | FPGA-Digital-System-Design | FPGA | Intermediate | FPGA toolchain, Icarus | PLANNED | PLANNED | PLANNED | PLANNED | — | PLANNED | Distinguish simulation and board tests |
| 30 | 6 | Embedded-C-Programming-Lab | Firmware | Beginner | GCC, MCU emulator | PLANNED | PLANNED | — | PLANNED | — | PLANNED | Check timer and GPIO interrupts |
| 31 | 7 | FreeRTOS-Embedded-Projects | RTOS | Intermediate | FreeRTOS, GCC | PLANNED | PLANNED | — | PLANNED | — | PLANNED | Measure priority inversion |
| 32 | 7 | Arduino-Sensor-Interfacing | Sensors | Beginner | Arduino CLI, simulator | PLANNED | PLANNED | — | PLANNED | — | PLANNED | Inject out-of-range data |
| 33 | 7 | IMU-Based-Posture-Monitoring | IMU | Intermediate | Arduino CLI, simulator | PLANNED | PLANNED | — | PLANNED | — | PLANNED | Calibrate MPU6050 offsets |
| 34 | 7 | 8085-Assembly-Programming-Lab | Assembly | Beginner | 8085 simulator | PLANNED | PLANNED | — | PLANNED | — | PLANNED | Trace flags and registers |
| 35 | 7 | 8051-Microcontroller-Lab | MCU | Intermediate | SDCC, uCsim | PLANNED | PLANNED | — | PLANNED | — | PLANNED | Verify UART timer reload |
| 36 | 8 | Analog-Communication-Lab | Analog comms | Intermediate | Python, SciPy, Matplotlib | PLANNED | PLANNED | — | PLANNED | — | PLANNED | Compare AM, FM and PM spectra |
| 37 | 8 | Digital-Modulation-Simulator | Digital comms | Intermediate | Python, SciPy, Matplotlib | PLANNED | PLANNED | — | PLANNED | — | PLANNED | Compare BER against theory |
| 38 | 8 | OFDM-Communication-System | Multicarrier | Advanced | Python, SciPy, Matplotlib | PLANNED | PLANNED | — | PLANNED | — | PLANNED | Sweep cyclic prefix and SNR |
| 39 | 8 | Error-Correction-Coding-Lab | Coding | Intermediate | Python, SciPy, Matplotlib | PLANNED | PLANNED | — | PLANNED | — | PLANNED | Inject correctable errors |
| 40 | 8 | Information-Theory-Toolkit | Information | Intermediate | Python, SciPy, Matplotlib | PLANNED | PLANNED | — | PLANNED | — | PLANNED | Check entropy and coding bounds |
| 41 | 9 | DSP-Algorithms-Library | DSP | Intermediate | Python, SciPy, Matplotlib | PLANNED | PLANNED | — | PLANNED | — | PLANNED | Compare DFT and Goertzel to FFT |
| 42 | 9 | FIR-Filter-Hardware-Accelerator | DSP RTL | Advanced | Icarus, Verilator, Yosys | PLANNED | PLANNED | PLANNED | PLANNED | — | PLANNED | Quantify fixed-point error |
| 43 | 9 | Digital-Filter-Design-Lab | Filters | Intermediate | Python, SciPy, Matplotlib | PLANNED | PLANNED | — | PLANNED | — | PLANNED | Measure passband ripple |
| 44 | 9 | Real-Time-Audio-Spectrum-Analyzer | Spectrum | Intermediate | Python, SciPy, Matplotlib | PLANNED | PLANNED | — | PLANNED | — | PLANNED | Check tone amplitude and latency |
| 45 | 9 | Signals-and-Systems-Laboratory | Signals | Intermediate | Python, SciPy, Matplotlib | PLANNED | PLANNED | — | PLANNED | — | PLANNED | Compare transform pairs |
| 46 | 10 | Audio-Mixer-Amplifier-PCB | Audio PCB | Advanced | KiCad, ngspice | PLANNED | PLANNED | — | PLANNED | — | PLANNED | Simulate LM358 and LM386 headroom |
| 47 | 10 | Analog-Circuit-Design-Lab | Analog | Intermediate | ngspice | PLANNED | PLANNED | — | PLANNED | — | PLANNED | Measure gain and bandwidth |
| 48 | 10 | Automatic-Water-Pump-Controller-PCB | Control PCB | Intermediate | KiCad, ngspice | PLANNED | PLANNED | — | PLANNED | — | PLANNED | Sweep sensor hysteresis |
| 49 | 10 | Control-System-Analysis-Lab | Control | Intermediate | Python, SciPy, Matplotlib | PLANNED | PLANNED | — | PLANNED | — | PLANNED | Plot Bode, Nyquist and root locus |
| 50 | 10 | PID-Controller-Design | Feedback | Intermediate | Python, SciPy, Matplotlib | PLANNED | PLANNED | — | PLANNED | — | PLANNED | Measure settling and overshoot |
