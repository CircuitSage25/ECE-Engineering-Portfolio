# Communication systems

[Verification record](VERIFICATION.md) · [Setup](TOOLS_AND_SETUP.md#communication-systems) · [Project tracker](PROJECT_TRACKER.md)

The reference model in each comparison is derived from the signal or channel equations. The observed plots come from software simulations. Each CSV lists the raw values behind the comparison. The random seed is 2026. All measurements refer to the linked revisions.

To reproduce a result, install that repository's Python requirements and run `make check`. The OFDM project also supports `make crosscheck` with GNU Octave.

<a name="project-36"></a>

## 36 · [Analog communication lab](https://github.com/CircuitSage25/Analog-Communication-Lab)

[Tested source](https://github.com/CircuitSage25/Analog-Communication-Lab/tree/4c2fd7c467f8f36548c53b33c0f0a456454ca05c) · [Measurements](https://github.com/CircuitSage25/Analog-Communication-Lab/blob/4c2fd7c467f8f36548c53b33c0f0a456454ca05c/results/measurements.csv) · [Passing workflow](https://github.com/CircuitSage25/Analog-Communication-Lab/actions/runs/53255326033)

### Simulation Results (Required)

The AM carrier has amplitude one with two sidebands of amplitude 0.35. FM and PM magnitudes follow |Jₖ(β)|, where Jₖ is the Bessel function of the first kind. Summing predicted line powers symmetrically about the carrier gives 99% widths of 2, 8 and 4 kHz respectively. The simulation checks this width independently using all real FFT bins.

![AM, FM and PM line predictions](evidence/36.png)

### Simulation Results (Observed)

At the default tone, the largest recovery RMSE was about 8.1 × 10⁻¹³. Each row of the plot pairs two cycles of recovered message with the measured single-sided spectrum. FM spreads the most power away from the carrier at these settings.

![Passband records, recovered messages and measured spectra](evidence/observed/36.png)

```text
PASS AM index 0.7, 99% width 2000 Hz, 17 spectral lines checked
PASS FM index 3, 99% width 8000 Hz, 17 spectral lines checked
PASS PM index 1.5, 99% width 4000 Hz, 17 spectral lines checked
PASS All recovery RMSEs below 1e-6 and peak line errors below 1e-7
```

<a name="project-37"></a>

## 37 · [Digital modulation simulator](https://github.com/CircuitSage25/Digital-Modulation-Simulator)

[Tested source](https://github.com/CircuitSage25/Digital-Modulation-Simulator/tree/16a82f4610c6577f44ccebca41df0c3401b2ddfe) · [Measurements](https://github.com/CircuitSage25/Digital-Modulation-Simulator/blob/16a82f4610c6577f44ccebca41df0c3401b2ddfe/results/measurements.csv) · [Passing workflow](https://github.com/CircuitSage25/Digital-Modulation-Simulator/actions/runs/53255340069)

### Simulation Results (Required)

The five schemes give three distinct theoretical curves. The sweep uses Eᵦ/N₀ from −2 to 8 dB in 2 dB steps. At 6 dB the predicted BPSK and QPSK BER is about 0.00239.

![Analytical bit error probability against energy per bit](evidence/37.png)

### Simulation Results (Observed)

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

<a name="project-38"></a>

## 38 · [OFDM link](https://github.com/CircuitSage25/OFDM-Communication-System)

[Tested source](https://github.com/CircuitSage25/OFDM-Communication-System/tree/b82b0c5826d8f537b5596b02b28c5d5dee01dc95) · [Measurements](https://github.com/CircuitSage25/OFDM-Communication-System/blob/b82b0c5826d8f537b5596b02b28c5d5dee01dc95/results/measurements.csv) · [Passing workflow](https://github.com/CircuitSage25/OFDM-Communication-System/actions/runs/53255349918)

### Simulation Results (Required)

When the prefix covers the eight-sample echo, the expected BER is the average of Q(√(Eₛ/N₀) · |H[k]|) across carriers. The reference evaluates the channel polynomial directly. For shorter prefixes, the mean squared error before equalization is 2|h[8]|² max(8 − CP, 0)/64. The CSV leaves BER theory blank where the circular model fails.

![Predicted mismatch by prefix length and theoretical BER](evidence/38.png)

### Simulation Results (Observed)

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

<a name="project-39"></a>

## 39 · [Error correction and detection lab](https://github.com/CircuitSage25/Error-Correction-Coding-Lab)

[Tested source](https://github.com/CircuitSage25/Error-Correction-Coding-Lab/tree/e9d2ff0ac2095a23cfe98448be986b98c0d6e0e0) · [Measurements](https://github.com/CircuitSage25/Error-Correction-Coding-Lab/blob/e9d2ff0ac2095a23cfe98448be986b98c0d6e0e0/results/measurements.csv) · [Passing workflow](https://github.com/CircuitSage25/Error-Correction-Coding-Lab/actions/runs/53255360208)

### Simulation Results (Required)

The uncoded BER equals the flip probability p. The Hamming reference sums radius-one decoding regions around codewords of weights 0, 3, 4 and 7 with multiplicities 1, 7, 7 and 1. A degree-eight CRC detects every nonzero burst of span up to eight bits. The right panel counts every placement and interior bit pattern in the 80-bit frame.

![Predicted uncoded and Hamming BER with guaranteed CRC burst counts](evidence/39.png)

### Simulation Results (Observed)

At p = 0.04, hard-decision Viterbi decoding reduced 1,652 raw errors to 161 in equal-length payload trials. At p = 0.16 it produced 8,052 errors versus 6,409 uncoded. Coding can hurt in this regime. The nine-bit error mask 0x107 is the generator itself, so it passes the CRC check despite changing the frame.

![Payload errors after decoding and enumerated burst detections](evidence/observed/39.png)

```text
PASS 112 of 112 single-bit Hamming errors corrected
PASS CRC-8 check F4, 9471 bursts of spans 1..8 detected, 9-bit counterexample confirmed
PASS 8 BSC points within bounds for uncoded and Hamming BER
PASS At p=0.04, uncoded 1652, Hamming 501, Viterbi 161 errors in 40000 bits
```
