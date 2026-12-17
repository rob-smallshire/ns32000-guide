# MOVM*i*: Move multiple

```{instruction} MOVMi
```

## Description

`MOVMi` copies a short block of memory, up to 16 bytes {src}`ISR 5-102`. Both blocks have general operands, so there is nothing to set up.

The length is the number of elements, not bytes: up to 16 for `MOVMB`, 8 for `MOVMW` and 4 for `MOVMD`. It is fixed when the program is assembled.

The blocks mustn't overlap. If they do, the result is undefined {src}`ISR 3-30`.

## Examples

```{example} MOVMW 10(R0), 16(R1), 4
Copy four words. The length is stored as 6, the number of bytes less the last element's.
```

```{example} MOVMD 8(FP), 0(R1), 4
Copy a 16-byte record from the arguments to the address in R1.
```

## Timing

```{timings}
4 movmb-4 | MOVMB buf1, buf2, 4 | 4 bytes | 66
4 movmd-1 | MOVMD buf1, buf2, 1 | The same 4 bytes | 47
4 movmb-16 | MOVMB buf1, buf2, 16 | 16 bytes | 174
4 movmw-8 | MOVMW buf1, buf2, 8 | The same | 102
4 movmd-4 | MOVMD buf1, buf2, 4 | The same | 98
4 movmd-4-odd | MOVMD buf1+1, buf2+1, 4 | 16 bytes, both blocks at odd addresses | 130
```

`buf1` and `buf2` are in [program memory](../addressing-modes/memory-space.md) here, with two-byte displacements.

**A word takes no longer than a byte, so use the longest element that fits.**

### Cost model

Use these clocks for the operation in the [shared model](../timing/cost-model.md), and count no transfers {evidence}`modelled`. *n* is the number of elements,
at even addresses:

| | Clocks |
|---|---|
| `MOVMB` | 21 + 9*n* |
| `MOVMW` | 24 + 9*n* |
| `MOVMD` | 24 + 17*n* |

At odd addresses, add 8 for each word or double word.

## What we learnt by measuring

National says that the length of a longer block is undefined {src}`ISR 3-30`. The assembler won't let you write one, but it can be encoded. On an NS32016 Rev. K, only the
low four bits of the stored length count. So `MOVMD` of 6 double words, stored as 20, moves only 2, and takes as long as 2 {evidence}`measured`.

## Uses and pitfalls

- **It is no quicker than separate `MOVD` instructions.** Four of those, memory to memory, take about 108 clocks, the same as `MOVMD` with 4 elements. But they take
  three times as many bytes.
- **For more than 16 bytes, use {insn}`MOVSi`,** or several of these.
- **It can't be interrupted,** which is why it is limited to 16 bytes. An interrupt may have to wait about 190 clocks for `MOVMB`.
- **A register as an operand means the address in it.** `MOVMD R1, R2, 4` copies from where R1 points to where R2 points.

## See also

{insn}`MOVSi`, {insn}`MOVi`, {insn}`CMPMi`, [Strings and blocks](../guide/strings.md)
