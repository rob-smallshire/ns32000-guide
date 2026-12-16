# Comparing, branching and looping

Decisions take two instructions: one to set the flags, and one to act on them. Loops have an instruction of their own.

## Compare, then branch

`CMPi` compares two operands, and `CMPQi` compares a small constant with an operand. The branch after it reads in the order of the source:

```
        CMPD    R0, R1
        BGT     bigger          ; if R0 > R1
        CMPQB   5, 0(R2)
        BEQ     found           ; if the byte at R2 is 5
```

Choose the condition by what the numbers are. Addresses, sizes and characters are unsigned: use `BHI`, `BHS`, `BLO` and `BLS`. For signed numbers
use `BGT`, `BGE`, `BLT` and `BLE`. `BEQ` and `BNE` suit both. The full list is at {insn}`Bcond`.

**Arithmetic doesn't set the flags that these conditions test.** `ADDi`, `SUBi` and `ANDi` leave {flag}`Z` and {flag}`N` as they were, so
compare the result with zero first:

```
        ANDD    R1, R0
        CMPQD   0, R0
        BEQ     none
```

## Other things to test

| To test | Write |
|---|---|
| one bit | `TBITi`, then `BFS` if it is 1, or `BFC` if 0 |
| signed overflow after adding or subtracting | `BFS` or `BFC` |
| a carry, a borrow, or unsigned overflow | `BCS` or `BCC` |
| whether a number is in a range | `CHECKi`, then `BFS` if it isn't |
| whether a string instruction found its character | `BFS` or `BFC` |

## A range with one branch

To see whether R0 lies from 10 to 20, subtract 10 and compare as unsigned numbers. Anything below 10 becomes a very large number:

```
        ADDR    -10(R0), R1     ; R1 = R0 - 10, with no flags disturbed
        CMPD    R1, 10
        BHI     outside
```

## Loops

A loop that tests first, like `while`, is best written with its test at the end, and one branch to reach it:

```
        BR      test
body:   ADDD    R1, R0
        ADDQD   1, R1
test:   CMPD    R1, R2
        BLT     body
```

Each pass then takes one branch, not two. That matters, because a branch costs about 17 clocks if it is taken, and 7 if it isn't.

For a known number of passes, count down with `ACBi`:

```
loop:   ADDD    R1, R2
        ACBD    -1, R0, loop    ; R0 = R0 - 1; again unless it is 0
```

It saves three bytes and about 7 clocks a pass against separate instructions, and it needs no comparison. Check beforehand that the count isn't zero, or the loop
will run 2³² times.

Counting up also works, if the counter starts at minus the number of passes. It can then index an array forwards, from a base that points just past the end:

```
        ADDR    0(R1)[R0:D], R3 ; the end of an array of R0 double words at R1
        NEGD    R0, R0
        MOVQD   0, R2
loop:   ADDD    0(R3)[R0:D], R2
        ACBD    1, R0, loop
```

## Many ways at once

For more than three or four cases that are numbered together, use `CASEi` with a table. It takes the same time however many there are. See its page for an
example.

## Without branching

A taken branch makes the processor throw away the instructions it has fetched. Often there is a way to avoid one:

- `Scondi` turns a condition into 0 or 1, for `ANDi` and `ORi` to combine.
- `ABSi` gives an absolute value.
- Arrange a test so that the common case falls through.

## See also

{insn}`CMPi`, {insn}`Bcond`, {insn}`ACBi`, {insn}`CASEi`, {insn}`CHECKi`, {insn}`Scondi`, [cost model](../timing/cost-model.md#branches)
