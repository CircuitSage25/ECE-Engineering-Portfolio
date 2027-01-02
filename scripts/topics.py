"""Review repository topics with python scripts/topics.py, then pass --apply.

Requires Python 3.9+ and GitHub CLI authenticated as CircuitSage25. Existing
topics are preserved. The script never reads or prints the access token.
"""
import argparse
import json
import re
import subprocess
import sys

OWNER = "CircuitSage25"
TOPICS = {
    "CircuitSage25":
        "ece verilog systemverilog rtl-design vlsi design-verification riscv asic",
    "ECE-Engineering-Portfolio":
        "ece engineering-portfolio vlsi rtl-design verilog systemverilog design-verification computer-architecture physical-design cmos",
    "Verilog-Digital-Logic-Library":
        "verilog iverilog yosys rtl-design digital-logic multiplexer combinational-logic",
    "Verilog-Arithmetic-Circuits":
        "verilog iverilog yosys rtl-design arithmetic-circuits carry-lookahead-adder",
    "HDLBits-Verilog-Solutions":
        "verilog iverilog yosys rtl-design hdlbits digital-design",
    "Verilog-Sequential-Circuits":
        "verilog iverilog yosys rtl-design sequential-logic shift-register flip-flop",
    "FSM-Design-Collection":
        "verilog iverilog yosys rtl-design finite-state-machine moore-machine mealy-machine",
    "ALU32-RTL-Design":
        "verilog rtl-design systemverilog design-verification iverilog verilator yosys alu computer-architecture arithmetic-circuits",
    "UART-Controller-RTL":
        "verilog rtl-design systemverilog design-verification iverilog verilator yosys uart serial-communication baud-rate",
    "SPI-I2C-Protocol-Controllers":
        "verilog rtl-design systemverilog design-verification iverilog verilator yosys spi i2c serial-communication",
    "Asynchronous-FIFO-Design":
        "verilog rtl-design systemverilog design-verification iverilog verilator yosys asynchronous-fifo clock-domain-crossing gray-code",
    "AXI4-Lite-Controller":
        "verilog rtl-design systemverilog design-verification iverilog verilator yosys axi4-lite amba memory-mapped-io",
    "SystemVerilog-Fundamentals":
        "systemverilog design-verification verilator rtl-design digital-design interfaces data-types packet-decoder",
    "SystemVerilog-OOP-Lab":
        "systemverilog design-verification verilator oop polymorphism testbench scoreboard register-bank",
    "SystemVerilog-Assertions":
        "systemverilog design-verification verilator sva assertions protocol-verification ready-valid",
    "Constrained-Random-Verification":
        "systemverilog design-verification verilator constrained-random alu testbench randomization z3",
    "Functional-Coverage-Lab":
        "systemverilog design-verification verilator functional-coverage fifo covergroups cross-coverage",
    "Dual-Port-RAM-Verification":
        "systemverilog verilog dual-port-ram memory-design design-verification scoreboard functional-coverage verilator yosys",
    "UVM-Verification-Lab":
        "uvm systemverilog design-verification verification-methodology scoreboard functional-coverage verilator",
    "AXI4-Lite-Protocol-Verification":
        "axi4-lite amba systemverilog protocol-verification assertions backpressure verilator rtl-design",
    "CMOS-Circuit-Simulation":
        "cmos ngspice spice circuit-simulation mosfet inverter noise-margin analog-electronics",
    "Low-Power-RTL-Design":
        "verilog low-power-vlsi rtl-design operand-isolation switching-activity yosys iverilog verilator",
    "RTL-Synthesis-Laboratory":
        "verilog yosys logic-synthesis rtl-design vlsi technology-mapping parallel-prefix-adder iverilog",
    "RTL-to-GDSII-OpenLane":
        "asic physical-design openlane openroad sky130 gdsii rtl-to-gdsii verilog vlsi drc lvs",
    "Static-Timing-Analysis-Lab":
        "verilog static-timing-analysis opensta timing-analysis liberty yosys sdc vlsi asic",
    "RISC-V-Single-Cycle-Processor":
        "verilog riscv rv32i single-cycle-processor cpu-design computer-architecture rtl-design iverilog verilator yosys",
    "RISC-V-Pipelined-Processor":
        "verilog riscv rv32i pipelining data-forwarding hazard-detection computer-architecture cpu-design rtl-design verilator",
    "Cache-Memory-Simulator":
        "verilog computer-architecture cache-memory cache-simulator lru fifo set-associative iverilog verilator yosys",
    "Branch-Prediction-Architecture":
        "verilog computer-architecture branch-prediction gshare cpu-design systemverilog iverilog verilator yosys",
    "AES128-Hardware-Accelerator":
        "verilog aes128 aes hardware-accelerator rtl-design encryption nist systemverilog openssl yosys",
    "FPGA-Digital-System-Design":
        "fpga verilog ice40 pwm seven-segment-display debouncing yosys nextpnr digital-design",
    "Embedded-C-Programming-Lab":
        "embedded-c atmega328p avr avr-gcc simavr interrupts gpio timers microcontroller",
    "FreeRTOS-Embedded-Projects":
        "freertos rtos embedded-c task-scheduling priority-inheritance mutex semaphore queues embedded-systems",
    "Arduino-Sensor-Interfacing":
        "arduino arduino-uno atmega328p avr adc uart sensor-interfacing hysteresis simavr",
    "IMU-Based-Posture-Monitoring":
        "mpu6050 arduino imu i2c sensor-fusion complementary-filter accelerometer gyroscope simavr",
    "8085-Assembly-Programming-Lab":
        "8085 assembly-language microprocessor computer-architecture instruction-set emulation",
    "8051-Microcontroller-Lab":
        "8051 mcs51 microcontroller embedded-c sdcc ucsim timers interrupts uart gpio",
    "Analog-Communication-Lab":
        "analog-communication amplitude-modulation frequency-modulation phase-modulation demodulation spectrum-analysis scipy python",
    "Digital-Modulation-Simulator":
        "digital-communications modulation bpsk qpsk qam awgn bit-error-rate constellation-diagram python",
    "OFDM-Communication-System":
        "ofdm digital-communications fft ifft cyclic-prefix multipath equalization awgn bit-error-rate python",
    "Error-Correction-Coding-Lab":
        "error-correction channel-coding hamming-code crc convolutional-codes viterbi-algorithm digital-communications python",
    "Information-Theory-Toolkit":
        "information-theory entropy huffman-coding source-coding mutual-information channel-capacity python",
}


def api(path, payload=None):
    command = ["gh", "api", "--hostname", "github.com", path]
    if payload is not None:
        command += ["--method", "PUT", "--input", "-"]
    output = subprocess.check_output(
        command, text=True, input=json.dumps(payload) if payload is not None else None
    )
    return json.loads(output)


def merged(existing, wanted):
    names = sorted(set(existing).union(wanted.split()))
    if len(names) > 20:
        raise ValueError("More than 20 topics. No existing topics will be removed.")
    if any(not re.fullmatch("[a-z0-9][a-z0-9-]{0,49}", t) for t in names):
        raise ValueError("Invalid topic")
    return names


def sync(apply=False, request=api):
    if apply and request("user")["login"] != OWNER:
        raise SystemExit("Select the CircuitSage25 account in GitHub CLI before applying.")
    changed = 0
    for repo, wanted in TOPICS.items():
        path = f"repos/{OWNER}/{repo}/topics"
        before = request(path)["names"]
        names = merged(before, wanted)
        missing = sorted(set(names) - set(before))
        print(repo, "add" if missing else "OK", " ".join(missing), flush=True)
        if missing:
            if apply:
                request(path, {"names": names})
                if set(request(path)["names"]) != set(names):
                    raise RuntimeError(f"Could not verify topics for {repo}")
            changed += 1
    print(f"{len(TOPICS)} repositories checked, {changed} "
          + ("updated and verified." if apply else "would change. Dry run only."))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="add and verify missing topics")
    args = parser.parse_args()
    try:
        sync(args.apply)
    except FileNotFoundError:
        sys.exit("Install GitHub CLI and sign in with gh auth login.")
    except subprocess.CalledProcessError:
        sys.exit("GitHub CLI request failed. Check account access and retry. Existing topics are preserved.")
