# BBAND: Bit-aligned block transfer, AND

```{instruction} BBAND
```

## Description

`BBAND` keeps those dots of the destination where the source has a 1, and clears the others {src}`CG16PRS 2-11`. It is one of the NS32CG16's graphics instructions.

The registers are those of every block transfer. [Drawing in memory](../guide/graphics.md#the-registers) explains them:

| Place | Contents |
|---|---|
| R0, R1 | Addresses of the source and the destination |
| R2 | Dots to shift by, 0 to 15 |
| R3 | Height, in lines |
| R4, R5 | Masks for the first and last words of each line |
| R6, R7 | Adjusted warps of the source and the destination |
| `0(SP)` | Width in words, as a word |

| Option | Meaning |
|---|---|
| `DA` | Work from right to left, lowering the addresses. `IA`, from left to right, is the default |
| `-S` | Invert the source. `S` is the default |

Each word of the source is first extended with ones, not zeros. It is ORed with the mask, rotated into place, and ANDed with a double word of the destination. So dots outside the rectangle are unchanged.

**The masks are the other way round.** A 1 protects a dot. The other instructions use a 0 for that.

## Examples

```{example} BBAND
Cut out a shape.
```

```{example} BBAND -S
Erase a shape.
```

`BBAND -S` with *width* 2, *height* 2, a shift of 2, masks H'0003 and H'FFC0, and adjusted warps of 1 and H'13E {src}`CG16PRS 2-18`:

| Memory | Source | Destination before | Destination after |
|---|---|---|---|
| First line | `12 34 56` | `FF FF FF FF` | `BF 2F A7 FF` |
| Second line | `78 9A BC` | `FF FF FF FF` | `1F 96 0D FF` |

## Timing

National gives this time for a shift of up to 8, and memory without wait states {src}`32CG16DS pdf 79`:

> 45 + (111 + 44 × (*width* − 2)) × *height* clocks

For a longer shift, add (*shift* − 8) × *width* × *height*. 

We have no chip to time.

## Uses and pitfalls

- **Erase a shape** with `-S`.
- **Draw in white on black** in the same way.
- **Compare first.** Put `CMPB R2, 0` immediately before it, to set {flag}`L` for a shift that isn't zero {src}`CG16PRS 2-21`.
- **An interrupt can come in the middle.** The instruction keeps its state in the registers, in the J and K bits of the PSR, and on the stack. An interrupt routine that uses these instructions itself must first clear those bits, with `BICPSRB H'18`.
- **A rectangle one word wide** uses the first mask only.

## See also

{insn}`BBOR`, {insn}`BBXOR`, {insn}`BBSTOD`, {insn}`BBFOR`, {insn}`BITWT`, {insn}`EXTBLT`, [Drawing in memory](../guide/graphics.md)
