# CMPQ*i*: Compare quick

```{instruction} CMPQi
```

## Description

`CMPQi` compares a small constant, from -8 to 7, with the second operand. It sets {flag}`Z`, {flag}`N` and {flag}`L` just as `CMPi` does. The
constant is part of the two-byte {term}`basic instruction`, and is extended with its sign first {src}`ISR 5-44`.

**The constant comes first,** so read the branch with the constant on the left. After `CMPQD 5, R0`, `BGT` branches if
5 > R0.

## Examples

```{example} CMPQD 0, R0
:values: |
:  R0 | H'FFFFFFFE | H'FFFFFFFE
:  Z | any | 0
:  N | any | 1
:  L | any | 0
0 is greater than -2, so N is set. As an unsigned number R0 is the greater, so L is clear.
```

```{example} CMPQB -8, R0
:values: |
:  R0 | H'AAAAAA00 | H'AAAAAA00
:  Z | any | 0
:  N | any | 0
:  L | any | 1
-8 is less than 0 as a signed number. As an unsigned byte it is 248, which is greater.
```

## Testing for zero

There is no "test" instruction, and neither moves nor arithmetic set Z. `CMPQD 0, R0` does the job:

| Branch if R0 is | Write |
|---|---|
| Zero | `CMPQD 0, R0`, then `BEQ` |
| Not zero | `CMPQD 0, R0`, then `BNE` |
| Negative | `CMPQD 0, R0`, then `BGT` |
| Zero or positive | `CMPQD 0, R0`, then `BLE` |
| Positive | `CMPQD 0, R0`, then `BLT` |

## Timing

```{timings}
7 simple-cmpqd-r | CMPQD 1, R0 | Register
7 simple-cmpqd-m | CMPQD 1, 4(R3) | Double word in memory, even address
7 simple-cmpqb-m | CMPQB 1, 4(R3) | Byte in memory
```

### Cost model

Use the [shared model](../timing/cost-model.md), with this for the operation {evidence}`modelled`:

```{model-clocks}
CMPQi | Register or memory
```

In a register, its two bytes limit it to 4 clocks in a run.

## Uses and pitfalls

- **Avoid negative constants in unsigned comparisons.** They stand for very large numbers.
- **To count down and test for zero at once,** use `ACBi`.

## See also

{insn}`CMPi`, {insn}`Bcond`, {insn}`Scondi`, {insn}`ACBi`, {insn}`MOVQi`
