#!/usr/bin/env python3
"""Two-pass assembler for the Hack computer (Nand2Tetris)."""
import sys
from pathlib import Path

DEST = {
    "": "000", "M": "001", "D": "010", "MD": "011",
    "A": "100", "AM": "101", "AD": "110", "AMD": "111"
}
JUMP = {
    "": "000", "JGT": "001", "JEQ": "010", "JGE": "011",
    "JLT": "100", "JNE": "101", "JLE": "110", "JMP": "111"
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
PREDEFINED = {
    "SP": 0, "LCL": 1, "ARG": 2, "THIS": 3, "THAT": 4,
    "SCREEN": 16384, "KBD": 24576
}
for i in range(16):
    PREDEFINED[f"R{i}"] = i

def clean_lines(path):
    result = []
    for line_no, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        line = raw.split("//", 1)[0].strip()
        if line:
            result.append((line_no, line.replace(" ", "").replace("\t", "")))
    return result

def assemble(source):
    symbols = dict(PREDEFINED)
    instructions = []
    duplicates = []

    # Pass 1: labels point to the next ROM instruction.
    rom = 0
    for line_no, line in source:
        if line.startswith("(") and line.endswith(")"):
            label = line[1:-1]
            if not label or not (label[0].isalpha() or label[0] in "_.$:"):
                raise ValueError(f"Line {line_no}: invalid label")
            if not all(c.isalnum() or c in "_.$:" for c in label):
                raise ValueError(f"Line {line_no}: invalid label")
            if label in symbols:
                duplicates.append((line_no, label))
            else:
                symbols[label] = rom
        else:
            instructions.append((line_no, line))
            rom += 1

    for line_no, label in duplicates:
        print(f"Warning: Line {line_no}: duplicate label '{label}'")

    # Pass 2: translate A- and C-instructions.
    next_variable = 16
    output = []
    for line_no, line in instructions:
        try:
            if line.startswith("@"):
                value = line[1:]
                if value.isdigit():
                    address = int(value)
                else:
                    if not value or not (value[0].isalpha() or value[0] in "_.$:"):
                        raise ValueError("invalid A-instruction")
                    if not all(c.isalnum() or c in "_.$:" for c in value):
                        raise ValueError("invalid symbol")
                    if value not in symbols:
                        symbols[value] = next_variable
                        next_variable += 1
                    address = symbols[value]
                if not 0 <= address <= 32767:
                    raise ValueError("A-instruction address out of range")
                output.append(f"{address:016b}")
            else:
                dest, rest = ("", line)
                if "=" in rest:
                    dest, rest = rest.split("=", 1)
                comp, jump = (rest.split(";", 1) + [""])[:2] if ";" in rest else (rest, "")
                if comp not in COMP:
                    raise ValueError(f"unknown comp field '{comp}'")
                if dest not in DEST:
                    raise ValueError(f"unknown dest field '{dest}'")
                if jump not in JUMP:
                    raise ValueError(f"unknown jump field '{jump}'")
                output.append("111" + COMP[comp] + DEST[dest] + JUMP[jump])
        except ValueError as exc:
            raise ValueError(f"Line {line_no}: {exc}") from exc
    return output, symbols

def main():
    if len(sys.argv) != 2:
        print("Usage: python assembler.py <file.asm>")
        raise SystemExit(1)
    asm_path = Path(sys.argv[1])
    if not asm_path.exists():
        print(f"Error: file not found: {asm_path}")
        raise SystemExit(1)
    try:
        machine, symbols = assemble(clean_lines(asm_path))
    except ValueError as exc:
        print(exc)
        raise SystemExit(1)
    out_path = asm_path.with_suffix(".hack")
    out_path.write_text("\n".join(machine) + "\n", encoding="utf-8")
    print(f"Assembly successful: {len(machine)} instructions -> {out_path}")
    # K=11, so the required extra feature is duplicate-label warnings.
    # Also save symbols for convenient debugging.
    with asm_path.with_name("symbols.txt").open("w", encoding="utf-8") as f:
        for name, address in sorted(symbols.items()):
            f.write(f"{name} {address}\n")

if __name__ == "__main__":
    main()
