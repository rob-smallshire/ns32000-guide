# Dividing integers

The NS32000 has five instructions for dividing integers. They differ in how they round, whether the
numbers have signs, and what they give back.

| Instruction | Numbers | Gives | Rounds |
|---|---|---|---|
| `QUOi` | Signed | Quotient | Towards zero |
| `REMi` | Signed | Remainder | Towards zero |
| `DIVi` | Signed | Quotient | Down |
| `MODi` | Signed | Remainder | Down |
| `DEIi` | Unsigned | Both | Down, which is also towards zero |

Use them in pairs: `QUOi` with `REMi`, and `DIVi` with `MODi`. Within a pair, quotient × divisor + remainder gives
back the dividend.

## When the pairs differ

They agree unless the signs differ and the division isn't exact:

| Dividend ÷ divisor | `QUO` | `REM` | `DIV` | `MOD` |
|---|---|---|---|---|
| 7 ÷ 3 | 2 | 1 | 2 | 1 |
| -7 ÷ 3 | -2 | -1 | -3 | 2 |
| 7 ÷ -3 | -2 | 1 | -3 | -2 |
| -7 ÷ -3 | 2 | -1 | 2 | -1 |
| -6 ÷ 3 | -2 | 0 | -2 | 0 |

- `REMi` has the sign of the dividend.
- `MODi` has the sign of the divisor.

C (since 1999), Java and Fortran use the first pair for `/` and their remainder. Python's `//` and `%` use the second. The
choice can help to identify the compiler behind an old program.

## Unsigned numbers

Only `DEIi` treats its operands as unsigned. It divides a double-length number, so clear the high half first:

```
        MOVQD   0, R1           ; the dividend is in R0
        DEID    R2, R0          ; quotient in R1, remainder in R0
```

The signed instructions give the same answer if both numbers are below 2³¹, or below 2⁷ for a byte or 2¹⁵ for a word.

## Powers of two

A division takes over 100 clocks for a double word. A shift or `ANDi` takes far fewer, and can replace one by a
constant power of two, 2*ⁿ*:

| To get | Signed | Unsigned |
|---|---|---|
| Quotient, rounded down | `ASHi` by -*n* | `LSHi` by -*n* |
| Remainder, rounded down | `ANDi` with 2*ⁿ* - 1 | `ANDi` with 2*ⁿ* - 1 |

To round towards zero, as `QUOi` does, add 2*ⁿ* - 1 to a negative dividend before you shift. For R0 ÷ 8:

```
        CMPQD   0, R0
        BLE     shift           ; zero or positive
        ADDQD   7, R0
shift:  ASHD    -3, R0
```

## How long they take

For a double word, between registers {evidence}`measured`:

| Instruction | Clocks |
|---|---|
| `DEID` | 109 to 110 |
| `QUOD` | 123 to 127 |
| `REMD` | 128 to 130 |
| `DIVD` | 128 to 138 |
| `MODD` | 124 to 141 |

For the signed instructions, a word takes about 32 clocks fewer and a byte about 48 fewer. The signs of the operands choose the figure
within each range, and so does whether the division is exact, for `DIVi` and `MODi`. The size of the numbers makes almost no
difference. Each instruction's page has the details.

If you need both the quotient and the remainder, `DEIi` gives them together. For signed numbers, divide once, then
multiply back and subtract. With the dividend in R0 and the divisor in R1:

```
        MOVD    R0, R2
        QUOD    R1, R2          ; quotient
        MOVD    R2, R3
        MULD    R1, R3
        SUBD    R3, R0          ; remainder
```

That takes about 225 clocks, against 260 for `QUOD` and `REMD` {evidence}`modelled`.

## What can go wrong

Dividing by zero
: Causes Trap ({trap}`DVZ`) in all five. The destination keeps its old value {src}`ISR 3-6`, and the flags don't change {evidence}`measured`.

The most negative number ÷ -1
: The quotient is one too large to represent. The NS32016 doesn't report it. On a Rev. K, `QUOi` and `DIVi` leave the dividend as it was, and `REMi` and `MODi` give 0 {evidence}`measured`. Later processors trap if the {flag}`V` flag is
  set.

A quotient too long for `DEIi`
: This happens when the high half of the dividend isn't less than the divisor. Again, only later processors can report it.
  A Rev. K usually keeps the low half of the quotient and gives the right remainder, but not always {evidence}`measured`. See {insn}`DEIi`.
