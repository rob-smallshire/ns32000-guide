# S*condi*: Save condition

```{instruction} Scondi
```

## Description

`Scondi` turns a condition into a Boolean value: 1 if it is true, and 0 if not. It tests the same conditions as `Bcond`, usually after a
`CMPi`, but stores the answer instead of branching {src}`ISR 5-140`.

After `CMPi`, "greater" and the rest describe the first operand compared with the second.

The mnemonic is S, the condition, then the length. So `SGTB` stores a byte that says whether the last comparison found its first operand
greater. The other flags' conditions work too: `SCSD R0` copies {flag}`C` into R0, and `SFSD R0` copies {flag}`F`.

In a register, `SGTB` and `SGTW` change only the low 8 or 16 bits.

## Examples

```{example} SEQD R0
:values: |
:  R0 | H'12345678 | H'00000001
:  Z | 1 | 1
The comparison found its operands equal.
```

```{example} SGTB R0
:values: |
:  R0 | H'AAAAAAAA | H'AAAAAA00
:  N | 0 | 0
Not greater, so the low byte becomes 0.
```

To work out `R0 > R1 AND R2 = R3` without branching:

```
        CMPD    R0, R1
        SGTB    R4
        CMPD    R2, R3
        SEQB    R5
        ANDB    R5, R4          ; R4 = 1 if both are true
```

## Timing

```{timings}
7 simple-seqd-r | SEQD R0 | Register, condition true
7 simple-sned-r | SNED R0 | Register, condition false
7 simple-seqd-m | SEQD 4(R3) | Double word in memory, even address
7 simple-seqb-m | SEQB 4(R3) | Byte in memory
```

### Cost model

Use the [shared model](../timing/cost-model.md), with these clocks for the operation {evidence}`modelled`:

```{model-clocks}
Scondi | Register
Scondi.true | … if the condition is true, as well
Scondi.memory | Memory, either way
```

**It can be quicker than a branch.** A taken branch costs about 17 clocks on our board {evidence}`measured`, so computing a Boolean with one
would usually take longer.

## Uses and pitfalls

- **It doesn't change the flags,** so several can follow one comparison.
- **The result suits `ANDi`, `ORi`, `XORi` and `NOTi`,** which all give 0 or 1 from operands that are 0 or 1.
- **Codes 1110 and 1111** aren't in National's list, but its datasheets call them "always" and "never". An NS32016 Rev. K stores 1 and 0
  for them {evidence}`measured`.

## See also

{insn}`Bcond`, {insn}`CMPi`, {insn}`CMPQi`, {insn}`NOTi`, {insn}`TBITi`
