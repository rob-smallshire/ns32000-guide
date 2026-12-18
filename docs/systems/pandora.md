# Pandora and Panos

**Pandora** is the 4 KB ROM of Acorn's 32016 machines. It starts the machine, passes requests to the host over the [Tube](tube.md), and offers system calls like those of the BBC Micro. **Panos** is a full operating system, loaded
from disc, with files, streams, a command line and compilers. It runs on top of Pandora.

## Starting a program

There is no special file format. A program is a plain image of memory. The host's filing system knows its load address and its execution address, and Pandora starts it there. `*RUN PROG` is enough.

[Your first program](../guide/first-program.md) goes through it. On entry {evidence}`measured` {src}`PROBE`:

- The processor is in user mode, with about 1 MB of free memory from `100`.
- SP is near the top of memory, and the registers hold nothing useful.
- Floating-point instructions are turned on. Pandora's first instruction is `SETCFG [F]`, whether there is an FPU or not {src}`PANDORA F00000`.

A program ends with `OS_EXIT`. It can't return, because nobody called it.

## System calls

`SVC` followed by a byte with the number of the call {src}`PANOSTRM Pandora 2.1`:

```
        MOVB    'A', R1
        SVC
        .byte   1               ; OS_WRCH
```

- Arguments go in R1 to R7. Registers and flags that aren't used for results are kept.
- **F is set if there was an error,** with its number in R1.

| Number | Name | Does | In | Out |
|---|---|---|---|---|
| 1 | `OS_WRCH` | Writes a character | R1 | |
| 2 | `OS_STRING` | Writes a string | R1 address, R2 length | |
| 3 | `OS_ASCI` | Writes a character, with a new line for 13 | R1 | |
| 4 | `OS_NEWL` | Starts a new line | | |
| 5 | `OS_RDCH` | Reads a character | | R1 |
| 6 | `OS_BYTE` | As on the BBC | R1 to R3 for A, X and Y | R2, R3, C |
| 7 | `OS_WORD` | As on the BBC | R1, and R2 address of block | |
| 8 | `OS_CLI` | Runs a `*` command | R1 address, R2 length | |
| 10 | `OS_FILE` | Loads, saves and describes files | R1 action, R2 and R3 name, R4 to R7 | R1, R4 to R7 |
| 11 to 15 | `OS_FIND`, `OS_ARGS`, `OS_BGET`, `OS_BPUT`, `OS_GBPB` | Open files | | |
| 17 | `OS_EXIT` | Ends the program | | |
| 21 | `OS_INLINE` | Writes the string that follows: a length, then characters | | |
| 31 | `OS_ERROR` | Gets the text of the last error | R1 buffer, R2 size | R2, R3 |
| 32 | `OS_SVR` | Goes into supervisor mode | | |
| 40 | `OS_SETVDT` | Provides trap handlers | R1 address | |
| 52 | `OS_VERSION` | Version of Pandora | | R1 |
| 54 | `OS_CONFIG` | Meant to report the [links](acorn-32016.md#configuration): bit 0 FPU, bit 1 MMU. Version 2.00 always gives 1 {src}`PANDORA F0090E` | | R1 |

{src}`PANOSTRM Pandora Appendix A`

**They are slow.** On our machine {evidence}`measured` {src}`PROBE`:

| Call | Time |
|---|---|
| `OS_VERSION`, which doesn't need the host | 88 µs |
| `OS_WRCH` | 152 µs |
| `OS_STRING` | 152 µs a character |
| `OS_BYTE` 0 | 250 µs |

## Catching traps

Pandora owns the processor's [dispatch table](../architecture/traps.md#the-dispatch-table), so leave INTBASE alone. Give it a table of your own with `OS_SETVDT`, after calling `OS_SVR` {src}`PANOSTRM Pandora 2.3`. It is laid out like the real one, and your handlers are
entered as if by the processor. They finish with {insn}`RETT`.

A trap without a handler prints `Exception (UND) at PC:` with the address, and ends the program.

## Reaching the host's memory

`OS_WORD` 5 and 6 read and write one byte. The address must have `FFFF` in its top half. There is no other way to the BBC Micro's hardware from the 32016.

## Languages

A program with a *language header* is treated as the machine's current language, and is started again after BREAK. The header is that of a BBC sideways ROM, with `09` as its type and two more addresses after the copyright message {src}`PANOSTRM Pandora Appendix C`.

## Two versions of the definition

Acorn's definition is from October 1984, and the ROM of our machine is version 2.00. They differ in a few places. For example, the ROM starts a language on the user's stack, where the definition says the supervisor's.

## Panos

Panos loads compiled programs made of [modules](../architecture/modules.md), in [Acorn's object format](../software/object-formats.md). A call to a procedure that isn't in memory can bring in the module that has it {src}`MARTIN87 129`.

Its languages included C, Pascal, FORTRAN 77, BCPL, Modula-2 and an [assembler](../software/dialects.md). All use the same [calling standard](../software/compiled-code.md#acorns-standard), so procedures in one can call those in another.

## See also

[Your first program](../guide/first-program.md), {insn}`SVC`, [Acorn's 32016 machines](acorn-32016.md), [The Tube](tube.md)
