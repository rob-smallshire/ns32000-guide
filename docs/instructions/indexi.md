# INDEX*i*: Calculate index

```{instruction} INDEXi
```

## Description

`INDEXi` does one step of finding an element in an array with several dimensions {src}`ISR 5-75`:

> *accum* = *accum* × (*length* + 1) + *index*

*accum* is a register, and always 32 bits. *length* and *index* have the operation's length, and are unsigned.

**The length is one less than the number of elements** along that dimension. It is the difference between the upper and lower bounds.

## Examples

```{example} INDEXB R0, 20(SB), -4(FP)
One step: the dimension's length is in a static variable, and the index in a local one.
```

The element at row R1, column R2 of a matrix of words with 17 columns, numbered from zero:

```
        MOVD    R1, R0
        INDEXD  R0, 16, R2      ; R0 = R1 * 17 + R2
        MOVW    0(R3)[R0:W], R4
```

## Timing

```{timings}
3 indexd | MOVQD 0, R0; INDEXD R0, R1, R2 | Registers | 93
- | INDEXB R0, 20(SB), -4(FP) | Both operands in memory
```

### Cost model

Between registers it takes 30 clocks, and 16 more for each byte of the operation's length {evidence}`modelled`. So `INDEXB` should take 46, and
`INDEXD` 94. We have timed only `INDEXD`.

## Uses and pitfalls

- **Use the shortest length that holds the dimension and the index.** Most of the time goes on multiplying, at 16 clocks a byte.
- **For a power of two,** shift and add instead: `ASHD` takes about 20 clocks.
- **For a small multiplier such as 3, 5 or 9,** `ADDR` is quicker still. See {insn}`ADDR`.
- **It doesn't check anything.** Use {insn}`CHECKi` first on each index, which also makes it start from zero.

## See also

{insn}`CHECKi`, {insn}`MULi`, [Scaled index](../addressing-modes/scaled-index.md), [Arrays](../guide/arrays.md)
