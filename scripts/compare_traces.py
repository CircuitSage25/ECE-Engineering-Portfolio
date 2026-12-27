"""Compare RTL and protocol bench outputs at every recorded simulation timestamp.

Run after make verify in each project. Give the directory containing the five
repositories, or the Waveforms directory from the accompanying archive.
"""
from argparse import ArgumentParser
from pathlib import Path

# Skip only time before the first reset edge in clocked blocks. Times in ps.
DESIGNS = {
    "ALU32-RTL-Design": (0, "result carry overflow negative zero illegal"),
    "UART-Controller-RTL": (5000, "tx tx_ready rx_valid rx_data framing_error"),
    "SPI-I2C-Protocol-Controllers": (5000, "sda_low scl_low busy done nack timeout "
                                      "read_data cs_n sclk mosi miso master_rx slave_rx "
                                      "master_done slave_done"),
    "Asynchronous-FIFO-Design": (1000, "full wready empty rvalid rdata"),
    "AXI4-Lite-Controller": (5000, "awready wready arready bvalid bresp rvalid rresp rdata"),
}


def transitions(path, names, start):
    """Keep the settled bench value per signal and timestamp, including X/Z."""
    codes = {}
    values = {name: {} for name in names}
    tick = depth = 0
    with path.open() as stream:
        for line in stream:
            if line.startswith("$timescale"):
                if next(stream).strip() != "1ps":
                    raise ValueError(f"Expected a 1 ps Icarus trace in {path}")
            elif line.startswith("$scope "):
                depth += 1
            elif line.startswith("$upscope"):
                depth -= 1
            elif line.startswith("$var ") and depth == 1:
                _, _, width, code, name, *_ = line.split()
                if name in values:
                    codes[code] = (name, int(width))
            elif line.startswith("#"):
                tick = int(line[1:])
            elif line[0] in "b01xz":
                if line[0] == "b":
                    value, code = line[1:].split()
                else:
                    value, code = line[0], line[1:].strip()
                if code in codes:
                    name, width = codes[code]
                    pad = value[0] if value[0] in "xz" else "0"
                    values[name][max(start, tick)] = value.rjust(width, pad)
    result = {}
    for name, changes in values.items():
        if start not in changes or tick <= start:
            raise ValueError(f"Missing data for {path} {name}")
        events = []
        for time, value in changes.items():
            if not events or value != events[-1][1]:
                events.append((time, value))
        result[name] = events
    return tick, result


def compare(root):
    for project, (start, ports) in DESIGNS.items():
        folder = root / project
        if (folder / "build").is_dir():
            folder = folder / "build"
        names = ports.split()
        end, rtl = transitions(folder / "trace.vcd", names, start)
        stop, mapped = transitions(folder / "netlist.vcd", names, start)
        if end != stop:
            raise ValueError(f"{project} duration mismatch {end} vs {stop}")
        for name in names:
            if rtl[name] != mapped[name]:
                raise ValueError(f"{project} differs at output {name}")
        print(f"PASS {project} | {len(names)} outputs | {start}..{end} ps")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    compare(parser.parse_args().root)
