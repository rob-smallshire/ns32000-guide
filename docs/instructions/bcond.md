# B*cond*: Branch on condition

```{instruction} Bcond
```

## Description

`Bcond` branches if a condition is true, and otherwise does nothing. The condition depends on the flags, usually as `CMPi` or `CMPQi` left
them {src}`ISR 5-27`.

After a comparison, the names read in the order of the source. `BGT` after `CMPD R0, R1` branches if R0 is greater than R1. Choose by the
kind of number compared:

| Branch if | Signed | Unsigned |
|---|---|---|
| equal, not equal | `BEQ`, `BNE` | `BEQ`, `BNE` |
| greater, less or equal | `BGT`, `BLE` | `BHI`, `BLS` |
| less, greater or equal | `BLT`, `BGE` | `BLO`, `BHS` |

`BFS` and `BFC` test {flag}`F`, which the bit and string instructions set, and addition and subtraction on signed overflow. `BCS` and `BCC` test
{flag}`C`.

## Examples

```{example} BEQ *+10
If the last comparison found its operands equal, go 10 bytes on from the start of this instruction.
```

```{example} BLO *-154
The displacement takes two bytes.
```

The absolute value of R0, the long way:

```
        CMPQD   0, R0
        BLE     positive        ; 0 <= R0
        NEGD    R0, R0
positive:
```

## Timing

```{timings}
3 beq-t | BEQ *+2 | Taken | 16
3 bne-n | BNE *+2 | Not taken | 7
```

### Cost model

Use 12 clocks for the execution if it is taken, and add the [refill](../timing/cost-model.md#branches). Use 7 if it isn't {evidence}`modelled`.

**Arrange for the common case not to branch.** It saves about 10 clocks.

## Uses and pitfalls

- **Moves don't change the flags,** so they can go between the comparison and the branch. Arithmetic doesn't set
  {flag}`Z` or {flag}`N` either: compare first. See [two surprises](../architecture/processor-status-register.md#two-surprises).
- **`BLO` is not `BCS`.** On some processors "lower" and "carry set" are the same test. Here `CMPi` doesn't touch C. After
  `SUBi`, though, `BCS` does mean that there was a borrow.
- **To count down to zero,** `ACBi` adds, tests and branches in one instruction.
- **Don't test floating-point numbers with `BLO` or `BHI`.** `CMPf` sets N and Z, so use the signed conditions.
- **Codes 1110 and 1111** aren't in National's list, but its datasheets call them "always" and "never". An NS32016 Rev. K agrees
  {evidence}`measured`. The first is what `BR` uses.

## See also

{insn}`CMPi`, {insn}`CMPQi`, {insn}`BR`, {insn}`ACBi`, {insn}`Scondi`, [Processor Status Register](../architecture/processor-status-register.md)
