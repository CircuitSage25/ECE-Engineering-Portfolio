# Interview preparation

Explain the design choice, show a failure case and name the limit of the evidence.

| Question | Evidence to discuss |
|---|---|
| How do you handle multiple asserted requests? | Show which input wins and how valid distinguishes zero from request 0. |
| Does carry out imply signed overflow? | Contrast 15 + 1 with 7 + 1 in four bits. Interpret both signed sums. |
| What happens between clock edges? | Change data while a latch is open. Compare its output with an edge-triggered register. |
| Why test internal carries? | A correct final sum can hide a miswired exported carry vector. |
| Can 10101 produce two matches? | Explain suffix retention and the Mealy versus Moore observation point. |
| [Does the sign bit tell you whether overflow occurred?](RTL_PROTOCOL_RESULTS.md#project-6) | Compare unsigned carry and signed range on 0x7FFFFFFF + 1. |
| [What if the baud divisor changes during a byte?](RTL_PROTOCOL_RESULTS.md#project-7) | Show the captured period in the first frame, then explain the timing error of a mismatched peer. |
| [Why monitor the SPI pins as well as loopback?](RTL_PROTOCOL_RESULTS.md#project-8) | Both endpoints can agree on the wrong wire order. Check against the expected MSB first. |
| [Why can full stay high after a pop?](RTL_PROTOCOL_RESULTS.md#project-9) | Show the delayed Gray pointer and distinguish a conservative flag from data loss. |
| [What if W arrives before AW?](RTL_PROTOCOL_RESULTS.md#project-10) | Track the saved strobes and data until the address arrives, then stall BREADY. |
| [Why use repeated START?](RTL_PROTOCOL_RESULTS.md#project-8) | The controller writes the register index and changes direction without releasing the bus. The last read byte ends with a controller NACK. |
| [How do you release reset with a stopped clock?](RTL_PROTOCOL_RESULTS.md#project-9) | Assert both domains asynchronously. Each local synchronizer waits for its own clock before releasing the pointer and flag logic. |
| [Why check the assertion checker?](SYSTEMVERILOG_RESULTS.md#lab-13) | Inject one violation at a time and require its own error signature. |
| [What does complete coverage miss?](SYSTEMVERILOG_RESULTS.md#lab-15) | A FIFO can visit every bin and still return the wrong byte. Check it against a reference queue. |
| [Why use nonblocking assignments?](VERIFICATION_AND_CMOS_RESULTS.md#project-16) | They let both reads sample the pre-write state, independent of the order of the statements. |
| [Why sample the interface instead of sending the sequence item directly to the scoreboard?](VERIFICATION_AND_CMOS_RESULTS.md#project-17) | An item describes intent. Sampling pins also exposes a driver that presents the wrong values. The coverage bitmap detects missing operand pairs even if the transaction total is correct. |
| [Can W precede AW?](VERIFICATION_AND_CMOS_RESULTS.md#project-18) | Yes. The target buffers the accepted data and its strobes until the address arrives. |
| [Why define logic thresholds at slope −1?](VERIFICATION_AND_CMOS_RESULTS.md#project-19) | The magnitude of the voltage gain crosses unity at those points. Small disturbances outside the transition region are attenuated. |
| [Why compare the always-enabled case?](VERIFICATION_AND_CMOS_RESULTS.md#project-20) | With isolation inactive, both product buses must have identical transitions. This checks that the input streams align. |

For future work, bring an actual artifact such as a timing report, BER plot or interrupt trace. Separate model assumptions, simulation evidence and lab measurements.

## VLSI and computer architecture

**How can a design with more cells use less area?** Each library cell has its own area. A mapping with many small gates can occupy less space than one with fewer large gates.

**Why run both DRC and LVS?** DRC tests geometry against layout rules. LVS compares extracted connectivity against the circuit and can catch a legal wire that connects the wrong nodes.

**Why did shortening the period leave hold unchanged?** For a same-edge hold check the launch and capture event are the same edge. Setup uses the following capture edge and loses exactly the period reduction.

**What limits the clock period?** The longest combinational path between registers sets the minimum period. A load can cross both memories in this design.

**Why does a load need a bubble when an ADD does not?** An ADD result is available from the previous execute stage. Load data becomes available only after the memory stage, so the dependent execute slot must wait.

## Computer architecture, FPGA and firmware

**Why can LRU and FIFO disagree on the fifth access?** A hit changes recency without changing arrival order. The two policies evict different lines at the next conflict.

**Why predict before updating?** Training with the current outcome would leak the answer and inflate measured accuracy.

**Why does the AES core take eleven clocks per block?** The acceptance edge performs the initial key addition, followed by ten round clocks. The next block starts one edge after completion.

**Does a passing clock constraint validate a board?** The routing tool estimates path delay. It does not check external wiring, display drivers or the real switch waveform.

**Why toggle the LED only after five timer samples?** An interrupt indicates a change. Repeated sampling distinguishes a stable press from short contact bounce.

## Embedded systems and microcontrollers

**How can a medium-priority task delay a high-priority task?** [Compare both FreeRTOS runs](EMBEDDED_SYSTEMS_RESULTS.md#project-31). The worker can preempt the lock owner while a reader waits. Inheritance gives the owner the priority needed to release the mutex first.

**Why does a 3.2 V sample have two possible alarm states?** The sketch retains the last decision between 3.0 V and 3.5 V while armed. A fault or disarm clears that state.

**What does the IMU error bound mean?** It bounds numerical agreement with a reference filter on synthetic inputs. Real accuracy depends on mounting, acceleration and calibration.

**What does carry mean after unsigned subtraction?** It indicates a borrow. Try 00H minus 01H and observe the FFH result.

**Why measure the interrupt spacing separately?** Timer overflow and a write inside the handler occur at different points. Instruction completion can change interrupt dispatch latency.

## Communication systems

**Why does a longer prefix stop improving the OFDM result?** The last echo arrives eight samples late. Once the cyclic prefix spans that delay, increasing its length reduces the useful fraction of the frame. [Compare the prefix sweep](COMMUNICATION_SYSTEMS_RESULTS.md#project-38).

**Why do coherent QPSK and BPSK have the same BER in AWGN?** QPSK splits two independent bits across orthogonal coordinates. At equal energy per bit each has the same decision distance and noise variance as BPSK.

**Can a CRC miss a burst?** A degree-eight generator detects all bursts of span eight or less. An error equal to the generator has zero remainder and spans nine bits. [See the injected faults](COMMUNICATION_SYSTEMS_RESULTS.md#project-39).

**How does SECDED detect two flipped bits?** A nonzero Hamming syndrome with even overall parity signals a double fault under the two-error assumption. The receiver rejects the word instead of applying a single-bit correction. [See the fault counts](COMMUNICATION_SYSTEMS_RESULTS.md#project-39).

**When does a uniform input fail to maximize capacity?** In the example Z channel, one input is noiseless while the other can produce either output. The optimum assigns probability 0.4 to the noisy input, producing about 0.322 bits per use. [Compare the channel models](COMMUNICATION_SYSTEMS_RESULTS.md#project-40).
