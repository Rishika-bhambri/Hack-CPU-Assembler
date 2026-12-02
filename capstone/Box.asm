// Capstone Project - K = 11
// Box: starts at screen row 11, height 20 rows, width 64 pixels (4 words).
// Hold any key: black box. Release key: box disappears.

(LOOP)
    @KBD
    D=M
    @BLACK
    D;JGT
    @COLOR
    M=0
    @FILL
    0;JMP

(BLACK)
    @COLOR
    M=-1

(FILL)
    // SCREEN + 32*11 = 16384 + 352 = 16736
    @16736
    D=A
    @PTR
    M=D

    @20
    D=A
    @ROWS
    M=D

(ROW)
    @4
    D=A
    @COLS
    M=D

(COL)
    @COLOR
    D=M
    @PTR
    A=M
    M=D

    @PTR
    M=M+1

    @COLS
    MD=M-1
    @COL
    D;JGT

    // Skip remaining 28 words to the beginning of the next screen row.
    @28
    D=A
    @PTR
    M=D+M

    @ROWS
    MD=M-1
    @ROW
    D;JGT

    @LOOP
    0;JMP
