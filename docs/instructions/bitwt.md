# BITWT: Bit-aligned word transfer

```{instruction} BITWT
```

## Description

`BITWT` draws one word of dots {src}`CG16PRS 2-22`. It reads the word at R0, shifts it left by R2, and ORs it with the double word at R1. Then it adds 2 to both R0 and R1.

| Register | Contents |
|---|---|
| R0 | Address of the source |
| R1 | Address of the destination |
| R2 | Dots to shift by, 0 to 15 |

It is the middle of {insn}`BBOR`, without any masks.

## Examples

```{example} BITWT
Draw 16 dots.
```

With R2 = 2 {src}`CG16PRS 2-23`:

| Source | Destination before | Destination after |
|---|---|---|
| `51 6A` | `30 52 24 62` | `74 FB 25 62` |

## Timing

| Shift | National |
|---|---|
| 0 | 16 |
| 1 to 8 | 28 |
| More | 20 + *shift* |

{src}`32CG16DS pdf 80`. We have no chip to time.

## Uses and pitfalls

- **Draw small letters.** If each is one word wide, and the dots beyond its edge are 0, no masks are needed. Use one `BITWT` for each line, and add the warps in between.
- **Compare first,** with `CMPB R2, 0` immediately before it. If the shift is zero, the processor uses only a word of the destination.

## See also

{insn}`BBOR`, {insn}`BBFOR`, {insn}`EXTBLT`, {insn}`ORi`, [Drawing in memory](../guide/graphics.md)
