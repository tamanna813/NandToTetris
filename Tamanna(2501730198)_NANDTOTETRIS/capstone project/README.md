# Nand2Tetris Capstone – Make the Computer Draw a Box

Personalized parameter: **K = 75** (roll number ending 75).

## Contents
- `CPU.hdl` – Hack CPU
- `Memory.hdl` – RAM, Screen and Keyboard memory map
- `Computer.hdl` – CPU, Memory and ROM integration
- `assembler.py` – two-pass Hack assembler
- `Box.asm` – draws and erases a 64 × 20 pixel box

## Box geometry
- X = 75 pixels
- Width = 16 × ((75 mod 4) + 1) = 64 pixels
- Height = 20 rows
- First screen word = 4; starting bit offset = 11
- Five screen words are touched per row; row stride = 32 words

## Assemble
Run from this directory:
```bash
python assembler.py Box.asm
```
This creates `Box.hack`.

## Run in CPU Emulator
1. Open the Nand2Tetris CPU Emulator.
2. Load `Box.hack`.
3. Run the program.
4. Press a key in the emulator keyboard; the box should appear.
5. Release the key; the box should be cleared.

## HDL chips
The HDL files use standard built-in Nand2Tetris chips where applicable:
`ARegister`, `DRegister`, `ALU`, `PC`, `RAM16K`, `Screen`, `Keyboard`, and `ROM32K`.
Ensure these built-ins are available in the official Hardware Simulator.

## Testing
Use the official project test scripts:
- `CPU.tst`
- `Memory.tst`
- `ComputerAdd.tst`
- `ComputerMax.tst`
- `ComputerRect.tst`

Place the HDL files in the appropriate Nand2Tetris project folders and run each script in the Hardware Simulator. Compare the generated output with the corresponding `.cmp` file.
