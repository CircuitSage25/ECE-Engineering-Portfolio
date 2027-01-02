# Toolchain

Use a Linux shell and Python 3.10 or later. On Debian or Ubuntu run

```sh
sudo apt-get update
sudo apt-get install git make g++ python3 iverilog verilator yosys gtkwave
iverilog -V
verilator --version
yosys -V
```

The local toolchain for the ten Verilog projects uses Debian 13, Icarus 12.0, Verilator 5.032 and Yosys 0.52. In each design repository run `make verify`. Inspect `build/trace.vcd` with GTKWave and compare the log with `results/`. See the individual README for optional screenshot dependencies.

For the five RTL and protocol projects, run `make verilog` inside a project with Icarus, Make and Python 3. The optional portfolio command `python3 scripts/verify_rtl.py` uses Git and network access to fetch each pinned project and replay its Verilog-2005 bench.

## SystemVerilog labs

For each [SystemVerilog lab](SYSTEMVERILOG_RESULTS.md), install GNU Make and g++. With Python 3.12 in the lab root, run

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
make verify
```

Run `python3 scripts/simulator.py --version` to confirm the compiler. The launcher selects the pinned Python wheel even if a different system Verilator is on PATH. The randomized lab also installs Z3. Use `make synth` with Yosys 0.52 for the hardware module only. The packet decoder requires sv2v 0.0.13 for synthesis and supports `make netlist` with Icarus Verilog 12.0.

## Design verification and CMOS

For the [four digital projects and inverter](VERIFICATION_AND_CMOS_RESULTS.md), run `make verify` from each project root. The digital labs use the same pinned Verilator wheel and run Yosys on the DUT. Install Icarus for the RAM and low-power comparisons and the UVM adder replay. The UVM Makefile fetches a specific UVM 2020.3.1 commit into the build directory. The inverter uses Python 3 and ngspice. Open its native plots with `ngspice -n -i spice/dc.cir` and `ngspice -n -i spice/view.cir`.

## Synthesis, physical design and processor verification

All five [labs](VLSI_AND_ARCHITECTURE_RESULTS.md) use Icarus 12.0 and Yosys 0.33. Run `make verify` and then `make evidence` for the annotated plot and native GTKWave view. See each README for installation commands.

- **Adders and timing** use the pinned Nangate45 typical Liberty library. The timing container provides OpenSTA 2.0.17.
- **SKY130** uses OpenLane 2023.11.03 with open_pdks revision `dd7771c384ed36b91a25e9f8b314355fc26561be`. With Docker running, use `make setup` and `make layout` to generate GDSII and layout reports.
- **Processors** use GNU RISC-V binutils to assemble RV32I programs. Python builds an independent trace for comparison with Icarus, Verilator 5.020 and the generic netlist.

## Architecture, FPGA and firmware

[Results and waveforms](ARCHITECTURE_AND_FPGA_RESULTS.md) · Run `make check` in each project. Use `make required` to draw the expected trace and `make wave` to inspect the simulation in GTKWave.

- The cache, predictor, AES and panel designs use Icarus Verilog, Verilator, Yosys and Python 3.12. The AES reference also uses OpenSSL.
- For the panel, `make route` uses nextpnr-ice40 and IceStorm for HX1K TQ144 placement, routing and packing. Replace the package pin example with verified board constraints before programming hardware.
- The embedded lab uses avr-gcc, avr-libc, a host C compiler and libsimavr. The harness loads an ATmega328P ELF and captures pin changes.

## Embedded systems and microcontrollers

[Embedded systems evidence](EMBEDDED_SYSTEMS_RESULTS.md) pairs the expected behavior with native GTKWave captures. The projects target Debian 13. Use the package list in each README and run `make check` from the corresponding repository.

- FreeRTOS-Kernel V11.2.0 uses the Linux GCC POSIX port. The captured events describe order without measuring elapsed task time.
- AVR GCC and ArduinoCore-avr 1.8.6 produce ATmega328P firmware. simavr supplies controlled inputs and records pin transitions. Wokwi CLI 0.29.1 checks the editable circuit files with `wokwi-cli lint --offline --warnings-as-errors .`.
- The assembly harness builds only the 8085 instruction forms used in the examples. An 8080 emulator executes the shared opcodes.
- SDCC 4.5.0 compiles the 8051 firmware. µCsim 0.8.15 records the port, timer reloads, RAM counters and serial output.

## Communication systems

[The observed plots](COMMUNICATION_SYSTEMS_RESULTS.md) come directly from MATLAB R2025b on GitHub Actions. Run the following commands from a project root with base MATLAB.

```matlab
addpath('matlab')
run_lab
```

The figure, CSV and log are written to `build/matlab/`. The published exports and checksums are in `results/matlab/`.

The independent Python experiments use Python 3.12, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. In each repository, activate a clean virtual environment, run `python -m pip install -r requirements.txt` and then `make check`. The tests execute the README examples. The simulation writes to `build/` and checks the published data under `results/`. The OFDM link adds `make crosscheck` using GNU Octave 9.4.0 locally.

For later phases consult the tools column in [the tracker](PROJECT_TRACKER.md). Check simulator feature support, device libraries and target boards before choosing versions. Separate generic synthesis from technology mapping, timing closure and board measurements.
