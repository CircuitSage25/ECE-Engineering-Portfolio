# Portfolio roadmap

Each phase contains five independent projects. Start a new phase only on explicit instruction.

## Day 1 · Verilog and digital electronics

1. [Verilog-Digital-Logic-Library](https://github.com/CircuitSage25/Verilog-Digital-Logic-Library) — Parameterize routing widths.
2. [Verilog-Arithmetic-Circuits](https://github.com/CircuitSage25/Verilog-Arithmetic-Circuits) — Compare mapped carry delays.
3. [Verilog-Sequential-Circuits](https://github.com/CircuitSage25/Verilog-Sequential-Circuits) — Verify more register widths.
4. [HDLBits-Verilog-Solutions](https://github.com/CircuitSage25/HDLBits-Verilog-Solutions) — Extend exercise set.
5. [FSM-Design-Collection](https://github.com/CircuitSage25/FSM-Design-Collection) — Prove liveness formally.

## Day 2 · RTL design and hardware protocols

6. [ALU32-RTL-Design](https://github.com/CircuitSage25/ALU32-RTL-Design) — Compare mapped 8-, 16- and 32-bit adders.
7. [UART-Controller-RTL](https://github.com/CircuitSage25/UART-Controller-RTL) — Sweep RX sampling phase and baud error.
8. [SPI-I2C-Protocol-Controllers](https://github.com/CircuitSage25/SPI-I2C-Protocol-Controllers) — Add multi-byte reads and bus recovery.
9. [Asynchronous-FIFO-Design](https://github.com/CircuitSage25/Asynchronous-FIFO-Design) — Prove pointer safety across arbitrary clock interleavings.
10. [AXI4-Lite-Controller](https://github.com/CircuitSage25/AXI4-Lite-Controller) — Prove response stability for arbitrary stalls.

## Day 3 · SystemVerilog

11. [SystemVerilog-Fundamentals](https://github.com/CircuitSage25/SystemVerilog-Fundamentals) — Add a ready/valid input buffer.
12. [SystemVerilog-OOP-Lab](https://github.com/CircuitSage25/SystemVerilog-OOP-Lab) — Queue multiple outstanding transactions.
13. [SystemVerilog-Assertions](https://github.com/CircuitSage25/SystemVerilog-Assertions) — Prove response stability for arbitrary stalls.
14. [Constrained-Random-Verification](https://github.com/CircuitSage25/Constrained-Random-Verification) — Measure operand bias across more seeds.
15. [Functional-Coverage-Lab](https://github.com/CircuitSage25/Functional-Coverage-Lab) — Cross resets with pointer wraparound.

## Day 4 · Design verification and CMOS

16. [Dual-Port-RAM-Verification](https://github.com/CircuitSage25/Dual-Port-RAM-Verification) — Compare collision behavior with FPGA RAM primitives.
17. [UVM-Verification-Lab](https://github.com/CircuitSage25/UVM-Verification-Lab) — Add randomized idle gaps and queued prediction.
18. [AXI4-Lite-Protocol-Verification](https://github.com/CircuitSage25/AXI4-Lite-Protocol-Verification) — Randomize independent ready patterns and response latency.
19. [CMOS-Circuit-Simulation](https://github.com/CircuitSage25/CMOS-Circuit-Simulation) — Sweep process and temperature corners with a PDK.
20. [Low-Power-RTL-Design](https://github.com/CircuitSage25/Low-Power-RTL-Design) — Measure mapped activity and power with cell data.

## Day 5 · VLSI and computer architecture

21. [RTL-Synthesis-Laboratory](https://github.com/CircuitSage25/RTL-Synthesis-Laboratory) — Measure delay at fixed load and slew.
22. [RTL-to-GDSII-OpenLane](https://github.com/CircuitSage25/RTL-to-GDSII-OpenLane) — Compare die sizes and placement utilization.
23. [Static-Timing-Analysis-Lab](https://github.com/CircuitSage25/Static-Timing-Analysis-Lab) — Repeat timing with extracted parasitics.
24. [RISC-V-Single-Cycle-Processor](https://github.com/CircuitSage25/RISC-V-Single-Cycle-Processor) — Add byte and halfword accesses.
25. [RISC-V-Pipelined-Processor](https://github.com/CircuitSage25/RISC-V-Pipelined-Processor) — Add memory backpressure during redirects.

<a name="fpga"></a>

## Day 6 · Computer architecture and FPGA

26. [Cache-Memory-Simulator](https://github.com/CircuitSage25/Cache-Memory-Simulator) — Model refill latency and stalls.
27. [Branch-Prediction-Architecture](https://github.com/CircuitSage25/Branch-Prediction-Architecture) — Separate prediction and retirement.
28. [AES128-Hardware-Accelerator](https://github.com/CircuitSage25/AES128-Hardware-Accelerator) — Add a ready/valid output wrapper.
29. [FPGA-Digital-System-Design](https://github.com/CircuitSage25/FPGA-Digital-System-Design) — Validate on a specified board.
30. [Embedded-C-Programming-Lab](https://github.com/CircuitSage25/Embedded-C-Programming-Lab) — Measure a physical switch and timer jitter.

<a name="embedded"></a>

## Day 7 · Embedded systems and microcontrollers

31. [FreeRTOS-Embedded-Projects](https://github.com/CircuitSage25/FreeRTOS-Embedded-Projects) — Time contended locks on a Cortex-M board.
32. [Arduino-Sensor-Interfacing](https://github.com/CircuitSage25/Arduino-Sensor-Interfacing) — Characterize ADC error near each threshold.
33. [IMU-Based-Posture-Monitoring](https://github.com/CircuitSage25/IMU-Based-Posture-Monitoring) — Measure drift using a rotation fixture.
34. [8085-Assembly-Programming-Lab](https://github.com/CircuitSage25/8085-Assembly-Programming-Lab) — Compare register dumps with an 8085 trainer.
35. [8051-Microcontroller-Lab](https://github.com/CircuitSage25/8051-Microcontroller-Lab) — Measure P1 and TXD jitter on hardware.

## Day 8 · Communication systems

36. [Analog-Communication-Lab](https://github.com/CircuitSage25/Analog-Communication-Lab) — Test noisy phase recovery.
37. [Digital-Modulation-Simulator](https://github.com/CircuitSage25/Digital-Modulation-Simulator) — Compare phase offset sensitivity.
38. [OFDM-Communication-System](https://github.com/CircuitSage25/OFDM-Communication-System) — Evaluate pilot-based channel estimation.
39. [Error-Correction-Coding-Lab](https://github.com/CircuitSage25/Error-Correction-Coding-Lab) — Compare soft and hard decisions.
40. [Information-Theory-Toolkit](https://github.com/CircuitSage25/Information-Theory-Toolkit) — Measure framing and codebook overhead.

## Day 9 · Digital signal processing

41. `DSP-Algorithms-Library` — Compare DFT and Goertzel to FFT.
42. `FIR-Filter-Hardware-Accelerator` — Quantify fixed-point error.
43. `Digital-Filter-Design-Lab` — Measure passband ripple.
44. `Real-Time-Audio-Spectrum-Analyzer` — Check tone amplitude and latency.
45. `Signals-and-Systems-Laboratory` — Compare transform pairs.

## Day 10 · Analog electronics, PCB and control

46. `Audio-Mixer-Amplifier-PCB` — Simulate LM358 and LM386 headroom.
47. `Analog-Circuit-Design-Lab` — Measure gain and bandwidth.
48. `Automatic-Water-Pump-Controller-PCB` — Sweep sensor hysteresis.
49. `Control-System-Analysis-Lab` — Plot Bode, Nyquist and root locus.
50. `PID-Controller-Design` — Measure settling and overshoot.
