// Capstone: Make the Computer Draw a Box
// K = 75; X = 75; width = 64; height = 20.
// Each row starts at SCREEN + 4 (word 4, pixel offset 11).
// Five screen words cover 64 pixels: 5 + 16 + 16 + 16 + 11.
// The first mask is 0xF800 (-2048); final mask is 0x07FF (2047).

(LOOP)
    @KBD
    D=M
    @DRAW
    D;JGT
    @ERASE
    0;JMP

(DRAW)
    @SCREEN
    D=A
    @4
    D=D+A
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

    // First five pixels in word 4: bits 11 through 15.
    @2047
    D=A
    D=!D
    @R13
    A=M
    M=D

    @R13
    M=M+1
    @R13
    A=M
    M=-1

    @R13
    M=M+1
    @R13
    A=M
    M=-1

    @R13
    M=M+1
    @R13
    A=M
    M=-1

    @R13
    M=M+1
    @2047
    D=A
    @R13
    A=M
    M=D

    // Next row is 32 screen words away.
    @32
    D=A
    @R12
    M=D+M
    @R14
    M=M-1
    @DRAW_ROW
    D;JGT
    @LOOP
    0;JMP

(ERASE)
    @SCREEN
    D=A
    @4
    D=D+A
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
    @ERASE_ROW
    D;JGT
    @LOOP
    0;JMP
