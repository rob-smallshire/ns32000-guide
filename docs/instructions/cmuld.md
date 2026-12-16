# CMULD: Complex multiply double

```{instruction} CMULD
```

## Description

`CMULD` multiplies two complex numbers {src}`32GX320DS pdf 103`. Each operand is a double word. Its low word is the real part and its high word the imaginary part, both signed.

The result always goes to R0 and R1, 32 bits each:

> R0 = *real*₁ × *real*₂ − *imaginary*₁ × *imaginary*₂
>
> R1 = *real*₁ × *imaginary*₂ + *imaginary*₁ × *real*₂

Only the NS32GX320 has it. That chip was meant for modems, fax and voice, which are full of such sums.

## Examples

```{example} CMULD R2, R3
:values: |
:  R2 | H'00020003 | H'00020003
:  R3 | H'00050004 | H'00050004
:  R0 | H'AAAAAAAA | H'00000002
:  R1 | H'AAAAAAAA | H'00000017
(3 + 2i) × (4 + 5i) = 2 + 23i.
```

## Timing

National gives 12 clocks, if nothing delays it {src}`32GX320DS pdf 110`. We have no chip to time.

## Uses and pitfalls

- **Don't touch R0 or R1 in the next two instructions.** The result is undefined, unless one of these is true {src}`32GX320DS pdf 103`:
  - The next instruction is another `CMULD`, {insn}`CMACD` or {insn}`MACTD` that doesn't have R0 or R1 as a source.
  - A serializing operation comes first, such as {insn}`LPRi` to the PSR or an interrupt.
- **It can trap.** If {flag}`V` is set and the sum overflows, it causes {trap}`OVF`.

## See also

{insn}`CMACD`, {insn}`MACTD`, {insn}`MULWD`, {insn}`DOTf`
