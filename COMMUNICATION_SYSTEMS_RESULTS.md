# Communication systems

[Verification record](VERIFICATION.md) · [Setup](TOOLS_AND_SETUP.md#communication-systems) · [Project tracker](PROJECT_TRACKER.md)

Each experiment pairs a theoretical reference with a **native MATLAB R2025b figure**. The linked MATLAB run used the source shown alongside the figure. The original PNG, measurements, log and checksums are in each project's `results/matlab/` directory. Expand a Python comparison to see the independent simulation.

Run `addpath('matlab')` and then `run_lab` from a project root in MATLAB. The experiments use base MATLAB. Randomized runs use seed 2026 with separate random streams in MATLAB and Python. Compare each run with theory. The counts can differ between implementations.

For the Python tests, install the project's requirements and run `make check`. The five projects include 34 unit tests and five executable Python examples. The OFDM project also supports `make crosscheck` in GNU Octave.

<a name="project-36"></a>

## 36 · [Analog communication lab](https://github.com/CircuitSage25/Analog-Communication-Lab)

[Tested revision](https://github.com/CircuitSage25/Analog-Communication-Lab/tree/1d6a5fd17609451166b09aafda878e35ddd5caa6) · [Project checks](https://github.com/CircuitSage25/Analog-Communication-Lab/actions/runs/53261309533)

### Simulation Results (Required)

The AM carrier has amplitude one with two sidebands of amplitude 0.35. FM and PM magnitudes follow |Jₖ(β)|, where Jₖ is the Bessel function of the first kind. Summing predicted line powers symmetrically about the carrier gives 99% widths of 2, 8 and 4 kHz respectively. The simulation checks this width independently using all real FFT bins.

![AM, FM and PM line predictions](evidence/36.png)

### Simulation Results (Observed)

#### MATLAB R2025b

MATLAB recovered all three messages with RMSE below 10⁻⁶. The measured 99% power widths were **2 kHz for AM, 8 kHz for FM and 4 kHz for PM**. Each circle marks the predicted amplitude at an FFT line.

![MATLAB passband signals, recovered messages and measured FFT lines](evidence/matlab/36.png)

[MATLAB source](https://github.com/CircuitSage25/Analog-Communication-Lab/blob/56512a2f080a317a290324518859fd50f0073107/matlab/run_lab.m) · [MATLAB run](https://github.com/CircuitSage25/Analog-Communication-Lab/actions/runs/53260994438) · [Measurements](https://github.com/CircuitSage25/Analog-Communication-Lab/blob/1d6a5fd17609451166b09aafda878e35ddd5caa6/results/matlab/measurements.csv) · [Export checksums](https://github.com/CircuitSage25/Analog-Communication-Lab/blob/1d6a5fd17609451166b09aafda878e35ddd5caa6/results/matlab/SHA256SUMS)

<details>
<summary>MATLAB execution log</summary>

```text
MATLAB R2025b / 25.2.0.3360999 (R2025b) Update 7
PASS AM  RMSE 9.29e-14, 99% power width 2000 Hz
PASS FM  RMSE 8.06e-13, 99% power width 8000 Hz
PASS PM  RMSE 6.58e-14, 99% power width 4000 Hz
```

</details>

<details>
<summary>Independent Python simulation</summary>

At the default tone, the largest recovery RMSE was about 8.1 × 10⁻¹³. Each row of the plot pairs two cycles of recovered message with the measured single-sided spectrum. FM spreads the most power away from the carrier at these settings.

![Passband records, recovered messages and measured spectra](evidence/observed/36.png)

```text
PASS AM index 0.7, 99% width 2000 Hz, 17 spectral lines checked
PASS FM index 3, 99% width 8000 Hz, 17 spectral lines checked
PASS PM index 1.5, 99% width 4000 Hz, 17 spectral lines checked
PASS All recovery RMSEs below 1e-6 and peak line errors below 1e-7
```

[Python measurements](https://github.com/CircuitSage25/Analog-Communication-Lab/blob/1d6a5fd17609451166b09aafda878e35ddd5caa6/results/measurements.csv) · [Python log](https://github.com/CircuitSage25/Analog-Communication-Lab/blob/1d6a5fd17609451166b09aafda878e35ddd5caa6/results/summary.txt)

</details>

<a name="project-37"></a>

## 37 · [Digital modulation simulator](https://github.com/CircuitSage25/Digital-Modulation-Simulator)

[Tested revision](https://github.com/CircuitSage25/Digital-Modulation-Simulator/tree/0c580dbc3f4b9bee2b20e607d1f42a64e6458cd1) · [Project checks](https://github.com/CircuitSage25/Digital-Modulation-Simulator/actions/runs/53261342250)

### Simulation Results (Required)

The five schemes give three distinct theoretical curves. The sweep uses Eᵦ/N₀ from −2 to 8 dB in 2 dB steps. At 6 dB the predicted BPSK and QPSK BER is about 0.00239.

![Analytical bit error probability against energy per bit](evidence/37.png)

### Simulation Results (Observed)

#### MATLAB R2025b

MATLAB sent **7.2 million bits**. All 30 BER points passed the theory check. At 6 dB, BPSK had 576 errors and QPSK had 554 errors in 240,000 bits each. Crosses in the receiver panels mark the ideal signal points.

![MATLAB coherent BER comparison and received constellation samples](evidence/matlab/37.png)

[MATLAB source](https://github.com/CircuitSage25/Digital-Modulation-Simulator/blob/917e9a4ad70d6a70950656a36052bf0795c56257/matlab/run_lab.m) · [MATLAB run](https://github.com/CircuitSage25/Digital-Modulation-Simulator/actions/runs/53261113353) · [Measurements](https://github.com/CircuitSage25/Digital-Modulation-Simulator/blob/0c580dbc3f4b9bee2b20e607d1f42a64e6458cd1/results/matlab/measurements.csv) · [Export checksums](https://github.com/CircuitSage25/Digital-Modulation-Simulator/blob/0c580dbc3f4b9bee2b20e607d1f42a64e6458cd1/results/matlab/SHA256SUMS)

<details>
<summary>MATLAB execution log</summary>

```text
MATLAB R2025b / 25.2.0.3360999 (R2025b) Update 7
PASS ASK at 6 dB  5496 / 240000 bit errors
PASS BFSK at 6 dB  5539 / 240000 bit errors
PASS BPSK at 6 dB  576 / 240000 bit errors
PASS QPSK at 6 dB  554 / 240000 bit errors
PASS 16-QAM at 6 dB  6661 / 240000 bit errors
PASS 30 BER comparisons against AWGN theory, 7200000 bits
```

</details>

<details>
<summary>Independent Python simulation</summary>

The receiver plots show 700 observations per scheme at 6 dB with ideal signal points marked by crosses. BPSK and QPSK measured 0.002425 and 0.002400 BER. Their curves nearly overlap, as predicted. Each BER point uses 240,000 bits.

![Noisy decision coordinates and measured BER](evidence/observed/37.png)

```text
PASS ASK at 6 dB, 5614 errors in 240000 bits
PASS BFSK at 6 dB, 5343 errors in 240000 bits
PASS BPSK at 6 dB, 582 errors in 240000 bits
PASS QPSK at 6 dB, 576 errors in 240000 bits
PASS 16-QAM at 6 dB, 6901 errors in 240000 bits
PASS 30 BER points within the symbol-aware tolerance, 7200000 transmitted bits
```

[Python measurements](https://github.com/CircuitSage25/Digital-Modulation-Simulator/blob/0c580dbc3f4b9bee2b20e607d1f42a64e6458cd1/results/measurements.csv) · [Python log](https://github.com/CircuitSage25/Digital-Modulation-Simulator/blob/0c580dbc3f4b9bee2b20e607d1f42a64e6458cd1/results/summary.txt)

</details>

<a name="project-38"></a>

## 38 · [OFDM communication system](https://github.com/CircuitSage25/OFDM-Communication-System)

[Tested revision](https://github.com/CircuitSage25/OFDM-Communication-System/tree/576c268382e8535aec9a72fe904a7aab0d153bac) · [Project checks](https://github.com/CircuitSage25/OFDM-Communication-System/actions/runs/53261374472)

### Simulation Results (Required)

When the prefix covers the eight-sample echo, the expected BER is the average of Q(√(Eₛ/N₀) · |H[k]|) across carriers. The reference evaluates the channel polynomial directly. For shorter prefixes, the mean squared error before equalization is 2|h[8]|² max(8 − CP, 0)/64. The CSV leaves BER theory blank where the circular model fails.

![Predicted mismatch by prefix length and theoretical BER](evidence/38.png)

### Simulation Results (Observed)

#### MATLAB R2025b

In MATLAB at 12 dB, the two-path BER fell from **3.90% to 1.73%** when the cyclic prefix grew from zero to eight samples. Prefixes of eight and sixteen samples both gave 4,543 errors in 262,144 bits. A longer prefix used more airtime with no improvement in this test.

![MATLAB prefix sweep, channel response and error rate under multipath](evidence/matlab/38.png)

[MATLAB source](https://github.com/CircuitSage25/OFDM-Communication-System/blob/d5361bb6973ee4159cdf4c06898d3521feb6546e/matlab/run_lab.m) · [MATLAB run](https://github.com/CircuitSage25/OFDM-Communication-System/actions/runs/53261110630) · [Measurements](https://github.com/CircuitSage25/OFDM-Communication-System/blob/576c268382e8535aec9a72fe904a7aab0d153bac/results/matlab/measurements.csv) · [Export checksums](https://github.com/CircuitSage25/OFDM-Communication-System/blob/576c268382e8535aec9a72fe904a7aab0d153bac/results/matlab/SHA256SUMS)

<details>
<summary>MATLAB execution log</summary>

```text
MATLAB R2025b / 25.2.0.3360999 (R2025b) Update 7
PASS AWGN at 12 dB  11 / 262144 bit errors, mismatch power 3.3704e-32
PASS CP 0 at 12 dB  10217 / 262144 bit errors, mismatch power 0.079498
PASS CP 4 at 12 dB  7630 / 262144 bit errors, mismatch power 0.039714
PASS CP 8 at 12 dB  4543 / 262144 bit errors, mismatch power 1.2013e-30
PASS CP 16 at 12 dB  4543 / 262144 bit errors, mismatch power 1.2013e-30
```

</details>

<details>
<summary>Independent Python simulation</summary>

At 12 dB the two-path BER fell from 3.98% without a prefix to 1.75% with eight samples. Extending it to 16 gave the same error count at all five SNR settings and used more airtime. The two curves overlap. The measured pre-equalizer mismatch for prefixes 0 and 4 was 8.02% and 4.02%.

![Measured prefix mismatch and BER for the five channel configurations](evidence/observed/38.png)

```text
PASS AWGN at 12 dB, 11 errors in 262144 bits
PASS CP 0 at 12 dB, 10428 errors in 262144 bits
PASS CP 4 at 12 dB, 7609 errors in 262144 bits
PASS CP 8 at 12 dB, 4591 errors in 262144 bits
PASS CP 16 at 12 dB, 4591 errors in 262144 bits
PASS 15 BER checks against theory, 2 short-prefix power checks, CP 8 and 16 agree
```

[Python measurements](https://github.com/CircuitSage25/OFDM-Communication-System/blob/576c268382e8535aec9a72fe904a7aab0d153bac/results/measurements.csv) · [Python log](https://github.com/CircuitSage25/OFDM-Communication-System/blob/576c268382e8535aec9a72fe904a7aab0d153bac/results/summary.txt)

</details>

<a name="project-39"></a>

## 39 · [Error correction and detection lab](https://github.com/CircuitSage25/Error-Correction-Coding-Lab)

[Tested revision](https://github.com/CircuitSage25/Error-Correction-Coding-Lab/tree/5d1bb0f7fc0f0d18c508d23e92867431e19a1271) · [Project checks](https://github.com/CircuitSage25/Error-Correction-Coding-Lab/actions/runs/53261375162)

### Simulation Results (Required)

For 16 possible payloads, the extended code must correct all 16 × 8 single faults and reject all 16 × 28 double faults. The BER plot uses the original (7,4) code.

The uncoded BER equals the flip probability p. The Hamming reference sums radius-one decoding regions around codewords of weights 0, 3, 4 and 7 with multiplicities 1, 7, 7 and 1. A degree-eight CRC detects every nonzero burst of span up to eight bits. The right panel counts every placement and interior bit pattern in the 80-bit frame.

![Predicted uncoded and Hamming BER with guaranteed CRC burst counts](evidence/39.png)

### Simulation Results (Observed)

#### MATLAB R2025b

At a 4% flip probability, MATLAB measured **1,595 uncoded errors, 533 Hamming errors and 184 Viterbi errors** in 40,000 payload bits per scheme. CRC-8 detected all 9,471 tested bursts of span one through eight. The nine-bit generator pattern still passed undetected.

![MATLAB decoded bit error rates and enumerated CRC burst detections](evidence/matlab/39.png)

[MATLAB source](https://github.com/CircuitSage25/Error-Correction-Coding-Lab/blob/2e79df010c95d9f01335aa8cf6a7f929a8f713cb/matlab/run_lab.m) · [MATLAB run](https://github.com/CircuitSage25/Error-Correction-Coding-Lab/actions/runs/53261110400) · [Measurements](https://github.com/CircuitSage25/Error-Correction-Coding-Lab/blob/5d1bb0f7fc0f0d18c508d23e92867431e19a1271/results/matlab/measurements.csv) · [Export checksums](https://github.com/CircuitSage25/Error-Correction-Coding-Lab/blob/5d1bb0f7fc0f0d18c508d23e92867431e19a1271/results/matlab/SHA256SUMS)

<details>
<summary>MATLAB execution log</summary>

```text
MATLAB R2025b / 25.2.0.3360999 (R2025b) Update 7
PASS 112 Hamming corrections, 128 SECDED corrections, 448 double faults flagged
PASS CRC-8 check F4, 9471 bursts detected and one undetected nine-bit pattern
PASS p = 0.04, raw 1595, Hamming 533, Viterbi 184 errors in 40000 bits
```

</details>

<details>
<summary>Independent Python simulation</summary>

At p = 0.04, hard-decision Viterbi decoding reduced 1,652 raw errors to 161 in equal-length payload trials. At p = 0.16 it produced 8,052 errors versus 6,409 uncoded. Coding can hurt in this regime. The nine-bit error mask 0x107 is the generator itself, so it passes the CRC check despite changing the frame.

![Payload errors after decoding and enumerated burst detections](evidence/observed/39.png)

```text
PASS 112 of 112 single-bit Hamming errors corrected
PASS SECDED (8,4) corrected 128 single faults and rejected 448 double faults
PASS CRC-8 check F4, 9471 bursts of spans 1..8 detected, 9-bit counterexample confirmed
PASS 8 BSC points within bounds for uncoded and Hamming BER
PASS At p=0.04, uncoded 1652, Hamming 501, Viterbi 161 errors in 40000 bits
```

[Python measurements](https://github.com/CircuitSage25/Error-Correction-Coding-Lab/blob/5d1bb0f7fc0f0d18c508d23e92867431e19a1271/results/measurements.csv) · [Python log](https://github.com/CircuitSage25/Error-Correction-Coding-Lab/blob/5d1bb0f7fc0f0d18c508d23e92867431e19a1271/results/summary.txt)

</details>

<a name="project-40"></a>

## 40 · [Information theory toolkit](https://github.com/CircuitSage25/Information-Theory-Toolkit)

[Tested revision](https://github.com/CircuitSage25/Information-Theory-Toolkit/tree/bf0405356c88e0503946953135d1000e82043706) · [Project checks](https://github.com/CircuitSage25/Information-Theory-Toolkit/actions/runs/53261337693)

### Simulation Results (Required)

A binary symmetric channel with crossover p has capacity 1 − H₂(p) bits per use. A Z channel with rows (1,0) and (½,½) has capacity log₂(1.25) at P(X=1) = 0.4. For bandwidth B in Hz, the ideal AWGN limit is B log₂(1 + SNR) bit/s using a linear power ratio.

![Entropy lower bounds and the binary symmetric channel capacity curve](evidence/40.png)

### Simulation Results (Observed)

#### MATLAB R2025b

The MATLAB decoder recovered all **60,000 symbols**. For the skewed source, the mean length was 1.44815 bits per symbol against an expected 1.45. Numerical capacity matched the binary symmetric channel formula at all 11 crossover probabilities.

![MATLAB Huffman lengths and capacity against empirical mutual information](evidence/matlab/40.png)

[MATLAB source](https://github.com/CircuitSage25/Information-Theory-Toolkit/blob/16e39ed79c0f2f490c898390102c1969a3c6984a/matlab/run_lab.m) · [MATLAB run](https://github.com/CircuitSage25/Information-Theory-Toolkit/actions/runs/53261112824) · [Measurements](https://github.com/CircuitSage25/Information-Theory-Toolkit/blob/bf0405356c88e0503946953135d1000e82043706/results/matlab/measurements.csv) · [Export checksums](https://github.com/CircuitSage25/Information-Theory-Toolkit/blob/bf0405356c88e0503946953135d1000e82043706/results/matlab/SHA256SUMS)

<details>
<summary>MATLAB execution log</summary>

```text
MATLAB R2025b / 25.2.0.3360999 (R2025b) Update 7
PASS Dyadic  H 1.750000, expected 1.750000, observed 1.757800 bits/symbol
PASS Skewed  H 1.319035, expected 1.450000, observed 1.448150 bits/symbol
PASS Uniform  H 2.000000, expected 2.000000, observed 2.000000 bits/symbol
PASS 60000 Huffman symbols decoded, 11 BSC capacity checks
PASS Z channel 0.321928 bits/use at P(X=1) 0.400000
PASS AWGN 1 MHz, 10 dB  3459431.619 bit/s
```

</details>

<details>
<summary>Independent Python simulation</summary>

The skewed source had entropy 1.3190 bits/symbol and a Huffman expectation of 1.45. The sampled mean was 1.44255. The dyadic source reached the entropy bound in expectation. Each BSC point uses 120,000 fair input bits. Gaussian channel rows report calculated limits only.

![Sampled Huffman lengths and mutual information from observed binary pairs](evidence/observed/40.png)

```text
PASS 60000 Huffman symbols round trip, 3 entropy bounds and Kraft sums
PASS 11 BSC capacities within 1e-10 bit/use, empirical information within 0.012 bit/use
PASS Z channel capacity 0.321928 bit/use, P(X=1) 0.400000
PASS 5 AWGN limits, 1 MHz at 10 dB gives 3459431.619 bit/s
```

[Python measurements](https://github.com/CircuitSage25/Information-Theory-Toolkit/blob/bf0405356c88e0503946953135d1000e82043706/results/measurements.csv) · [Python log](https://github.com/CircuitSage25/Information-Theory-Toolkit/blob/bf0405356c88e0503946953135d1000e82043706/results/summary.txt)

</details>
