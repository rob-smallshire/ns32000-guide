# A first program

This page writes a small program, assembles it, and runs it on an Acorn 32016 second processor, real or emulated. The instructions are the same on any NS32000. How a program talks to the world isn't: that part belongs to the machine.

## The program

It prints the sum of the numbers from 1 to 10:

```
OS_WRCH: .equ   1               ; Pandora's system calls
OS_NEWL: .equ   4
OS_EXIT: .equ   17

        .org    H'1000          ; where it is loaded
        .entry  start

start:  MOVQD   0, R0           ; the sum
        ADDR    @10, R1         ; count from 10 down to 1
next:   ADDD    R1, R0
        ACBD    -1, R1, next

        BSR     print
        SVC                     ; a new line
        .byte   OS_NEWL
        SVC                     ; back to the operating system
        .byte   OS_EXIT

; Print the number in R0 in decimal. Uses R0, R1 and R2.
print:  MOVQD   0, R2           ; how many digits
digit:  MOVD    R0, R1
        REMD    10, R1          ; the last digit
        MOVD    R1, TOS         ; keep it: they come out in the wrong order
        ADDQD   1, R2
        QUOD    10, R0
        CMPQD   0, R0
        BNE     digit
show:   MOVD    TOS, R1         ; now in the right order
        ADDB    '0', R1
        SVC
        .byte   OS_WRCH
        ACBD    -1, R2, show
        RET     0
```

## What to notice

**Lengths are explicit.** {insn}`ADDi` is a family. `ADDD` adds double words, of 32 bits, `ADDW` words of 16, and `ADDB` bytes.

**The destination is written last.** `ADDD R1, R0` adds R1 *to R0*.

**A constant is just a number.** `MOVQD 0, R0` has a constant, and `@10` would be the memory at address 10. {insn}`ADDR` takes the address instead of the contents, so `ADDR @10, R1` is a short way to put 10 in R1.

**Hexadecimal is `H'1000`.** National's notation has a letter and a quote.

**Loops close with one instruction.** {insn}`ACBi` adds −1 to R1 and branches unless it has become zero.

**The stack is a place like any other.** `TOS` as a destination pushes, and as a source pops.

**The stack must be as it was** when {insn}`RET` runs. The second loop pops as many digits as the first pushed.

**`SVC` calls the operating system.** On this machine, the byte that follows says what to do, and R1 has the character. Other systems have their own conventions.

## Assembling it

The guide uses [panasm](../software/index.md), our assembler. It needs Python 3.12 or later, and installs with [uv](https://docs.astral.sh/uv/) or `pip`:

```sh
uv tool install panasm
panasm asm sum.s --disc sum.adl --boot -l sum.lst
```

That writes the program, a disc image that starts it, and a listing with the bytes:

```text
001000  5F 00                        MOVQD   0, R0           ; the sum
001002  67 A8 0A                     ADDR    @10, R1         ; count from 10 down to 1
001005  03 08                next:   ADDD    R1, R0
001007  CF 0F 7E                     ACBD    -1, R1, next
```

You can check these against the [map of the first byte](../encoding/first-byte.md). `5F` is `MOVQD`.

## Running it

In the B-Em emulator, choose a BBC Master with a 32016 second processor, put `sum.adl` in the drive, and hold SHIFT while pressing BREAK. It prints 55.

On a real machine, write the image to an ADFS disc, or give it to a floppy emulator.

## When it goes wrong

- **Nothing happens, or the machine stops.** Is the last instruction a call to `OS_EXIT`? A processor doesn't stop at the end of a program. It runs whatever follows.
- **A message about a trap.** The program divided by zero, or ran into data. [Traps and interrupts](../architecture/traps.md) lists the causes.
- **The wrong answer.** Look first at the order of the operands. `SUBD R1, R0` is R0 − R1.

## Where next

[Registers](../architecture/registers.md), [Addressing modes](../addressing-modes/index.md), [Comparing, branching and looping](branches.md), [Procedures and stack frames](procedures.md)
