# ABS*i*: Absolute value

```{instruction} ABSi
```

## Description

`ABSi` puts the size of the source, without its sign, in the destination. A negative number is subtracted from
zero, and any other is copied. The source is always taken as signed.

The most negative number, such as -128 in a byte, has no positive counterpart. `ABSi` gives the same number back
and sets {flag}`F`. Read as *unsigned*, that result is right: `H'80` is 128.

## Examples

```{example} ABSB R5, R6
:values: |
:  R5 | H'000000FB | H'000000FB
:  R6 | H'11111111 | H'11111105
:  F | any | 0
The size of -5 is 5. The top three bytes of R6 are untouched.
```

```{example} ABSW R0, R0
:values: |
:  R0 | H'00008000 | H'00008000
:  F | any | 1
-32768 has no positive counterpart in a word.
```

## Timing

We haven't timed `ABSi`. National's figures depend on the sign, with a negative source taking one clock more:

```{timings}
- | ABSD R1, R0 | Registers
- | ABSD 4(R3), R0 | From memory, even address
- | ABSD R1, 4(R3) | To memory, even address
```

### Cost model

To match National between registers, allow 9 clocks for the operation in the
[shared model](../timing/cost-model.md), or 10 if the source is negative {evidence}`inferred`.

## Uses and pitfalls

- **Distance between two numbers:** subtract, then take the absolute value. Check F after the subtraction, because
  two distant numbers can overflow.
- **{flag}`C` doesn't change,** although `NEGi` changes it.

## See also

{insn}`NEGi`, {insn}`SUBi`, {insn}`CMPi`, {insn}`ABSf`
