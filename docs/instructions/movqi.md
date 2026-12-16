# MOVQ*i*: Move quick

```{instruction} MOVQi
```

## Description

`MOVQi` sets the destination to a small constant, from -8 to 7. The constant is part of the two-byte
{term}`basic instruction`, and is extended with its sign to the length of the destination {src}`ISR 5-103`.

It is the usual way to clear a register: `MOVQD 0, R0`. There is no separate clear instruction.

## Examples

```{example} MOVQD -1, R0
:values: |
:  R0 | H'12345678 | H'FFFFFFFF
Sign extension fills the whole register.
```

```{example} MOVQB 0, R1
:values: |
:  R1 | H'12345678 | H'12345600
Only the low byte is cleared. Use `MOVQD` to clear it all.
```

```{example} MOVQW 7, TOS
Push a constant.
```

## Timing

```{timings}
2 movqd | MOVQD 1, R0 | Register
- | MOVQD 0, 4(R3) | Double word in memory, even address
- | MOVQD 0, 5(R3) | Double word in memory, odd address
```

### Cost model

Use 0 clocks for the operation in the [shared model](../timing/cost-model.md) {evidence}`modelled`. In a register,
fetching the instruction's two bytes takes longer than executing it, so it takes 4 clocks in a run. We haven't timed
it with a destination in memory.

## Uses and pitfalls

- **For larger constants,** see [shorter ways to load a constant](../addressing-modes/immediate.md#shorter-ways-to-load-a-constant).
- **8 is out of range,** although -8 isn't.
- **No flags change,** so you can set a register between a comparison and its branch.

## See also

{insn}`MOVi`, {insn}`ADDQi`, {insn}`CMPQi`, {insn}`ADDR`
