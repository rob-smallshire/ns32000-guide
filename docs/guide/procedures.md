# Procedures and stack frames

The NS32000 has instructions for each part of a procedure call in a language such as Pascal or C: passing arguments, saving registers, making room for
local variables, and undoing it all.

| Step | Who | Instruction |
|---|---|---|
| Push the arguments | Caller | `MOVD` to `TOS`, or any other instruction that can write there |
| Call | Caller | `BSR`, or `CXP` for another [module](../architecture/modules.md) |
| Make a frame and save registers | Procedure | `ENTER` |
| Restore registers and remove the frame | Procedure | `EXIT` |
| Return, and discard the arguments | Procedure | `RET`, or `RXP` after `CXP` |

## An example

This function has two arguments, *a* and *b*, and one local variable. It returns its result in R0:

```
        MOVD    R5, TOS         ; push a
        MOVQD   7, TOS          ; push b
        BSR     product
        BR      done

product:
        ENTER   [R3, R4], 4     ; one local variable, and two registers to save
        MOVD    12(FP), R3      ; a
        MOVD    8(FP), R4       ; b
        MULD    R3, R4
        MOVD    R4, -4(FP)      ; the local variable
        MOVD    -4(FP), R0      ; the result
        EXIT    [R3, R4]
        RET     8               ; discard two arguments
done:
```

## The frame

After `ENTER`, the stack looks like this. FP stays still until `EXIT`, however much is pushed, so everything has a fixed place:

```{memory-picture} Higher addresses are at the top, and each box is a double word
12(FP) | a, the first argument pushed | operand0
8(FP) | b, the last argument pushed | operand0
4(FP) | return address | operand3
0(FP) | the caller's FP | operand3
-4(FP) | local variable | operand2
-8(FP) | R3, saved | operand1
0(SP) | R4, saved | operand1
```

Arguments start at `8(FP)` after `BSR` or `JSR`. After `CXP` or `CXPD` they start at `12(FP)`, because the caller's MOD is also on the stack.

Each frame begins with the address of the one before. So FP is the head of a chain through every procedure that hasn't returned yet. A debugger
follows it to show who called whom, and so can you, when working out what an old program was doing.

## Conventions

The hardware fixes only what the instructions do. The rest is agreement between compilers, and differs between systems:

- **Where the result goes.** R0 is usual for integers, and F0 for floating point {evidence}`inferred`.
- **Which registers a procedure may change.** `ENTER` makes it cheap to save the rest.
- **The order of the arguments.** Pushed first to last, the last is nearest FP. C compilers push them last to first, so that the first is always
  at `8(FP)`, however many there are.
- **Who discards the arguments.** `RET` can do it for nothing. Where the number of arguments varies, the caller has to, with `ADJSPi`.

## What it costs

| | Clocks |
|---|---|
| `BSR` and `RET` | 52 |
| `CXP` and `RXP` | 98 |
| `ENTER` and `EXIT` with no registers | 48 |
| … with *n* registers | about 64 + 24*n* |
| Pushing an argument from a register | about 16 |

{evidence}`measured`

So a call with a frame costs at least 100 clocks, as much as a multiplication. In a small procedure that is called often, you can save half of that by leaving out the
frame, and passing arguments in registers:

```
        MOVD    R5, R0
        MOVQD   7, R1
        BSR     quick
        BR      done
quick:  MULD    R1, R0
        RET     0
done:
```

Without a frame, stack memory mode can still reach arguments: `4(SP)` is the last one pushed. Any push in the procedure moves SP, and so changes the
distance.

## Arrays and large local variables

Local variables start with whatever the stack held before. `ENTER` makes room but doesn't clear it. A local array is reached with
[scaled indexing](../addressing-modes/scaled-index.md), as in `-40(FP)[R0:D]`. Its address, to pass to another procedure, comes from
`ADDR -40(FP), TOS`.

## Procedures within procedures

In Pascal, a procedure inside another can use the outer one's variables. The inner one needs the outer one's frame, so its caller passes
that as a hidden argument. [Memory relative](../addressing-modes/memory-relative.md) mode then reaches an outer variable in one step. With the outer
frame's address at `8(FP)`, the outer variable at -4 is `-4(8(FP))`.

## See also

{insn}`ENTER`, {insn}`EXIT`, {insn}`BSR`, {insn}`RET`, {insn}`SAVE`, {insn}`ADJSPi`, [Modules](../architecture/modules.md),
[Top of stack](../addressing-modes/top-of-stack.md)
