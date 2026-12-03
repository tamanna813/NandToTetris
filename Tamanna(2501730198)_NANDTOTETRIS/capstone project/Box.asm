// Corrected Nand2Tetris program for roll number 2501730298.
// K = 98. Draws a 48 x 20 black rectangle at (98, 20) while a key is held.
// Screen is 512 x 256; each row contains 32 16-bit words.
// x=98 starts 2 pixels into word 6: 14 pixels, 16, 16, then 2 pixels.

(LOOP)
    @KBD
    D=M
    @DRAW
    D;JGT
    @ERASE
    0;JMP

(DRAW)
    // First screen word: SCREEN + 20*32 + floor(98/16) = 17030.
    @17030
    D=A
    @R12
    M=D
    @20
    D=A
    @R14
    M=D

(DRAW_ROW)
    @R12
    D=M
    @R13
    M=D

    // First word: pixels 98..111 (14 pixels), bits 13..0 = 0x3FFF.
    @16383
    D=A
    @R13
    A=M
    M=D

    // Second word: 16 pixels.
    @R13
    M=M+1
    @R13
    A=M
    M=-1

    // Third word: 16 pixels.
    @R13
    M=M+1
    @R13
    A=M
    M=-1

    // Fourth word: pixels 144..145 (2 pixels), bits 15..14 = 0xC000.
    @R13
    M=M+1
    @16384
    D=-A
    @R13
    A=M
    M=D

    // Advance to the same word on the next screen row.
    @32
    D=A
    @R12
    M=D+M
    @R14
    M=M-1
    D=M
    @DRAW_ROW
    D;JGT
    @LOOP
    0;JMP

(ERASE)
    @17030
    D=A
    @R12
    M=D
    @20
    D=A
    @R14
    M=D

(ERASE_ROW)
    @R12
    D=M
    @R13
    M=D

    // Clear all four words occupied by the rectangle on this row.
    @R13
    A=M
    M=0

    @R13
    M=M+1
    @R13
    A=M
    M=0

    @R13
    M=M+1
    @R13
    A=M
    M=0

    @R13
    M=M+1
    @R13
    A=M
    M=0

    @32
    D=A
    @R12
    M=D+M
    @R14
    M=M-1
    D=M
    @ERASE_ROW
    D;JGT
    @LOOP
    0;JMP