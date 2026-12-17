# COM*i*: Complement

```{instruction} COMi
```

## Description

`COMi` inverts every bit of the source and puts the result in the destination. Like `NEGi`, it only writes its destination, so
name a register twice to change it in place: `COMD R0, R0`.

No flags change. To test the result, compare it with zero using `CMPQi`.

## Examples

```{example} COMB R0, -4(FP)
:values: |
:  R0 | H'000000AA | H'000000AA
:  -4(FP) | H'00 | H'55
`10101010` becomes `01010101`.
```

```{example} COMD R1, R0
:values: |
:  R1 | H'00000000 | H'00000000
:  R0 | H'12345678 | H'FFFFFFFF
The complement of 0 is -1.
```

## Timing

```{timings}
7 simple-comd-rr | COMD R1, R0 | Registers
7 simple-comd-mr | COMD 4(R3), R0 | From memory, even address
7 simple-comd-rm | COMD R1, 4(R3) | To memory, even address
```

### Cost model

Use the [shared model](../timing/cost-model.md), with these clocks for the operation {evidence}`modelled`:

```{model-clocks}
COMi.register | Register to register
COMi | Memory to register
COMi.memory + register_to_memory | Register to memory
```

## Uses and pitfalls

- **As signed arithmetic, it gives -*x* - 1.** For -*x*, use `NEGi`.
- **Don't use it on Booleans.** The complement of 1 is -2, not 0. Use `NOTi`.

## See also

{insn}`NOTi`, {insn}`NEGi`, {insn}`XORi`
