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

```{timings}
7 simple-absd-rr | ABSD R1, R0 | Registers, both signs
7 simple-absd-mr | ABSD 4(R3), R0 | From memory, even address, both signs
7 simple-absd-rm | ABSD R1, 4(R3) | To memory, even address, both signs
```

A negative source takes 1 to 2 clocks more from a register or memory.

### Cost model

Use the [shared model](../timing/cost-model.md), with these clocks for the operation {evidence}`modelled`:

```{model-clocks}
ABSi.register | Register to register
ABSi | Memory to register
ABSi.memory + register_to_memory | Register to memory
ABSi.negative | If the source is negative, as well
```

## Uses and pitfalls

- **Distance between two numbers:** subtract, then take the absolute value. Check F after the subtraction, because
  two distant numbers can overflow.
- **{flag}`C` doesn't change,** although `NEGi` changes it.

## See also

{insn}`NEGi`, {insn}`SUBi`, {insn}`CMPi`, {insn}`ABSf`
