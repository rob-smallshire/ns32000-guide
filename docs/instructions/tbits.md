# TBITS: Test bit string

```{instruction} TBITS
```

## Description

`TBITS` counts how many bits in a row have the same value {src}`CG16PRS 2-43`. `TBITS 0` counts zeros, and `TBITS 1` counts ones.

| Register | Before | After |
|---|---|---|
| R0 | Base address | Unchanged |
| R1 | Number of the first bit, signed | Number of the bit where it stopped |
| R2 | Length so far. Normally 0 | Length |
| R3 | Longest length wanted | Unchanged |
| R4 | Number of the bit to stop at, the end of the picture | Unchanged |

It stops for one of three reasons, which the flags show:

| Reason | {flag}`L` | {flag}`F` |
|---|---|---|
| A bit of the other value | 1 | That value |
| The length has reached R3 | 1 | The value being counted |
| R1 has reached R4 | 0 | The value being counted |

## Examples

```{example} TBITS 0
Count zeros.
```

From bit H'1F of these bytes, with R2 = 0, R3 = H'FF and R4 = H'140 {src}`CG16PRS 2-45`:

| Memory | R1 after | R2 after |
|---|---|---|
| `ED F8 AE 6F 00 EF 85 C1` | H'28 | 9 |

Bit H'1F is the top bit of `6F`. That, and the eight of `00`, are zero. The next is a one.

## Timing

National gives 27 clocks for each bit {src}`CG16PRS 3-3`. We have no chip to time.

## Uses and pitfalls

- **Clear R2 first.** The instruction adds to what is there.
- **Compress a picture** by alternating `TBITS 0` and `TBITS 1`. R1 is already right for the next.
- **On other processors,** {insn}`FFSi` finds the end of a run of zeros. For ones, invert the double word first.

## See also

{insn}`SBITS`, {insn}`FFSi`, {insn}`TBITi`, {insn}`SKPSi`, [Drawing in memory](../guide/graphics.md)
