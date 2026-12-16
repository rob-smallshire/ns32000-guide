# Floating-point programs

Read [floating point](../floating-point/index.md) first for the formats and registers.

## Getting started

The instructions look like those for integers. Give each the suffix `F` for single precision or `L` for double, and use F0 to F7:

```
        MOVF    4(SB), F0       ; celsius
        MULF    1.8, F0
        ADDF    32.0, F0
        MOVF    F0, 8(SB)       ; fahrenheit
```

Constants go straight into an instruction. Each takes four bytes, or eight for a double. If a program uses one often, keep it in a register.

## Mixing with integers

A number must be converted before it can be used with the other kind. The average of R1 integers, from R2 on:

```
        MOVQD   0, R0
        MOVD    R1, R3
loop:   ADDD    0(R2), R0
        ADDQD   4, R2
        ACBD    -1, R3, loop
        MOVDF   R0, F0          ; the sum
        MOVDF   R1, F1          ; how many
        DIVF    F1, F0
```

Add as integers for as long as you can. `ADDD` takes 4 clocks between registers, and `ADDF` 50 or more.

To convert back, choose by what should happen to the fraction: {insn}`ROUNDfi`, {insn}`TRUNCfi` or {insn}`FLOORfi`.

## Comparing

{insn}`CMPf` sets the ordinary flags, and the ordinary signed branches test them.

```
        CMPF    F0, 100.0
        BGT     too_hot
```

Don't test for exact equality after arithmetic. 0.1 has no exact form in binary, so ten of them don't make 1.

## Adding a list

Keep the running total in a register, and in double precision. That costs very little, and loses far less in rounding. With R0 singles at R1:

```
        MOVL    0.0, F0
loop:   MOVFL   0(R1), F2
        ADDL    F2, F0
        ADDQD   4, R1
        ACBD    -1, R0, loop
        MOVLF   F0, F0
```

## Polynomials

To work out *a*x³ + *b*x² + *c*x + *d*, don't raise *x* to powers. Start from *a*, and repeatedly multiply by *x* and add the next coefficient. This is Horner's method.
With *x* in F1, R0 further coefficients to use, and R1 pointing to the first of all:

```
        MOVF    0(R1), F0
loop:   ADDQD   4, R1
        MULF    F1, F0
        ADDF    0(R1), F0
        ACBD    -1, R0, loop
```

An NS32381 can do both steps with {insn}`POLYf`.

Sines, exponentials and logarithms are done this way. First bring *x* into a small range, and then use a polynomial that fits well there.

## Square root

Only the NS32580 has an instruction for it. Elsewhere, use Newton's method. If *y* is a guess at the square root of *x*, then the average of *y* and *x* ÷ *y* is a much better one.

The first guess comes from the bits of the number. Halving them roughly halves the exponent, which is nearly the square root. For a positive single in F0:

```
        MOVF    F0, TOS
        MOVD    TOS, R0
        LSHD    -1, R0
        ADDD    H'1FBB4F2E, R0  ; the guess is within 4%
        MOVD    R0, TOS
        MOVF    TOS, F1
        MOVQD   3, R0
loop:   MOVF    F0, F2          ; y = (y + x / y) / 2
        DIVF    F1, F2
        ADDF    F2, F1
        MULF    0.5, F1
        ACBD    -1, R0, loop
        MOVF    F1, F0
```

Each step roughly doubles the number of correct digits, so three are enough for a single. Use a fourth, in double precision, for a double. Zero must be dealt with separately.

It takes about 750 clocks {evidence}`modelled`.

## Multiplying by a power of two

Add to the exponent field. For a single in memory at R1, this multiplies by 8:

```
        ADDD    H'01800000, 0(R1)       ; 3 in the exponent field
```

That takes around 25 clocks. But it goes badly wrong if the number is zero, or if the answer is out of range.

## Passing numbers to procedures

There is no rule in the hardware. A common choice is to push arguments on the stack like integers, and return the result in F0.

```
        MOVL    F2, TOS         ; push a double
        BSR     cube
        ADJSPB  -8
        BR      done

cube:   MOVL    4(SP), F0
        MULL    F0, F0
        MULL    4(SP), F0
        RET     0
done:
```

## Making it quicker

- **Keep numbers in registers.** Loading a double takes 59 clocks, only a little less than multiplying it.
- **Multiply instead of dividing.** If you divide by the same number many times, work out its reciprocal once.
- **Use integers** where a fixed scale will do. Counting money in pence, or positions in 1/256ths of a pixel, avoids floating point altogether.
- **Don't expect overlap.** The NS32016 waits for the FPU.

[Speed](../floating-point/speed.md) has all the figures.

## See also

[Floating point](../floating-point/index.md), {insn}`CMPf`, {insn}`MOVif`, [Arrays](arrays.md), [Cost model](../timing/cost-model.md)
