#!/usr/bin/env python3
"""Two-pass assembler for the Nand2Tetris Hack Assembly language."""
import argparse
import re
import sys
from pathlib import Path

PREDEFINED = {
    "SP": 0, "LCL": 1, "ARG": 2, "THIS": 3, "THAT": 4,
    "SCREEN": 16384, "KBD": 24576,
}
PREDEFINED.update({f"R{i}": i for i in range(16)})

DEST = {
    "": "000", "M": "001", "D": "010", "MD": "011",
    "A": "100", "AM": "101", "AD": "110", "AMD": "111",
}
JUMP = {
    "": "000", "JGT": "001", "JEQ": "010", "JGE": "011",
    "JLT": "100", "JNE": "101", "JLE": "110", "JMP": "111",
}
COMP = {
    "0": "0101010", "1": "0111111", "-1": "0111010",
    "D": "0001100", "A": "0110000", "M": "1110000",
    "!D": "0001101", "!A": "0110001", "!M": "1110001",
    "-D": "0001111", "-A": "0110011", "-M": "1110011",
    "D+1": "0011111", "A+1": "0110111", "M+1": "1110111",
    "D-1": "0001110", "A-1": "0110010", "M-1": "1110010",
    "D+A": "0000010", "D+M": "1000010",
    "D-A": "0010011", "D-M": "1010011",
    "A-D": "0000111", "M-D": "1000111",
    "D&A": "0000000", "D&M": "1000000",
    "D|A": "0010101", "D|M": "1010101",
}
SYMBOL_RE = re.compile(r"^[A-Za-z_.$:][A-Za-z0-9_.$:]*$")

def clean_lines(path):
    lines = []
    for line_no, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        line = raw.split("//", 1)[0]
        line = re.sub(r"\s+", "", line)
        if line:
            lines.append((line_no, line))
    return lines

def first_pass(lines):
    symbols = dict(PREDEFINED)
    rom = 0
    for line_no, line in lines:
        if line.startswith("(") and line.endswith(")"):
            label = line[1:-1]
            if not SYMBOL_RE.fullmatch(label):
                raise ValueError(f"line {line_no}: invalid label {label!r}")
            if label in symbols:
                raise ValueError(f"line {line_no}: duplicate or predefined symbol {label!r}")
            if rom > 32767:
                raise ValueError(f"line {line_no}: label address exceeds ROM")
            symbols[label] = rom
        else:
            rom += 1
            if rom > 32768:
                raise ValueError(f"line {line_no}: program exceeds 32K ROM")
    return symbols

def assemble(lines, symbols):
    output = []
    next_variable = 16
    for line_no, line in lines:
        if line.startswith("(") and line.endswith(")"):
            continue
        if line.startswith("@"):
            symbol = line[1:]
            if not symbol:
                raise ValueError(f"line {line_no}: empty A-instruction")
            if symbol.isdigit():
                address = int(symbol)
            else:
                if not SYMBOL_RE.fullmatch(symbol):
                    raise ValueError(f"line {line_no}: invalid symbol {symbol!r}")
                if symbol not in symbols:
                    if next_variable > 16383:
                        raise ValueError(f"line {line_no}: no RAM addresses left for variables")
                    symbols[symbol] = next_variable
                    next_variable += 1
                address = symbols[symbol]
            if not 0 <= address <= 32767:
                raise ValueError(f"line {line_no}: A-instruction value out of range: {address}")
            output.append(f"{address:016b}")
            continue

        dest, comp, jump = "", line, ""
        if "=" in line:
            if line.count("=") != 1:
                raise ValueError(f"line {line_no}: malformed C-instruction")
            dest, comp = line.split("=", 1)
        if ";" in comp:
            if comp.count(";") != 1:
                raise ValueError(f"line {line_no}: malformed C-instruction")
            comp, jump = comp.split(";", 1)
        if dest not in DEST:
            raise ValueError(f"line {line_no}: invalid dest mnemonic {dest!r}")
        if comp not in COMP:
            raise ValueError(f"line {line_no}: invalid comp mnemonic {comp!r}")
        if jump not in JUMP:
            raise ValueError(f"line {line_no}: invalid jump mnemonic {jump!r}")
        output.append("111" + COMP[comp] + DEST[dest] + JUMP[jump])
    return output

def main():
    parser = argparse.ArgumentParser(description="Assemble Hack .asm files into .hack machine code.")
    parser.add_argument("input", type=Path, help="input .asm file")
    parser.add_argument("-o", "--output", type=Path, help="output .hack file (default: same basename)")
    args = parser.parse_args()
    if not args.input.is_file():
        parser.error(f"input file not found: {args.input}")
    out_path = args.output or args.input.with_suffix(".hack")
    try:
        lines = clean_lines(args.input)
        symbols = first_pass(lines)
        machine = assemble(lines, symbols)
        out_path.write_text("\n".join(machine) + ("\n" if machine else ""), encoding="ascii")
    except (OSError, ValueError) as exc:
        print(f"assembler: error: {exc}", file=sys.stderr)
        return 1
    print(out_path)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
