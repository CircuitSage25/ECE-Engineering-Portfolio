# Embedded systems and microcontrollers

[Verification record](VERIFICATION.md) · [Project tracker](PROJECT_TRACKER.md) · [Toolchain](TOOLS_AND_SETUP.md)

Each lab includes a clean build, a reference check and a deliberately faulty copy that the test must reject. Run `make check` inside the linked repository. Open a fresh trace with `make wave` after installing GTKWave.

The Arduino diagrams are wiring views rendered from the project files with Wokwi Elements. Wokwi CLI checked the connections. simavr executed the firmware with controlled inputs. The scheduler and assembly traces use event indices. The two AVR traces and the 8051 trace use simulated time. No physical board measurements are claimed.

<a name="project-31"></a>

## 31 · FreeRTOS priority inheritance

[Source at `ee808d2`](https://github.com/CircuitSage25/FreeRTOS-Embedded-Projects/tree/ee808d2a96dd3fff9ce50c2cd031ba4819f1c888) · [Passing workflow](https://github.com/CircuitSage25/FreeRTOS-Embedded-Projects/actions/runs/53091759097) · [Test log](https://github.com/CircuitSage25/FreeRTOS-Embedded-Projects/blob/ee808d2a96dd3fff9ce50c2cd031ba4819f1c888/results/summary.txt) · [VCD](https://github.com/CircuitSage25/FreeRTOS-Embedded-Projects/blob/ee808d2a96dd3fff9ce50c2cd031ba4819f1c888/results/trace.vcd)

The POSIX port runs the FreeRTOS kernel. A binary semaphore allows the worker to run while the reader waits. With a mutex the owner inherits priority 3 and releases the resource first. The horizontal coordinate is an event index.

Each mailbox test attempts a second send with a different value. It confirms that a peek preserves the original message and that the drained queue accepts new data.

```text
PASS 40 kernel runs, 280 ordered task events, queue full and empty checks
PASS rejected distinct value, non-destructive peek, drain and queue reuse in every run
PASS binary semaphore: 64 intervening work units, owner priority 1
PASS mutex: 0 intervening work units, owner priority 1 -> 3 -> 1
DETECTED worker stops after 63 work units
```

### Simulation Results (Required)

The owner should inherit priority only while releasing the contended mutex. The chart places the two independent runs end to end.

![FreeRTOS priority inheritance expected behavior](evidence/31.png)

### Simulation Results (Observed)

The marker at event 9 shows task 1 releasing the mutex at effective priority 3 while the reader is waiting. The first run ends at event 6. The VCD encodes **one event per display nanosecond**. The x-axis represents ordering only.

![FreeRTOS priority inheritance in GTKWave](evidence/native/31.png)

**Next experiment** — Time contended locks on a Cortex-M board.

<a name="project-32"></a>

## 32 · Arduino sensor interface

[Source at `3f0173c`](https://github.com/CircuitSage25/Arduino-Sensor-Interfacing/tree/3f0173c3aabcd1c35ab669d31d5994163fc00dd9) · [Passing workflow](https://github.com/CircuitSage25/Arduino-Sensor-Interfacing/actions/runs/53091774677) · [Test log](https://github.com/CircuitSage25/Arduino-Sensor-Interfacing/blob/3f0173c3aabcd1c35ab669d31d5994163fc00dd9/results/summary.txt) · [VCD](https://github.com/CircuitSage25/Arduino-Sensor-Interfacing/blob/3f0173c3aabcd1c35ab669d31d5994163fc00dd9/results/trace.vcd)

An ATmega328P sketch reads a potentiometer model and an arm switch. The test fixture replaces the potentiometer with a sequence of calibrated millivolt inputs and checks the reported state against the output pins.

The screenshot shows 16 directed cases. The separate [2,048-reading sweep](https://github.com/CircuitSage25/Arduino-Sensor-Interfacing/blob/3f0173c3aabcd1c35ab669d31d5994163fc00dd9/results/sweep.csv) tests all 1,024 codes in both directions. The alarm sets at code 716 on the way up and clears at 613 on the way down.

```text
PASS Wokwi diagram, 5 parts, 9 wires and Uno pin assignments
PASS 16 ADC and UART frames, 4 out-of-range readings, 0 and 5000 mV rails
PASS both hysteresis directions, disarm, recovery and simulated GPIO pins
PASS 2048 sweep conversions, all 1024 ADC codes in each direction
PASS valid codes 52..971, rising alarm at 716, falling clear at 613
DETECTED alarm clears early at 3.2 V
```

### Arduino Uno wiring

![Arduino sensor interface wiring with Wokwi Elements](evidence/wiring/32.png)

[Editable diagram](https://github.com/CircuitSage25/Arduino-Sensor-Interfacing/blob/3f0173c3aabcd1c35ab669d31d5994163fc00dd9/diagram.json) · [Pin checks](https://github.com/CircuitSage25/Arduino-Sensor-Interfacing/blob/3f0173c3aabcd1c35ab669d31d5994163fc00dd9/tests/diagram.py) · [Wokwi Elements license](evidence/wiring/LICENSE.txt)

### Simulation Results (Required)

The same 3.2 V input should preserve an active alarm at sample 5 and allow disarming to clear it at sample 13. Zero and 5 V both indicate a fault.

![Arduino sensor interface expected behavior](evidence/32.png)

### Simulation Results (Observed)

At 57 ms the 3.2 V stimulus is inside the hysteresis band. D2 is high, the fault is clear and the alarm remains high. The time scale is simulated AVR time.

![Arduino sensor interface in GTKWave](evidence/native/32.png)

**Next experiment** — Characterize ADC error near each threshold.

<a name="project-33"></a>

## 33 · MPU6050 posture monitor

[Source at `17e7298`](https://github.com/CircuitSage25/IMU-Based-Posture-Monitoring/tree/17e7298e37ad2e6f7178661ba5737b5e6575ecb6) · [Passing workflow](https://github.com/CircuitSage25/IMU-Based-Posture-Monitoring/actions/runs/53091785496) · [Test log](https://github.com/CircuitSage25/IMU-Based-Posture-Monitoring/blob/17e7298e37ad2e6f7178661ba5737b5e6575ecb6/results/summary.txt) · [VCD](https://github.com/CircuitSage25/IMU-Based-Posture-Monitoring/blob/17e7298e37ad2e6f7178661ba5737b5e6575ecb6/results/trace.vcd)

The simulated MPU6050 supplies register data to the Arduino Wire library. The sketch rejects a bad identity, calibrates 16 samples and responds to ±30° holds. The 0.02° tolerance is relative to the filter calculation on synthetic inputs. It does not quantify wearable accuracy.

The screenshot shows the 73-report tilt test. The [39-report recovery test](https://github.com/CircuitSage25/IMU-Based-Posture-Monitoring/blob/17e7298e37ad2e6f7178661ba5737b5e6575ecb6/results/recovery.csv) checks two calibration restarts, sensor faults and a missing I²C acknowledgement. The first valid report after reconfiguration follows rejection of a long sampling interval.

```text
PASS Wokwi diagram, 6 parts, 11 wires and Uno pin assignments
PASS 2 identity reads, 3 configuration registers, 72 I2C bursts of 14 bytes
PASS 16 calibration samples, gyro pulse, +/-30 degree holds, filter error <0.02 deg
PASS 73 UART reports, 27 alert frames, ID retry, invalid acceleration and recovery
PASS 39 recovery reports, 2 calibration restarts and 3 invalid orientations or loads
PASS I2C address NACK, register reconfiguration, long-gap rejection and recovery
DETECTED incorrect gyroscope sensitivity
```

### Arduino Uno wiring

![MPU6050 posture monitor wiring with Wokwi Elements](evidence/wiring/33.png)

[Editable diagram](https://github.com/CircuitSage25/IMU-Based-Posture-Monitoring/blob/17e7298e37ad2e6f7178661ba5737b5e6575ecb6/diagram.json) · [Pin checks](https://github.com/CircuitSage25/IMU-Based-Posture-Monitoring/blob/17e7298e37ad2e6f7178661ba5737b5e6575ecb6/tests/diagram.py) · [Wokwi Elements license](evidence/wiring/LICENSE.txt)

### Simulation Results (Required)

Alerts should occupy report indices 24–39 and 56–66. A fault at index 67 should suppress the alert and clear readiness for one report.

![MPU6050 posture monitor expected behavior](evidence/33.png)

### Simulation Results (Observed)

The marker at 1.34 s lies inside the second alert. The short fault pulse near 1.52 s clears it. Times come from simavr. The angle tolerance describes numerical agreement with a synthetic fixture only.

![MPU6050 posture monitor in GTKWave](evidence/native/33.png)

**Next experiment** — Measure drift using a rotation fixture.

<a name="project-34"></a>

## 34 · 8085 assembly

[Source at `aec12e4`](https://github.com/CircuitSage25/8085-Assembly-Programming-Lab/tree/aec12e41f33cd711e4d2dfb4f948e052f0be5539) · [Passing workflow](https://github.com/CircuitSage25/8085-Assembly-Programming-Lab/actions/runs/53091796106) · [Test log](https://github.com/CircuitSage25/8085-Assembly-Programming-Lab/blob/aec12e41f33cd711e4d2dfb4f948e052f0be5539/results/summary.txt) · [VCD](https://github.com/CircuitSage25/8085-Assembly-Programming-Lab/blob/aec12e41f33cd711e4d2dfb4f948e052f0be5539/results/trace.vcd)

The harness assembles seven programs and executes the shared 8080/8085 subset on an 8080 model. The view shows FFH + 01H and 00H − 01H. Each horizontal step is one completed instruction. Device-specific timing and auxiliary carry remain outside the test.

A separate enumeration covers all 1,024 five-byte arrays over 00H, 7FH, 80H and FFH. It checks unsigned order, duplicate preservation and the exact number of writes from adjacent swaps.

```text
PASS 327680 ALU cases, accumulator, store, carry/borrow, zero, sign and parity
PASS 1024 copies and 1024 sorts, every length 0..255, bounded memory accesses
PASS 1024 additional five-byte sorts over 00, 7F, 80 and FF, exact swap counts
DETECTED SUB substituted for ADD
```

### Simulation Results (Required)

The addition FFH + 01H sets carry and zero. The subtraction 00H − 01H sets borrow and sign. Both results have even parity.

![8085 assembly expected behavior](evidence/34.png)

### Simulation Results (Observed)

The trace contains two fresh runs. At instruction index 9, A is FFH and carry is high after subtraction. Each VCD nanosecond represents **one completed instruction**. The horizontal scale encodes order only.

![8085 assembly in GTKWave](evidence/native/34.png)

**Next experiment** — Compare register dumps with an 8085 trainer.

<a name="project-35"></a>

## 35 · 8051 peripherals

[Source at `b82ab02`](https://github.com/CircuitSage25/8051-Microcontroller-Lab/tree/b82ab02be5bfab322fa3860bf6b7f597de0fdb76) · [Passing workflow](https://github.com/CircuitSage25/8051-Microcontroller-Lab/actions/runs/53091806314) · [Test log](https://github.com/CircuitSage25/8051-Microcontroller-Lab/blob/b82ab02be5bfab322fa3860bf6b7f597de0fdb76/results/summary.txt) · [VCD](https://github.com/CircuitSage25/8051-Microcontroller-Lab/blob/b82ab02be5bfab322fa3860bf6b7f597de0fdb76/results/trace.vcd)

Timer 0 supplies the interrupt and Timer 1 sets the UART baud rate. The nominal overflow period is 249.566 µs. The measured mean spacing of counter writes inside the ISR was 250.637 µs. The UART produced the expected message including CR and LF.

Five register checks confirm the UART configuration, baud multiplier, timer modes, interrupt enables and timer shutdown.

```text
PASS 80 Timer0 interrupts, 20 divided GPIO transitions and final P1=00
PASS TH0=1A, nominal interval 249.566 us, ISR spacing within 2 machine cycles
PASS TMOD=22, UART mode 1, SMOD=0, interrupts enabled and both timers stopped
PASS TH1=FD, 9600 baud, all 9 UART bytes and 8 inter-byte gaps
DETECTED Timer 0 reload changed by one count
```

### Simulation Results (Required)

The marker changes once per interrupt. Four interrupts produce one transition of the divided signal. Both return low at interrupt 80.

![8051 peripherals expected behavior](evidence/35.png)

### Simulation Results (Observed)

At 11 ms the tick counter is 40 and the byte counter is 9. The mean spacing between interrupt counter writes was 250.637 µs. Individual gaps ranged from 249.566 to 251.736 µs. The test allows two machine cycles around the nominal period because the timestamp is taken inside the ISR.

![8051 peripherals in GTKWave](evidence/native/35.png)

**Next experiment** — Measure P1 and TXD jitter on hardware.
