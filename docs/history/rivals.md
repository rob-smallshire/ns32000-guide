# Its rivals

:::{note}
What this page says of the other processors is general knowledge. We haven't checked it against their manuals, as the rest of this guide is checked against National's.
:::

## Side by side

| | NS32016 | 68000 | 80286 | 80386 | ARM2 |
|---|---|---|---|---|---|
| Maker | National | Motorola | Intel | Intel | Acorn |
| On sale | 1982 | 1979 | 1982 | 1985 | 1986 |
| Registers for any use | 8 | 8 data, 7 address | 8, less special uses | 8, less special uses | 15 |
| … of | 32 bits | 32 | 16 | 32 | 32 |
| Address | 24 bits | 24 | 24, in 64 KB pieces | 32 | 26 |
| Data bus | 16 bits | 16 | 16 | 32 | 32 |
| Clocks for a bus cycle | 4 | 4 | 2 | 2 | 1 or 2 |
| Virtual memory | with an NS32082 | not possible | segments | pages | with a separate chip |
| Floating point | with an NS32081 | by software | with an 80287 | with an 80387 | by software |
| Instructions | 1 to 25 bytes | 2 to 10 | 1 to 10 | 1 to 15 | 4 |

## The 68000

The closest rival, and much more successful.

**Where the NS32016 is better:**

- Any operand can be in memory. `ADDD x, y` adds one variable to another. On a 68000 one must be in a register.
- It multiplies and divides 32-bit numbers. The 68000 takes 16-bit factors.
- It can go on after a [page fault](../memory-management/aborts.md). The 68000 can't, and had to wait for the 68010.

**Where it is worse:** it has half as many registers, and it arrived later and with more faults.

**Code size.** National said that its programs were 28% smaller, and 46% faster at the same clock {src}`ARCH84 5`. Those are National's benchmarks, and we don't have them. One of its examples shows how to be careful: it gives 3 clocks for
comparing a small constant with a register. On an NS32016 the bus needs 4 to fetch that instruction. See [the cost model](../timing/cost-model.md).

## The 80286

A 16-bit processor with more address space. A 32-bit addition needs two instructions, and an array of more than 64 KB takes work. But its bus carries twice as much in the same number of clocks, and it runs the PC's software.

## The 80386

It had all that National offered, on one chip: 32 bits, pages, and a fast bus. And it ran everything written for the IBM PC. National's people date the end of their hopes to it {src}`CHM08 16`.

## The ARM

[The opposite idea.](acorn-and-arm.md) An ARM has only simple instructions, works only on registers, and keeps its memory busy nearly all the time.

Take `a[i] = a[i] + 1`, with the address of `a` in R0 and `i` in R1:

| NS32016 | ARM |
|---|---|
| `ADDQD 1, 0(R0)[R1:D]` | `LDR R2, [R0, R1, LSL #2]` |
| | `ADD R2, R2, #1` |
| | `STR R2, [R0, R1, LSL #2]` |
| 4 bytes | 12 bytes |

The NS32016 uses a third of the memory for code, and leaves R2 alone. The ARM2 needs about 6 clocks with fast memory, and the NS32016 several times as many.

## Was it the first 32-bit microprocessor?

National's people say that theirs was the first 32-bit family that anyone could buy for general use {src}`CHM08 2`. It depends on the meaning of every word in that. The 68000 had 32-bit registers earlier, and Intel's unusual iAPX 432 had 32 bits throughout, in 1981.

What is true of the NS32016 is that its registers, its arithmetic and its instructions are all 32 bits wide. Only its bus isn't.

## See also

[Origins](origins.md), [Acorn and the ARM](acorn-and-arm.md), [Writing fast code](../guide/fast-code.md)
