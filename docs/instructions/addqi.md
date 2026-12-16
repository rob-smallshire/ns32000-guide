# ADDQ*i*: Add quick

```{instruction} ADDQi
```

## Description

`ADDQi` adds a small constant, from -8 to 7, to the destination. The constant is part of the two-byte
{term}`basic instruction`, so nothing more has to be fetched for it. It is extended with its sign to the length
of the destination first {src}`ISR 5-21`.

There is no "subtract quick". To subtract 3, add -3.

**After adding a negative constant, {flag}`C` means the opposite of what it does after a subtraction.**
`ADDQD -1, R0` sets C *unless* R0 was zero. `SUBD 1, R0` sets C *only if* it was. {flag}`F` is the same for both.

## Examples

```{example} ADDQB -8, R0
:values: |
:  R0 | H'AAAAAA78 | H'AAAAAA70
:  C | any | 1
:  F | any | 0
120 - 8 = 112. The rest of R0 keeps its value. C is set because adding -8 carries out of the top bit.
```

```{example} ADDQD 4, R1
Step a pointer to the next double word.
```

## Timing

We haven't timed `ADDQi`. National's figures are:

```{timings}
- | ADDQD 1, R0 | Register
- | ADDQB 1, 4(R3) | Byte in memory
- | ADDQD 1, 4(R3) | Double word in memory, even address
- | ADDQD 1, 5(R3) | Double word in memory, odd address
```

### Cost model

In a register, it can't beat 4 clocks in a run of such instructions, because its two bytes take that long to
fetch. `ADDD` and `MOVQD` do just that {evidence}`measured`, so we assume that `ADDQi` does too. In the
[shared model](../timing/cost-model.md), use these clocks for the operation {evidence}`inferred`:

| Destination | Clocks |
|---|---|
| Register | 0 |
| Memory | 3 |

## Uses and pitfalls

- **Counting and stepping pointers** are the main uses.
- **For a constant outside -8 to 7,** use `ADDD` with an {mode}`immediate`, which takes six bytes. `ADDR 100(R0), R0`
  adds 100 in four bytes, and leaves the flags alone.
- **To close a loop,** `ACBi` adds the constant, tests for zero and branches, in one instruction.
- **The value 8 doesn't fit.** To step by a double-precision number, add 4 twice, or use `ADDR 8(R1), R1`.

## See also

{insn}`ADDi`, {insn}`MOVQi`, {insn}`CMPQi`, {insn}`ACBi`, {insn}`ADDR`
