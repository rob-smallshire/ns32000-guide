# EXTBLT: External bit-aligned block transfer

```{instruction} EXTBLT
```

## Description

`EXTBLT` combines two rectangles of dots with the help of another chip, National's DP8510 or DP8511 *BITBLT processing unit* {src}`CG16PRS 2-25`. The processor supplies the addresses. The other chip
takes the words as they pass on the bus, shifts, masks and combines them, and puts the result back on the bus to be written.

| Register | Contents |
|---|---|
| R0 | Address of the source. Must be even |
| R1 | Address of the destination. Must be even |
| R2 | Width: words × R4 |
| R3 | Height, in lines |
| R4 | What to add to the addresses for each word: 2, or −2 to go from right to left |
| R5 | Used by the instruction |
| R6 | Source warp − (R2 − 2) |
| R7 | Destination warp − (R2 − 2) |

The shift, the masks and the operation aren't here. The program gives those to the other chip beforehand.

## Examples

```{example} EXTBLT
Combine two rectangles.
```

## Timing

For a shift of up to 8, and memory without wait states {src}`32CG16DS pdf 80`:

| | National |
|---|---|
| Without reading ahead | 35 + (13 + 12 × *width*) × *height* |
| Reading ahead | 35 + (19 + 12 × *width*) × *height* |

Here *width* is in words. {insn}`BBOR` takes 44 clocks for each word, and this takes 12. We have no chip to time.

## Uses and pitfalls

- **Say whether to read ahead.** If the dots of the destination begin earlier in their word than those of the source, the first word of the result may need two words of the source. Put `CMPQB 1, 2` just before the
  instruction to have an extra one read, or `CMPQB 2, 1` not to. They clear and set {flag}`L`.
- **Without the other chip,** it doesn't do anything useful.
- **A negative R4 needs a negative R2.**

## See also

{insn}`BBOR`, {insn}`BBSTOD`, {insn}`BITWT`, {insn}`MOVSi`, [Drawing in memory](../guide/graphics.md)
