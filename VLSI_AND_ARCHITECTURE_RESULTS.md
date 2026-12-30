# VLSI and computer architecture

[Portfolio](README.md) · [Verification record](VERIFICATION.md) · [Tools](TOOLS_AND_SETUP.md)

Each pair shows a checked simulation and its GTKWave capture. Mapped cell counts, timing paths and layout checks come from separate tool reports.

<a name="project-21"></a>

## 21 · RTL synthesis

[Source](https://github.com/CircuitSage25/RTL-Synthesis-Laboratory/tree/4435ec1671755222bda4dd82a6f94e288a68571a) · [Verification run](https://github.com/CircuitSage25/RTL-Synthesis-Laboratory/actions/runs/52686266364) · [Report](https://github.com/CircuitSage25/RTL-Synthesis-Laboratory/blob/4435ec1671755222bda4dd82a6f94e288a68571a/results/area.txt)

Three widths mapped to Nangate45 and replayed against unsigned addition.

### Simulation Results (Required)

With both operands at 8 bits, FF + 00 + carry-in 1 must produce 100 in hexadecimal. The extra bit distinguishes a carry from a zero sum.

![RTL synthesis annotated timing diagram](evidence/21.png)

### Simulation Results (Observed)

At 36 ns both outputs and the reference read 100. Icarus 12.0 checked every one of the 131,072 8-bit input combinations plus ten directed tests. The 16- and 32-bit runs each checked 12,000 seeded vectors plus ten directed tests per architecture, both before and after mapping.

![RTL synthesis in GTKWave](evidence/native/21.png)

<details>
<summary>Simulation log</summary>

```text
rtl PASS W=32 vectors=12010 both adders
mapped PASS W=32 vectors=12010 both adders
rtl PASS W=16 vectors=12010 both adders
mapped PASS W=16 vectors=12010 both adders
rtl PASS W=8 vectors=131082 both adders
mapped PASS W=8 vectors=131082 both adders
```

</details>

<a name="project-22"></a>

## 22 · RTL to GDSII

[Source](https://github.com/CircuitSage25/RTL-to-GDSII-OpenLane/tree/979ab093dd8c40d99d1161d30f7af41469027d8b) · [Verification run](https://github.com/CircuitSage25/RTL-to-GDSII-OpenLane/actions/runs/52686192070) · [Report](https://github.com/CircuitSage25/RTL-to-GDSII-OpenLane/blob/979ab093dd8c40d99d1161d30f7af41469027d8b/results/metrics.txt)

SKY130 GDS with zero Magic DRC violations and zero LVS errors.

### Simulation Results (Required)

The count must move from FE to FF, assert full and hold at FF through subsequent enabled rising edges.

![RTL to GDSII annotated timing diagram](evidence/22.png)

### Simulation Results (Observed)

At 2556 ns the count is FF and full is high. RTL and generic netlist simulations both passed 540 cycles, including 40 disabled cycles and seven blocked increments.

![RTL to GDSII in GTKWave](evidence/native/22.png)

The nominal extracted timing report gives +5.14 ns setup and +0.15 ns hold slack. The following image shows routing geometry from the GDS on SKY130 metals 1–4.

![Counter routing](evidence/layout/22.png)

<details>
<summary>Simulation log</summary>

```text
VCD info: dumpfile build/trace.vcd opened for output.
PASS 540 cycles, 40 disabled, 7 increments blocked at full
tb/bench.sv:30: $finish called at 5400000 (1ps)
```

</details>

<a name="project-23"></a>

## 23 · Static timing analysis

[Source](https://github.com/CircuitSage25/Static-Timing-Analysis-Lab/tree/3cbfe54a43efb7986c9d79ed644ff91e7ee5a632) · [Verification run](https://github.com/CircuitSage25/Static-Timing-Analysis-Lab/actions/runs/52694714636) · [Report](https://github.com/CircuitSage25/Static-Timing-Analysis-Lab/blob/3cbfe54a43efb7986c9d79ed644ff91e7ee5a632/results/nominal.rpt)

Positive nominal timing slack and a controlled setup violation.

### Simulation Results (Required)

After a reset the first two valid samples are FFFF and 0001. They must wrap the accumulator to zero. The invalid sample that follows must leave it there.

![Static timing analysis annotated timing diagram](evidence/23.png)

### Simulation Results (Observed)

The two totals agree after the first active edge. At 46 ns the accumulator and reference read 9F10. The simulation passed 2,048 cycles, including 884 wraps and 293 holds. The waveform shows logical behavior at a 10 ns testbench clock. The timing conclusions come from OpenSTA.

![Static timing analysis in GTKWave](evidence/native/23.png)

<details>
<summary>Simulation log</summary>

```text
VCD info: dumpfile build/trace.vcd opened for output.
PASS 2048 cycles with 884 wraps and 293 holds
tb/bench.sv:29: $finish called at 20480000 (1ps)
Clock (ns) | reg setup | reg hold | global setup | global hold (ns)
      2.00      1.0303      0.1150      0.9054      0.0580
      0.15     -0.8197      0.1150     -0.9446      0.0580
PASS nominal setup and hold, expected setup failure at 0.15 ns
```

</details>

<a name="project-24"></a>

## 24 · Single-cycle RISC-V

[Source](https://github.com/CircuitSage25/RISC-V-Single-Cycle-Processor/tree/2a01a8103c7d1978a3ddaac9b4d4d25ea6984111) · [Verification run](https://github.com/CircuitSage25/RISC-V-Single-Cycle-Processor/actions/runs/52686355274) · [Report](https://github.com/CircuitSage25/RISC-V-Single-Cycle-Processor/blob/2a01a8103c7d1978a3ddaac9b4d4d25ea6984111/results/synthesis.txt)

31 operations, 814 retirements and 99 stores.

### Simulation Results (Required)

The store at PC 0C hex writes 18 hex to address zero. LW must return that value and the next SUB must write 0C hex to x4. The following BEQ must skip the store at PC 1C hex.

![Single-cycle RISC-V annotated timing diagram](evidence/24.png)

### Simulation Results (Observed)

At 71 ns the SUB at PC 14 hex presents 0C hex for x4. The next committed PCs are 18 and 24 hex, so the wrong-path store never retires.

![Single-cycle RISC-V in GTKWave](evidence/native/24.png)

<details>
<summary>Simulation log</summary>

```text
net PASS case=0 retired=814 stores=99 stalls=0 redirects=13 cycles=815
net PASS case=1 retired=814 stores=99 stalls=0 redirects=13 cycles=815
net PASS case=2 retired=814 stores=99 stalls=0 redirects=13 cycles=815
net PASS case=3 retired=814 stores=99 stalls=0 redirects=13 cycles=815
net PASS case=4 retired=814 stores=99 stalls=0 redirects=13 cycles=815
obj/Vtb PASS case=0 retired=814 stores=99 stalls=0 redirects=13 cycles=815
obj/Vtb PASS case=1 retired=814 stores=99 stalls=0 redirects=13 cycles=815
obj/Vtb PASS case=2 retired=814 stores=99 stalls=0 redirects=13 cycles=815
obj/Vtb PASS case=3 retired=814 stores=99 stalls=0 redirects=13 cycles=815
obj/Vtb PASS case=4 retired=814 stores=99 stalls=0 redirects=13 cycles=815
rtl PASS case=0 retired=814 stores=99 stalls=0 redirects=13 cycles=815
rtl PASS case=1 retired=814 stores=99 stalls=0 redirects=13 cycles=815
rtl PASS case=2 retired=814 stores=99 stalls=0 redirects=13 cycles=815
rtl PASS case=3 retired=814 stores=99 stalls=0 redirects=13 cycles=815
rtl PASS case=4 retired=814 stores=99 stalls=0 redirects=13 cycles=815
DETECTED changed register value at retirement 0
```

</details>

<a name="project-25"></a>

## 25 · Pipelined RISC-V

[Source](https://github.com/CircuitSage25/RISC-V-Pipelined-Processor/tree/3069bb74e5570953c7bdfa4ae8d3e912fde4d416) · [Verification run](https://github.com/CircuitSage25/RISC-V-Pipelined-Processor/actions/runs/52686352640) · [Report](https://github.com/CircuitSage25/RISC-V-Pipelined-Processor/blob/3069bb74e5570953c7bdfa4ae8d3e912fde4d416/results/synthesis.txt)

Five load stalls, 13 redirects and two younger slots flushed on a taken branch.

### Simulation Results (Required)

The store sends 18 hex to address zero. The load at PC 10 hex feeds the subtract at PC 14 hex. The pipeline must hold the dependent instruction for one cycle, then skip the wrong-path store on the taken BEQ.

![Pipelined RISC-V annotated timing diagram](evidence/25.png)

### Simulation Results (Observed)

The fetch PC holds at 18 hex during the stall. At 86 ns mem_read is high. The retirement trace moves from PC 10 at cycle 8 to PC 14 at cycle 10. The next branch redirects fetch to PC 24 hex.

![Pipelined RISC-V in GTKWave](evidence/native/25.png)

<details>
<summary>Simulation log</summary>

```text
net PASS case=0 retired=814 stores=99 stalls=5 redirects=13 cycles=849
net PASS case=1 retired=814 stores=99 stalls=5 redirects=13 cycles=849
net PASS case=2 retired=814 stores=99 stalls=5 redirects=13 cycles=849
net PASS case=3 retired=814 stores=99 stalls=5 redirects=13 cycles=849
net PASS case=4 retired=814 stores=99 stalls=5 redirects=13 cycles=849
obj/Vtb PASS case=0 retired=814 stores=99 stalls=5 redirects=13 cycles=849
obj/Vtb PASS case=1 retired=814 stores=99 stalls=5 redirects=13 cycles=849
obj/Vtb PASS case=2 retired=814 stores=99 stalls=5 redirects=13 cycles=849
obj/Vtb PASS case=3 retired=814 stores=99 stalls=5 redirects=13 cycles=849
obj/Vtb PASS case=4 retired=814 stores=99 stalls=5 redirects=13 cycles=849
rtl PASS case=0 retired=814 stores=99 stalls=5 redirects=13 cycles=849
rtl PASS case=1 retired=814 stores=99 stalls=5 redirects=13 cycles=849
rtl PASS case=2 retired=814 stores=99 stalls=5 redirects=13 cycles=849
rtl PASS case=3 retired=814 stores=99 stalls=5 redirects=13 cycles=849
rtl PASS case=4 retired=814 stores=99 stalls=5 redirects=13 cycles=849
DETECTED changed register value at retirement 0
```

</details>
