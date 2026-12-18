# SCALB*f*: Scale by a power of two

```{instruction} SCALBf
```

## Description

`SCALBf` multiplies the destination by a power of two. The source gives the power, as a floating-point number. Only its whole part counts {src}`ISM21 5-149`.

It needs an NS32381 or later.

## Examples

```{example} SCALBF F3, F2
:values: |
:  F3 | H'418C0000 (17.5) | H'418C0000 (17.5)
:  F2 | H'C2250000 (-41.25) | H'CAA50000 (-5406720.0)
Multiply by 2 to the power 17.
```

## Timing

On an NS32381, National gives 49 clocks, once the FPU has its operands {src}`32381DS pdf 29`. `MULF` takes 31, so multiplying by a known constant is quicker.

## Uses and pitfalls

- **Use it when the power is worked out as the program runs.** It is the last step of an exponential function.
- **Test for zero first.** On an NS32381 Rev. B or B2, scaling zero by a power between −1 and 1 stops the machine {src}`BUGS89 pdf 78, 80`.
- **On an NS32081,** build the power of two by adding to the exponent of 1.0, and multiply by that. See [floating-point programs](../guide/floating-point.md).

## See also

{insn}`LOGBf`, {insn}`MULf`
