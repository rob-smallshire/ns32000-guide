# NOT*i*: Logical NOT

```{instruction} NOTi
```

## Description

`NOTi` inverts bit 0 of the source and copies the other bits. On a Boolean, held as 1 for true or 0 for false, it changes one into the
other {src}`ISR 3-17`.

**It isn't a bitwise NOT.** That is `COMi`.

No flags change. To test the result, compare it with zero using `CMPQi`.

## Examples

```{example} NOTB R0, R0
:values: |
:  R0 | H'AAAAAA01 | H'AAAAAA00
True becomes false.
```

```{example} NOTW 10(R1), TOS
Push the opposite of a Boolean in memory.
```

## Timing

```{timings}
7 simple-notd-rr | NOTD R1, R0 | Registers
7 simple-notd-mr | NOTD 4(R3), R0 | From memory, even address
7 simple-notd-rm | NOTD R1, 4(R3) | To memory, even address
```

### Cost model

Use the [shared model](../timing/cost-model.md), with these clocks for the operation {evidence}`modelled`:

```{model-clocks}
NEGi.register | Register to register
NEGi | Memory to register
NEGi.memory + register_to_memory | Register to memory
```

## Uses and pitfalls

- **It works only for 0 and 1.** `NOTi` of 2 is 3, so something that counts any non-zero value as true, such as C's `!`, needs a
  comparison first: `CMPQD 0, R0`, then `SEQD R0`.
- **After a comparison, choose the opposite condition instead.** `SNED R0` saves following `SEQD R0` with `NOTD R0, R0`.

## See also

{insn}`COMi`, {insn}`Scondi`, {insn}`XORi`
