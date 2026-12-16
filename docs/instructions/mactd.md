# MACTD: Multiply and accumulate twice double

```{instruction} MACTD
```

## Description

`MACTD` multiplies two pairs of signed words, and adds both products to R0 {src}`32GX320DS pdf 104`:

> R0 = R0 + *low*₁ × *low*₂ + *high*₁ × *high*₂

Only the NS32GX320 has it.

## Examples

```{example} MACTD R2, R3
:values: |
:  R2 | H'00020003 | H'00020003
:  R3 | H'00050004 | H'00050004
:  R0 | H'00000064 | H'0000007A
100 + 3 × 4 + 2 × 5 = 122.
```

The sum of the products of two arrays of 64 words:

```
        ADDR    samples, R4
        ADDR    weights, R5
        ADDR    @32, R6
        MOVQD   0, R0
next:   MACTD   0(R4), 0(R5)
        ADDQD   4, R4
        ADDQD   4, R5
        ACBD    -1, R6, next
        BR      done
samples: .blkb  128
weights: .blkb  128
done:
```

## Timing

National gives 11 clocks, if nothing delays it {src}`32GX320DS pdf 111`. We have no chip to time.

## Uses and pitfalls

- **Filter a signal.** The loop above is a filter with 64 coefficients.
- **Don't touch R0 or R1 in the next two instructions.** {insn}`CMULD` explains. The loop is safe, as two additions follow.
- **It can trap,** like {insn}`CMULD`, if {flag}`V` is set.

## See also

{insn}`MULWD`, {insn}`CMACD`, {insn}`DOTf`, {insn}`MEIi`, [Arrays](../guide/arrays.md)
