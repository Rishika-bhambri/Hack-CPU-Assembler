# Capstone Project Report – Make the Computer Draw a Box

**Name:** __________________________  
**Roll Number:** 2501730311  
**Personal Number (K):** 11  
**Course:** Nand to Tetris – I (ETCCNT301)  
**University:** K.R. Mangalam University  

## 1. Objective
The objective of this project is to make the Hack computer display a black rectangular box while a key is pressed and clear the box when the key is released.

## 2. Personalized box dimensions
For roll number 2501730311, the last two digits are K = 11.
- Starting row = 11
- Height = 20 rows
- Width = 16 × ((11 mod 4) + 1) = 64 pixels
- Width in screen words = 64 / 16 = 4 words
- Starting screen address = SCREEN + 32 × 11 = 16736

## 3. Part A – Computer construction
The CPU, Memory and Computer chips were assembled using the previously developed lab chips. The official tests required by the assignment are CPU.tst, Memory.tst, ComputerAdd.tst, ComputerMax.tst and ComputerRect.tst.

**Insert your actual test screenshots here.** Mention any built-in chips used in place of non-working lab chips.

## 4. Part B – Python assembler
The Python assembler uses two passes. In the first pass, it removes comments and blank lines and records labels with their ROM addresses. In the second pass, it converts A-instructions and C-instructions into 16-bit binary machine instructions. New variables are assigned RAM addresses starting from 16.

Since K mod 3 = 2, the required extra feature is a warning when a label is declared more than once. The assembler prints the duplicate label and its source line number.

## 5. Part C – Box program
The Box.asm program checks the keyboard memory-mapped address. If a key is pressed, it writes -1 to four consecutive screen words on each of 20 rows. If no key is pressed, it writes 0 to the same area. It advances to the next screen row after each group of four words. The program repeats continuously.

**Insert your actual CPU Emulator screenshot showing the box here.**

![CPU Emulator screenshot showing the Box program](./screenshot.jpg)

## 6. Mistake fixed
During development, one possible source of error was calculating the screen address incorrectly. A screen row contains 32 words, not 32 pixels. Therefore, row 11 begins at SCREEN + (32 × 11) = 16736. Using the correct row stride ensures that the box is drawn on the intended rows.

## 7. Conclusion
The project demonstrates how the Hack computer reads keyboard input, writes to memory-mapped screen memory, and executes a program assembled into 16-bit machine code.
