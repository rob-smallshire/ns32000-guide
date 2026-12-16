# MULWD: Multiply word to double

```{instruction} MULWD
```

## Description

`MULWD` multiplies two signed 16-bit numbers, and gives all 32 bits of the product {src}`32GX320DS pdf 103`. The destination's lower word is one of them, and its upper word is ignored. The product always fits.

Only the NS32GX320 has it.

## Examples

```{example} MULWD R1, R0
:values: |
:  R1 | H'0000FFFE | H'0000FFFE
:  R0 | H'00000007 | H'FFFFFFF2
−2 × 7 = −14.
```

## Timing

National gives 6 clocks, if nothing delays it {src}`32GX320DS pdf 111`. {insn}`MULi` takes 11 for double words. We have no chip to time.

## Uses and pitfalls

- **On other processors,** extend both with {insn}`MOVXiD`, and use `MULD`.
- **For unsigned numbers** use {insn}`MEIi`.

## See also

{insn}`MULi`, {insn}`MEIi`, {insn}`MACTD`, {insn}`CMULD`, {insn}`MOVXiD`
