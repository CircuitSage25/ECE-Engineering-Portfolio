# Design verification and CMOS

[Portfolio](README.md) · [Verification record](VERIFICATION.md) · [Tested revisions](evidence/verification_cmos.json) · [Setup](TOOLS_AND_SETUP.md)

Compare each requirement with the corresponding simulation. The annotated plots use the same data as the native captures. The four digital regressions include five negative tests. The analog checks use numerical thresholds and independent crossing measurements.

| Project | What I checked |
|---|---|
| [16 · Dual-port RAM](https://github.com/CircuitSage25/Dual-Port-RAM-Verification) | [2,304 command and address cases, 17 write collisions and all 18 bins](VERIFICATION_AND_CMOS_RESULTS.md#project-16) |
| [17 · UVM adder](https://github.com/CircuitSage25/UVM-Verification-Lab) | [65,536 unique operand pairs, four directed cases and an injected bad response](VERIFICATION_AND_CMOS_RESULTS.md#project-17) |
| [18 · AXI4-Lite verification](https://github.com/CircuitSage25/AXI4-Lite-Protocol-Verification) | [644 writes, 1,287 reads and all 96 combinations of channel order, strobes and stalls](VERIFICATION_AND_CMOS_RESULTS.md#project-18) |
| [19 · CMOS inverter](https://github.com/CircuitSage25/CMOS-Circuit-Simulation) | [0.9000 V switching point and 0.6655 V noise margins in a 1.8 V Level 1 model](VERIFICATION_AND_CMOS_RESULTS.md#project-19) |
| [20 · Low-power multiplier](https://github.com/CircuitSage25/Low-Power-RTL-Design) | [69.8% fewer sampled product bit flips at 25% enable duty across 4,096 inputs](VERIFICATION_AND_CMOS_RESULTS.md#project-20) |

<a name="project-16"></a>

## 16 · Dual-port RAM

[Project](https://github.com/CircuitSage25/Dual-Port-RAM-Verification/tree/134d3e02bb87e54ce39dba6ad0a45a783ccc7de8) · [Simulation log](https://github.com/CircuitSage25/Dual-Port-RAM-Verification/blob/134d3e02bb87e54ce39dba6ad0a45a783ccc7de8/results/summary.txt) · [Synthesis](https://github.com/CircuitSage25/Dual-Port-RAM-Verification/blob/134d3e02bb87e54ce39dba6ad0a45a783ccc7de8/results/synthesis.txt) · [CI run](https://github.com/CircuitSage25/Dual-Port-RAM-Verification/actions/runs/52454285179)

Two clients share a 16 × 8-bit synchronous RAM. This project defines what each port reads during a write and verifies **all 2,304 combinations** of command pairs and address pairs.

### Simulation Results (Required)

Both ports must see the old byte on a write edge. If both write to address 3 at once, port B must win. A subsequent read must return `5A` on both ports.

![Annotated reference for Dual-port RAM](evidence/16.png)

### Simulation Results (Observed)

The write collision at 35 ns returns `12`. At **48 ns** both `qa` and `qb` show `5A`. Reset clears the output registers, and the following read recovers `5A` and `34` from addresses 3 and 4.

![Dual-port RAM · gtkwave](evidence/native/16.png)

The same RAM scoreboard also passed on the synthesized netlist in Icarus. The 17 collision cases include a directed example followed by one double write per address.

```text
PASS RAM | 2304 command/address cases | 9243 output checks | 17 write collisions | 18/18 bins
MATCH Icarus RTL, Verilator RTL and Icarus netlist summaries
DETECTED RAM A mismatch
```

The memory uses a single clock and explicit arbitration. A target FPGA may implement different read-during-write semantics. Compare the same test against a vendor RAM primitive before inferring block RAM behavior.

<a name="project-17"></a>

## 17 · UVM adder

[Project](https://github.com/CircuitSage25/UVM-Verification-Lab/tree/8d13a7641ad549756a4323df74dc815592eac326) · [Simulation log](https://github.com/CircuitSage25/UVM-Verification-Lab/blob/8d13a7641ad549756a4323df74dc815592eac326/results/summary.txt) · [Synthesis](https://github.com/CircuitSage25/UVM-Verification-Lab/blob/8d13a7641ad549756a4323df74dc815592eac326/results/synthesis.txt) · [CI run](https://github.com/CircuitSage25/UVM-Verification-Lab/actions/runs/52454009655)

An 8-bit result of `FF` can mean an exact sum or an overflow. This UVM testbench checks both the registered sum and its clip flag for **every unsigned byte pair**.

### Simulation Results (Required)

For valid inputs the output must equal `min(a + b, 255)`. Assert `clipped` only when the mathematical sum exceeds 255. The two marked boundary transactions differ by a single input count.

![Annotated reference for UVM adder](evidence/17.png)

### Simulation Results (Observed)

At **38 ns**, `FA + 06` returns `FF` with `clipped=1`. The preceding `FA + 05` also returned `FF`, with `clipped=0`.

![UVM adder · gtkwave](evidence/native/17.png)

A separate Icarus bench drives a disabled cycle after every legal byte pair. Both the RTL and synthesized netlist passed the idle, reset and recovery checks.

```text
PASS UVM | 65540 checked | 65536 unique pairs | 32641 below | 257 exact | 32642 saturated
UVM_ERROR=0 UVM_FATAL=0
DETECTED adder mismatch
REPLAY 131076 cycles | 65536 pairs with idle holds | reset priority and recovery
```

The run uses the [pinned UVM 2020.3.1 source](https://github.com/verilator/uvm/tree/656f20d087370a7c742e00188d20bbf30fa95339) with `UVM_NO_DPI`. The two expected warnings concern DPI support and component name checking. The test uses one in-order interface. Extend it with randomized idle gaps and a queued predictor for a pipelined DUT.

<a name="project-18"></a>

## 18 · AXI4-Lite verification

[Project](https://github.com/CircuitSage25/AXI4-Lite-Protocol-Verification/tree/703030cb8f02347a1f494876ea36381ce71a73c4) · [Simulation log](https://github.com/CircuitSage25/AXI4-Lite-Protocol-Verification/blob/703030cb8f02347a1f494876ea36381ce71a73c4/results/summary.txt) · [Synthesis](https://github.com/CircuitSage25/AXI4-Lite-Protocol-Verification/blob/703030cb8f02347a1f494876ea36381ce71a73c4/results/synthesis.txt) · [CI run](https://github.com/CircuitSage25/AXI4-Lite-Protocol-Verification/actions/runs/52454285728)

Exercise independent address and data handshakes, byte strobes, delayed responses and reset cancellation on a four-register AXI4-Lite peripheral. The bench checks **96 coverage bins** and all 256 byte addresses.

### Simulation Results (Required)

The target must buffer either half of a write. A simultaneous read on its commit edge must see the old word. Read and write responses must remain stable while stalled.

![Annotated reference for AXI4-Lite verification](evidence/18.png)

### Simulation Results (Observed)

The write address arrives first. The read on the commit edge returns zero. At **118 ns**, `rvalid=1` and `rdata=1234ABCD` while the consumer still holds `rready=0`.

![AXI4-Lite verification · gtkwave](evidence/native/18.png)

The driver held new AW, W and AR requests through four blocked clock edges per channel. Changing WDATA while stalled triggered the expected assertion. With stable data, the masked write returned `11BB33DD`.

```text
STALL AW=4 W=4 AR=4 | masked readback=11BB33DD
PASS AXI | 644 writes | 1287 reads | 252 invalid addresses | 96/96 bins | 1478 stalled cycles
DETECTED AXI read mismatch
DETECTED W stall violation
```

The register map, commit latency, single outstanding response per direction and old-data read policy belong to this target. This is a directed regression. Extend it with randomized, independent ready patterns and a configurable response latency.

<a name="project-19"></a>

## 19 · CMOS inverter

[Project](https://github.com/CircuitSage25/CMOS-Circuit-Simulation/tree/b41c9b7143d90def0f4379e10d8edd0d9c8dd7a0) · [Simulation log](https://github.com/CircuitSage25/CMOS-Circuit-Simulation/blob/b41c9b7143d90def0f4379e10d8edd0d9c8dd7a0/results/summary.txt) · [Circuit](https://github.com/CircuitSage25/CMOS-Circuit-Simulation/blob/b41c9b7143d90def0f4379e10d8edd0d9c8dd7a0/spice/inverter.cir) · [CI run](https://github.com/CircuitSage25/CMOS-Circuit-Simulation/actions/runs/52454760157)

Measure the switching threshold, static noise margins and propagation delay of a **1.8 V CMOS inverter**. Compare two capacitive loads under the same input pulse.

### Simulation Results (Required)

The matched device strengths should put the switching point within 5 mV of half the supply. Both noise margins must exceed 0.5 V and agree within 5 mV. Increasing the load must slow both edges.

![Annotated reference for CMOS inverter](evidence/19.png)

### Simulation Results (Observed)

The DC sweep crosses `Vin = Vout` at **0.9000 V**. Both margins are **0.6655 V**. At 20 fF both propagation delays are 33.88 ps. At 40 fF both rise to 55.06 ps.

![CMOS inverter · dc](evidence/native/19-dc.png)

![CMOS inverter · tran](evidence/native/19-tran.png)

Each of the eight interpolated delays agreed with a separate ngspice measurement within 0.01 ps. Every corresponding delay increased at the heavier load.

```text
DC 1801 points | VIL=0.7777 VM=0.9000 VIH=1.0223 V
LEVELS VOL=0.1122 VOH=1.6878 NML=0.6655 NMH=0.6655 V
20 fF | tPHL=33.88 ps | tPLH=33.88 ps
40 fF | tPHL=55.06 ps | tPLH=55.06 ps
PASS CMOS | monotonic DC | symmetric margins | 8 delays matched ngspice
```

These Level 1 parameters illustrate a symmetric inverter. They omit process corners and extracted interconnect. Repeat the load sweep with a characterized PDK and temperature corners before drawing process-specific conclusions.

<a name="project-20"></a>

## 20 · Low-power multiplier

[Project](https://github.com/CircuitSage25/Low-Power-RTL-Design/tree/a0cf01b7b4c88684f8263c7ae01ee26218d65c78) · [Simulation log](https://github.com/CircuitSage25/Low-Power-RTL-Design/blob/a0cf01b7b4c88684f8263c7ae01ee26218d65c78/results/summary.txt) · [Synthesis](https://github.com/CircuitSage25/Low-Power-RTL-Design/blob/a0cf01b7b4c88684f8263c7ae01ee26218d65c78/results/synthesis.txt) · [CI run](https://github.com/CircuitSage25/Low-Power-RTL-Design/actions/runs/52454284666)

Compare two unsigned 8 × 8 multipliers with the same output enable. One gates its operands to zero during idle cycles. At 25% enable duty, **sampled product transitions fell by 69.8%** in this workload.

### Simulation Results (Required)

Both outputs must register the product while enabled, hold during idle and clear on synchronous reset. The isolated combinational product must remain zero throughout idle.

![Annotated reference for Low-power multiplier](evidence/20.png)

### Simulation Results (Observed)

At **48 ns**, the operands are `11` and `17` in hexadecimal. The baseline product is `0187` and the isolated product is `0000`. Both output registers still hold `006C`.

![Low-power multiplier · gtkwave](evidence/native/20.png)

At the same 50% duty cycle, grouped activity reduced sampled product transitions by 45.3%, while alternating activity reduced them by 11.0%. A Python model independently reproduced the six pairs of transition counts.

```text
ACTIVITY 0/16 enabled | baseline=30623 isolated=0
ACTIVITY 4/16 enabled | baseline=30623 isolated=9252
ACTIVITY 8/16 enabled | baseline=30623 isolated=16764
ACTIVITY 12/16 enabled | baseline=30623 isolated=24392
ACTIVITY 16/16 enabled | baseline=30623 isolated=30623
ACTIVITY alternating 8/16 | baseline=30623 isolated=27262
PASS multiply | 65536 byte pairs | 90124 checked cycles | 6 activity profiles
MATCH independent transition counts for 6 profiles
MATCH Icarus and Verilator summaries
DETECTED product mismatch
```

These counts cover sampled product bits only. They exclude internal glitches, clock power and physical capacitance. Next, compare mapped netlists with the same timing constraints and activity annotations.
