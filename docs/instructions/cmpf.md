# CMP*f*: Compare floating

```{instruction} CMPf
```

## Description

`CMPf` compares two numbers, and sets the processor's {flag}`Z` and {flag}`N` flags. It changes neither number {src}`ISR 5-40`.

It is the only floating-point instruction that changes the PSR.

| After `CMPF F0, F1` | Branches |
|---|---|
| F0 = F1 | `BEQ` `BGE` `BLE` |
| F0 > F1 | `BNE` `BGT` `BGE` |
| F0 < F1 | `BNE` `BLT` `BLE` |

## Examples

```{example} CMPF F0, F2
:values: |
:  F0 | H'42250000 (41.25) | H'42250000 (41.25)
:  F2 | H'40A00000 (5.0) | H'40A00000 (5.0)
:  Z | any | 0
:  N | any | 1
:  L | any | 0
```

The larger of F0 and F1, into F0:

```
        CMPF    F0, F1
        BGE     done
        MOVF    F1, F0
done:
```

## Timing

```{timings}
2 cmpf | CMPF F1, F2 | Registers, depending on the numbers | 49
3 cmpl | CMPL F2, F4 | Registers, double precision | 49
3 mf-cmpf-a | CMPF 4(R3), F2 | Source in memory, even address | 61
3 ml-cmpl-a | CMPL 8(R3), F2 | The same, double precision | 72
```

**With an NS32016 Rev. R and an NS32081 Rev. E** it takes about 6 clocks more {evidence}`measured`. See [Chip revisions](../timing/revisions.md).

### Cost model

| Between registers | Clocks |
|---|---|
| The exponents differ | 35 |
| The numbers are equal | 43 |
| The same exponent, but different fractions | 46 |
| The signs differ | 34 |
| Either is zero | 33 |

{evidence}`modelled` For operands in memory, see [speed](../floating-point/speed.md#operands-in-memory).

## Uses and pitfalls

- **Use the signed conditions:** `BEQ`, `BNE`, `BGT`, `BGE`, `BLT` and `BLE`. {flag}`L` is always cleared, so `BHI` and `BLO` tell you nothing.
- **−0 equals +0.**
- **Don't expect two results to be exactly equal.** Rounding makes them differ in the last place. Test whether the difference is small.
- **To compare with zero,** `CMPF 0, F0` carries a four-byte constant. If the number is in memory, and isn't −0, `CMPQD 0, x` on its bits is much quicker.

## See also

{insn}`Bcond`, {insn}`CMPi`, {insn}`SUBf`, [Floating point](../floating-point/index.md)
