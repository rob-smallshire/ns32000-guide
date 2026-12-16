# Integers longer than 32 bits

A register holds 32 bits. For longer integers, work on one double word at a time, and pass what is left over to
the next. These examples hold a 64-bit number in an even register and the next one, with the low half in the even
register. That is the order `MEIi` and `DEIi` use, and the order of data in memory.

## Adding and subtracting

Start at the low end. `ADDCi` and `SUBCi` bring in the carry or borrow, which {flag}`C` holds between them:

```
        ADDD    R0, R2          ; R3:R2 = R3:R2 + R1:R0
        ADDCD   R1, R3

        SUBD    R0, R2          ; R3:R2 = R3:R2 - R1:R0
        SUBCD   R1, R3
```

Afterwards, C and {flag}`F` apply to the whole 64 bits: C to unsigned numbers, and F to signed ones.

`MOVi`, `MOVQi` and `ADDR` don't change C, so they can go between the two. `ADDQi` can't.

To add a small constant, carry into a zero. For a negative constant, carry into -1 instead:

```
        ADDQD   5, R0           ; R1:R0 = R1:R0 + 5
        ADDCD   0, R1
```

## Negating

`NEGi` sets C unless its source is zero. That is the borrow that the high half needs:

```
        NEGD    R0, R0          ; R1:R0 = -(R1:R0)
        MOVQD   0, R2
        SUBCD   R1, R2          ; 0 - high half - borrow
        MOVD    R2, R1
```

## Comparing

The high halves decide, unless they are equal. The low halves are always unsigned, even in a signed number:

```
        CMPD    R1, R3          ; high halves
        BNE     high
        CMPD    R0, R2          ; low halves
        BHI     greater         ; unsigned: R1:R0 is greater
        BR      not_greater
high:   BGT     greater         ; signed: use BHI for unsigned numbers
        BR      not_greater
```

## Multiplying

`MEID` multiplies two unsigned double words into 64 bits. To multiply a long number by a double word, multiply
each part, and add the high half of one product to the low half of the next. Here R1 points to the lowest double
word, R0 holds how many there are, and R4 is the multiplier:

```
        MOVQD   0, R5           ; nothing carried yet
loop:   MOVD    0(R1), R2
        MEID    R4, R2          ; R3:R2 = this part × R4
        ADDD    R5, R2          ; add what the last part carried
        ADDCD   0, R3           ; this can't overflow
        MOVD    R2, 0(R1)
        MOVD    R3, R5
        ADDQD   4, R1
        ACBD    -1, R0, loop
```

R5 ends up holding the extra double word of the product.

## Dividing

`DEID` divides 64 bits by a double word. Long division works as it does on paper, from the high end down, with each
remainder carried into the next step. The remainder is always less than the divisor, so the quotient always fits. Here
R1 points just past the highest double word, R0 holds how many there are, and R4 is the divisor:

```
        MOVQD   0, R3           ; no remainder yet
loop:   ADDQD   -4, R1
        MOVD    0(R1), R2
        DEID    R4, R2          ; R3 = quotient, R2 = remainder
        MOVD    R3, 0(R1)
        MOVD    R2, R3          ; the remainder leads the next step
        ACBD    -1, R0, loop
```

R3 ends up holding the remainder. With 10 as the divisor, repeating this gives the decimal digits of a long number, lowest
first.

Dividing by a number that is itself longer than a double word takes a fuller algorithm, with `DEID` estimating
each part of the quotient.

## See also

{insn}`ADDCi`, {insn}`SUBCi`, {insn}`MEIi`, {insn}`DEIi`, and [Dividing integers](integer-division.md)
