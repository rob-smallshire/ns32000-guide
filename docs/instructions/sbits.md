# SBITS: Set bit string

```{instruction} SBITS
```

## Description

`SBITS` sets a run of up to 25 bits {src}`CG16PRS 2-33`.

| Register | Contents |
|---|---|
| R0 | Base address |
| R1 | Number of the first bit, signed |
| R2 | How many to set |
| R3 | Address of a table, which the program must supply |

It finds the first bit as {insn}`SBITi` does: bit R1 modulo 8 of the byte at R0 + R1 div 8. No register changes.

If R2 is more than 25 it sets {flag}`F`, and no bits in memory. That is the most that always fits in a double word, whichever bit of a byte it starts at.

## The table

The instruction takes its pattern from the table, and ORs it into memory. The table has 8 parts, one for each starting bit. Each has 32 double words, one for each length. So the entry for length *n* from bit *b* is double
word 32*b* + *n*. It holds *n* ones, moved left by *b*, and cut to 32 bits.

This makes one in the 1 KB at `table`:

```
        ADDR    table, R4
        MOVQD   0, R1           ; starting bit
next:   MOVQD   0, R2           ; n ones
        ADDR    @32, R3
fill:   MOVD    R2, R0
        LSHD    R1, R0
        MOVD    R0, 0(R4)
        ADDQD   4, R4
        ADDD    R2, R2          ; another one at the right
        ADDQD   1, R2
        ACBD    -1, R3, fill
        ADDQD   1, R1
        CMPQD   7, R1
        BGE     next
        BR      done
table:  .blkb   1024
done:
```

Put it at a multiple of four for speed.

## Examples

```{example} SBITS
Set R2 bits.
```

With R1 = 8 and R2 = 12 {src}`CG16PRS 2-34`:

| Before | After |
|---|---|
| `31 62 A3 00` | `31 FF AF 00` |

## Timing

| | National |
|---|---|
| R2 is 25 or less | 39 |
| More | 42 |

{src}`32CG16DS pdf 80`. We have no chip to time.

## Uses and pitfalls

- **Draw horizontal lines,** or expand a compressed picture.
- **For a longer run,** test {flag}`F` with {insn}`BFS`, and go to a routine that fills whole double words with {insn}`MOVMPi`.
- **It is documented without the table's contents** in some places. Without a correct table it draws rubbish.

## See also

{insn}`TBITS`, {insn}`SBITPS`, {insn}`SBITi`, {insn}`INSi`, {insn}`MOVMPi`, [Drawing in memory](../guide/graphics.md)
