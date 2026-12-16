# CMPM*i*: Compare multiple

```{instruction} CMPMi
```

## Description

`CMPMi` compares two short blocks, of up to 16 bytes, element by element. It stops at the first pair that differ, and sets the flags for that pair as {insn}`CMPi` would
{src}`ISR 5-42`. If there is no such pair, the blocks are equal and {flag}`Z` is set.

The length is the number of elements, not bytes: up to 16 for `CMPMB`, 8 for `CMPMW` and 4 for `CMPMD`.

## Examples

```{example} CMPMW 10(R0), 16(R1), 4
Compare four words with four others.
```

```
        CMPMB   0(R0), name, 4
        BEQ     found
        BR      not_found
name:   .byte   'NAME'
found:
```

## Timing

```{timings}
4 cmpmb-4 | CMPMB buf1, buf2, 4 | 4 bytes, equal | 94
4 cmpmd-1 | CMPMD buf1, buf2, 1 | The same 4 bytes | 57
4 cmpmb-16 | CMPMB buf1, buf2, 16 | 16 bytes, equal | 274
4 cmpmb-16-diff0 | CMPMB buf1, buf2, 16 | … the first byte differs | 274
4 cmpmb-16-diff8 | CMPMB buf1, buf2, 16 | … the ninth byte differs | 274
4 cmpmd-4 | CMPMD buf1, buf2, 4 | 16 bytes, equal | 126
```

`buf1` and `buf2` are in [program memory](../addressing-modes/memory-space.md) here, with two-byte displacements.

### Cost model

Use these clocks for the operation in the [shared model](../timing/cost-model.md), and count no transfers {evidence}`modelled`. *n* is the number of pairs compared,
including the one that differs:

| | Clocks |
|---|---|
| `CMPMB` | 20 + 16*n* |
| `CMPMW` | 24 + 16*n* |
| `CMPMD` | 24 + 24*n* |

National's table allows for the whole block, so it is too high when the blocks differ early.

## Uses and pitfalls

- **To test for equality, use `CMPMD`.** It takes half the time of `CMPMB`.
- **To put blocks in order, use `CMPMB`** with the unsigned conditions, `BHI` and `BLO`. `CMPMD` would compare the last byte of each double word first, as the most
  significant.
- **It doesn't say where the difference is.** {insn}`CMPSi` does.
- **Only the low four bits of the stored length count,** on a Rev. K: see {insn}`MOVMi`.

## See also

{insn}`CMPSi`, {insn}`CMPi`, {insn}`MOVMi`, {insn}`Bcond`, [Strings and blocks](../guide/strings.md)
