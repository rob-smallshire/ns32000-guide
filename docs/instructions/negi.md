# NEG*i*: Negate

```{instruction} NEGi
```

## Description

`NEGi` subtracts the source from zero, and puts the result in the destination. Unlike `ADDi` and `SUBi`, it only
writes its destination. To negate a register in place, name it twice: `NEGD R0, R0`.

The most negative number, such as -128 in a byte, has no positive counterpart. Negating it gives the same number back
and sets {flag}`F`.

## Examples

```{example} NEGB R5, R6
:values: |
:  R5 | H'00000005 | H'00000005
:  R6 | H'11111111 | H'111111FB
:  C | any | 1
:  F | any | 0
-5 is `H'FB` as a byte. The top three bytes of R6 are untouched.
```

```{example} NEGD R0, R0
:values: |
:  R0 | H'80000000 | H'80000000
:  C | any | 1
:  F | any | 1
The one value that can't be negated.
```

## Timing

```{timings}
7 simple-negd-rr | NEGD R1, R0 | Registers
7 simple-negd-mr | NEGD 4(R3), R0 | From memory, even address
7 simple-negd-rm | NEGD R1, 4(R3) | To memory, even address
```

### Cost model

Use the [shared model](../timing/cost-model.md), with these clocks for the operation {evidence}`modelled`:

```{model-clocks}
NEGi.register | Register to register
NEGi | Memory to register
NEGi.memory + register_to_memory | Register to memory
```

## Uses and pitfalls

- **C tells you whether the number was zero:** it is clear for zero, and set for anything else.
- **`NEGi` isn't `COMi` or `NOTi`.** `COMi` inverts every bit, which gives one less than the negative. `NOTi`
  inverts only bit 0, to negate a Boolean.
- **For 64 bits,** see [Integers longer than 32 bits](../guide/long-integers.md#negating).

## See also

{insn}`ABSi`, {insn}`SUBi`, {insn}`COMi`, {insn}`NOTi`, {insn}`NEGf`
