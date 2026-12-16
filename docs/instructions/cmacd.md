# CMACD: Complex multiply and accumulate double

```{instruction} CMACD
```

## Description

`CMACD` multiplies two complex numbers as {insn}`CMULD` does, and adds the product to R0 and R1 {src}`32GX320DS pdf 103`. Each operand has its real part in the low word, and its imaginary part in the high word.

> R0 = R0 + *real*₁ × *real*₂ − *imaginary*₁ × *imaginary*₂
>
> R1 = R1 + *real*₁ × *imaginary*₂ + *imaginary*₁ × *real*₂

Only the NS32GX320 has it.

## Examples

```{example} CMACD R2, R3
:values: |
:  R2 | H'00020003 | H'00020003
:  R3 | H'00050004 | H'00050004
:  R0 | H'00000064 | H'00000066
:  R1 | H'00000000 | H'00000017
(3 + 2i) × (4 + 5i) = 2 + 23i. The sum was 100.
```

## Timing

National gives 12 clocks, if nothing delays it {src}`32GX320DS pdf 110`. We have no chip to time.

## Uses and pitfalls

- **Filter a complex signal.** Clear R0 and R1, and repeat it for each pair of values.
- **Don't touch R0 or R1 in the next two instructions.** {insn}`CMULD` explains.
- **It can trap,** like {insn}`CMULD`.

## See also

{insn}`CMULD`, {insn}`MACTD`, {insn}`MULWD`, {insn}`DOTf`
