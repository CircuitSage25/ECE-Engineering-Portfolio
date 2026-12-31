# Computer architecture, FPGA and embedded C

[Portfolio](README.md) · [Tested revisions](VERIFICATION.md) · [Build tools](TOOLS_AND_SETUP.md)

The expanded tests replay trace paths containing spaces and high-address conflicts, keep AES start asserted through two encryptions, scan every 16-bit counter value and test AVR input bounce between timer ticks.

The required plots show expected transitions from the reference models. The observed images are native GTKWave captures of Icarus or simavr traces. The FPGA measurements come from place and route. Both hardware targets were evaluated in software.

<a name="project-26"></a>

## 26 · Cache replacement at equal capacity

[Tested revision](https://github.com/CircuitSage25/Cache-Memory-Simulator/tree/7631cc713bfba97a95a3fd02882a5404e42d1e37) · [CI](https://github.com/CircuitSage25/Cache-Memory-Simulator/actions/runs/52911617033) · [Simulation](https://github.com/CircuitSage25/Cache-Memory-Simulator/blob/7631cc713bfba97a95a3fd02882a5404e42d1e37/results/summary.txt) · [Synthesis](https://github.com/CircuitSage25/Cache-Memory-Simulator/blob/7631cc713bfba97a95a3fd02882a5404e42d1e37/results/synthesis.txt)

Three 128-byte tag stores process the same 32-bit address stream. The experiment isolates how mapping and replacement change the number of hits.

```text
policy     references=   8  direct/LRU/FIFO hits 0 3 2
boundary   references=   8  direct/LRU/FIFO hits 4 4 4
stream     references=4096  direct/LRU/FIFO hits 3840 3840 3840
hot-loop   references= 512  direct/LRU/FIFO hits 504 504 504
mixed      references=4096  direct/LRU/FIFO hits 654 645 630
PASS 9239 cycles, 8 output bits checked on every edge
PASS Icarus RTL, Verilator and synthesized netlist agree
```

### Simulation Results (Required)

Access blocks at `0x00` and `0x80`, revisit the first via byte `0x0F`, then insert `0x100`. LRU should keep block zero while FIFO removes it. The next access to zero should be an LRU hit.

![Reference · Cache replacement](evidence/26.png)

### Simulation Results (Observed)

At the 58 ns cursor, `lru_hit=1`, `fifo_hit=0` and `fifo_evict=1`. The disabled request at 70 ns leaves the tags intact.

![GTKWave · Cache replacement](evidence/native/26.png)

This is a trace-driven tag model with immediate allocation. It omits data, writes, coherence and miss latency. A useful extension would add a refill handshake and measure stall cycles.

<a name="project-27"></a>

## 27 · Branch prediction with local and global history

[Tested revision](https://github.com/CircuitSage25/Branch-Prediction-Architecture/tree/c5ba5076195649517c2746e1cb07efecfc9eecde) · [CI](https://github.com/CircuitSage25/Branch-Prediction-Architecture/actions/runs/52911612839) · [Simulation](https://github.com/CircuitSage25/Branch-Prediction-Architecture/blob/c5ba5076195649517c2746e1cb07efecfc9eecde/results/summary.txt) · [Synthesis](https://github.com/CircuitSage25/Branch-Prediction-Architecture/blob/c5ba5076195649517c2746e1cb07efecfc9eecde/results/synthesis.txt)

Four direction predictors replay the same sequence of resolved branches. A loop and an aliasing trace show when a global history register helps and when a small local counter is enough.

```text
limits      n=  12  static=5/12 (41.67%)  last=7/12 (58.33%)  bimodal=6/12 (50.00%)  gshare=5/12 (41.67%)
loop        n=1024  static=128/1024 (12.50%)  last=768/1024 (75.00%)  bimodal=895/1024 (87.40%)  gshare=888/1024 (86.72%)
alternating n=1024  static=512/1024 (50.00%)  last=1/1024 (0.10%)  bimodal=512/1024 (50.00%)  gshare=1021/1024 (99.71%)
alias       n=1024  static=512/1024 (50.00%)  last=0/1024 (0.00%)  bimodal=0/1024 (0.00%)  gshare=1021/1024 (99.71%)
mixed       n=4096  static=2000/4096 (48.83%)  last=2093/4096 (51.10%)  bimodal=2076/4096 (50.68%)  gshare=2066/4096 (50.44%)
PASS 7738 cycles, 16 output bits checked on every edge
PASS Icarus RTL, Verilator and synthesized netlist agree
```

### Simulation Results (Required)

Repeated taken outcomes should saturate the bimodal counter at three. Two reversals are needed to cross the prediction threshold from that state. An idle cycle must not train the tables.

![Reference · Branch prediction](evidence/27.png)

### Simulation Results (Observed)

At 78 ns the registered bimodal state is 2 and predicts taken. Gshare reads index E, state 1, and predicts fall-through. The actual outcome is zero.

![GTKWave · Branch prediction](evidence/native/27.png)

One branch resolves per enabled cycle. There is no speculation, target buffer or recovery path. The next experiment would split prediction and resolution and measure wrong-path recovery cost.

<a name="project-28"></a>

## 28 · AES-128 iterative encryption core

[Tested revision](https://github.com/CircuitSage25/AES128-Hardware-Accelerator/tree/a523bc500afe6812d50afb3c7693d85169b10b5f) · [CI](https://github.com/CircuitSage25/AES128-Hardware-Accelerator/actions/runs/52911867674) · [Simulation](https://github.com/CircuitSage25/AES128-Hardware-Accelerator/blob/a523bc500afe6812d50afb3c7693d85169b10b5f/results/summary.txt) · [Synthesis](https://github.com/CircuitSage25/AES128-Hardware-Accelerator/blob/a523bc500afe6812d50afb3c7693d85169b10b5f/results/synthesis.txt)

A synthesizable Verilog core encrypts one 128-bit block in ten round clocks after acceptance. The testbench checks the ciphertext and the timing of every transaction.

```text
First block 00112233445566778899aabbccddeeff -> 69c4e0d86a7b0430d8cdb78070b4c55a
6 known answers and 128 deterministic OpenSSL comparisons
10 abort positions, busy-start rejection and consecutive requests
Held start: 2 more completions, 32 idle clocks, reset priority and 12 quiet clocks
PASS 1607 cycles, 134 output bits checked on every edge
PASS Icarus RTL, Verilator and synthesized netlist agree
```

### Simulation Results (Required)

The core accepts the first input at 15 ns. A second start while busy must not restart encryption. The first and second done pulses are due at 115 ns and 225 ns.

![Reference · AES-128 core](evidence/28.png)

### Simulation Results (Observed)

At 118 ns the complete FIPS ciphertext is visible, `busy=0` and `done=1`. The next block starts at 125 ns.

![GTKWave · AES-128 core](evidence/native/28.png)

Educational encryption primitive for a single block. It provides no decryption, authentication, message mode or key management. OpenSSL ECB is used solely as a block test oracle. Functional verification does not establish production security. A next step would add a ready/valid wrapper and test downstream stalls.

<a name="project-29"></a>

## 29 · FPGA front panel with PWM and a debounced counter

[Tested revision](https://github.com/CircuitSage25/FPGA-Digital-System-Design/tree/ae31a70d6bedd66254e04b083666e80551f8a2f6) · [CI](https://github.com/CircuitSage25/FPGA-Digital-System-Design/actions/runs/52911808105) · [Simulation](https://github.com/CircuitSage25/FPGA-Digital-System-Design/blob/ae31a70d6bedd66254e04b083666e80551f8a2f6/results/summary.txt) · [Synthesis](https://github.com/CircuitSage25/FPGA-Digital-System-Design/blob/ae31a70d6bedd66254e04b083666e80551f8a2f6/results/synthesis.txt) · [Routing](https://github.com/CircuitSage25/FPGA-Digital-System-Design/blob/ae31a70d6bedd66254e04b083666e80551f8a2f6/results/route.txt)

One clock drives a four-digit hexadecimal display, a button press counter and an 8-bit PWM phase accumulator. The design targets a 12 MHz iCE40 HX1K in a TQ144 package.

```text
PWM high clocks per 256: [0, 1, 64, 128, 255, 256, 256]
Display glyphs: 16 accepted presses: 54
PASS 5166 cycles, 31 output bits checked on every edge
PASS Icarus RTL, Verilator and synthesized netlist agree
PASS 204000 default-parameter clocks, press at 96000 and release at 192000
PASS all 65536 counter values on four digits and FFFF-to-0000 wrap
```

### Simulation Results (Required)

Ignore the first brief button pulse. After three stable samples, generate a single press pulse at 205 ns. Holding the button must not repeat the event.

![Reference · FPGA front panel](evidence/29.png)

### Simulation Results (Observed)

At 208 ns the accelerated bench shows `press_event=1` and `count=0001`. Scan selection advances while the count holds. The PWM output falls after 18 phase counts.

![GTKWave · FPGA front panel](evidence/native/29.png)

Verified by simulation and routing only. No board was programmed. The [pin allocation](https://github.com/CircuitSage25/FPGA-Digital-System-Design/blob/ae31a70d6bedd66254e04b083666e80551f8a2f6/constraints/hx1k.pcf) is a package example, not a board wiring guide. Confirm voltages, pins, drivers and reset conditioning against a real schematic before use. Next, measure bounce and display timing on hardware.

<a name="project-30"></a>

## 30 · ATmega328P interrupt and GPIO laboratory

[Tested revision](https://github.com/CircuitSage25/Embedded-C-Programming-Lab/tree/7c682c2cce7e50567817160b8d9c88be1cced98d) · [CI](https://github.com/CircuitSage25/Embedded-C-Programming-Lab/actions/runs/52911797701) · [Simulation](https://github.com/CircuitSage25/Embedded-C-Programming-Lab/blob/7c682c2cce7e50567817160b8d9c88be1cced98d/results/summary.txt)

An AVR program filters noisy button input without busy-waiting. A simavr harness runs the compiled firmware and checks transitions on the microcontroller pins.

```text
IRQ edges 10, timer ticks 44, heartbeat edges 4, LED transitions 2
PASS 16 MHz ATmega328P, GPIO, 1 ms timer and external interrupt
PASS short tap rejected, LED toggled at ticks 12 and 33, final LED low
PASS four vs five samples, release rearming and 200 us bounce
PASS LED transitions at ticks 12, 32 and 45 over 48 timer ticks
```

### Simulation Results (Required)

Reject the 2.2–3.7 ms tap. After bouncing stops at 7.2 ms, toggle the LED at tick 12. Ignore a brief release, accept a stable release and toggle again at tick 33.

![Reference · AVR interrupts](evidence/30.png)

### Simulation Results (Observed)

The simavr trace shows two LED transitions. At 12.3 ms PB5 is high. It returns low following tick 33. The native capture includes the small instruction and interrupt delays omitted from the ideal plot.

![GTKWave · AVR interrupts](evidence/native/30.png)

The target is modeled at 16 MHz in simavr 1.6. No physical MCU, switch or oscilloscope was used. The test excludes power consumption and analog input noise. Next, compare captured pin timing with a real board.
