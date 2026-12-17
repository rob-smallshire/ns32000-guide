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
7 simple-movqd-m | MOVQD 1, 4(R3) | Double word in memory, even address
7 simple-movqb-m | MOVQB 1, 4(R3) | Byte in memory
- | MOVQD 0, 5(R3) | Double word in memory, odd address
```

### Cost model

Use the [shared model](../timing/cost-model.md), with these clocks for the operation {evidence}`modelled`:

```{model-clocks}
MOVQi | Register
MOVQi.memory | Memory
```

In a register it takes 4 clocks in a run, because fetching its two bytes takes longer than executing it.

**Storing a constant is quicker than storing a register.** `MOVQD 1, 4(R3)` takes 15.4 clocks, and `MOVD R1, 4(R3)` takes 18.6 {evidence}`measured`.

## Uses and pitfalls

- **For larger constants,** see [shorter ways to load a constant](../addressing-modes/immediate.md#shorter-ways-to-load-a-constant).
- **8 is out of range,** although -8 isn't.
- **No flags change,** so you can set a register between a comparison and its branch.

## See also

{insn}`MOVi`, {insn}`ADDQi`, {insn}`CMPQi`, {insn}`ADDR`
