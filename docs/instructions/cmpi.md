# CMP*i*: Compare

```{instruction} CMPi
```

## Description

`CMPi` compares two operands and records the result in three flags. It changes neither operand. Every
comparison is made both ways at once: {flag}`N` gives the signed result and {flag}`L` the unsigned one {src}`ISR 5-41`.

**The flags say how the first operand compares with the second.** N is set if the *first* is greater. So the code reads
from left to right: after `CMPD R0, R1`, `BGT` branches if R0 > R1.

That is the opposite of a subtraction, where `SUBD R0, R1` computes R1 - R0. See
[Comparisons read left to right](../architecture/processor-status-register.md#comparisons-read-left-to-right).

## Examples

```{example} CMPB 7(SB), 4(R0)
:values: |
:  7(SB) | H'FF | H'FF
:  4(R0) | H'7F | H'7F
:  Z | any | 0
:  N | any | 0
:  L | any | 1
As signed numbers, -1 is less than 127, so N is clear. As unsigned numbers, 255 is greater, so L is set.
```

```{example} CMPD R0, 100
Compare a register with a constant. `BLT` would then branch if R0 < 100.
```

## Choosing the branch

| First operand is | Signed | Unsigned |
|---|---|---|
| Equal, or not | `BEQ`, `BNE` | `BEQ`, `BNE` |
| Greater, or less or equal | `BGT`, `BLE` | `BHI`, `BLS` |
| Less, or greater or equal | `BLT`, `BGE` | `BLO`, `BHS` |

Addresses, characters and sizes are unsigned. To keep the answer as a value, use `Scondi` instead of a branch.

## Timing

```{timings}
7 simple-cmpd-rr | CMPD R1, R0 | Registers
7 simple-cmpd-mr | CMPD 4(R3), R0 | With memory first, even address
7 simple-cmpd-rm | CMPD R1, 4(R3) | With memory, even address
3 mi-cmpd-o | CMPD 5(R3), R0 | With memory first, odd address
7 simple-cmpd-mm | CMPD 4(R3), 8(R3) | Both in memory, even addresses
```

### Cost model

Use the [shared model](../timing/cost-model.md), with these clocks for the operation {evidence}`modelled`:

```{model-clocks}
CMPi | Both registers, or only the first in memory
CMPi.store | Only the second in memory
CMPi.memory | Both in memory
```

Between registers, its two bytes limit it to 4 clocks in a run.

## Uses and pitfalls

- **For a constant from -8 to 7,** use `CMPQi`, which is shorter.
- **The constant can come second.** [Immediate](../addressing-modes/immediate.md) mode is allowed for both operands, because both are only
  read.
- **Nothing else sets N, Z and L like this,** apart from `CMPQi`, `CMPf`, and the block and string comparisons. Arithmetic
  doesn't set them.
- **The result survives moves and most other instructions,** so it needn't be used at once.
- **To check a subscript against two bounds,** use `CHECKi`.

## See also

{insn}`CMPQi`, {insn}`Bcond`, {insn}`Scondi`, {insn}`CMPMi`, {insn}`CMPSi`, {insn}`CMPf`, {insn}`SUBi`
