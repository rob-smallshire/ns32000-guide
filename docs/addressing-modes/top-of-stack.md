# Top of stack

The operand is on top of the stack, and is popped or pushed as the instruction needs.

| Syntax | Encoding | Extra bytes |
|---|---|---|
| `TOS` | `10111` | None |

What happens depends on how the instruction uses the operand {src}`ISR 4-24`:

| The instruction | Effect on the stack | Example |
|---|---|---|
| Reads it | **Popped.** SP then goes up by its length | `MOVD TOS, R0` |
| Writes it | **Pushed.** SP first goes down by its length | `MOVD R0, TOS` |
| Reads and then writes it | Changed in place | `ADDD R0, TOS` |
| Uses its address | Neither | `ADDR TOS, R0` |

So there are no push or pop instructions. `MOVi` does both, and other instructions can push a result or pop an operand
as they work.

## A stack machine

With `TOS` for both operands, the source is popped first, and the destination is then the new top
{src}`ISR 4-24`. That is how a stack machine adds:

```{example} ADDD TOS, TOS
Replace the top two double words with their sum.
```

A compiler can translate an expression straight into such instructions, though they are slower than using registers.

## Cost

```{timings}
3 m-tos | MOVD R1, TOS; MOVD TOS, R0 | A push and a pop together | 26
7 modes-pushd | MOVD R1, TOS | A push alone
7 modes-popd | MOVD TOS, R0 | A pop alone
7 modes-pushd-odd | MOVD R1, TOS | A push, if SP is odd
7 modes-tos-rmw | ADDD R1, TOS | Changed in place
3 m-pair | MOVD R1, R2; MOVD R2, R0 | Through a register instead | 6
```

In the [cost model](../timing/cost-model.md#operands), the address takes 5 clocks for a pop and 4 for a push, besides moving the
data. The pair in the table is quicker than its parts: a push and then a pop straight after it save 4 clocks.

## Uses and pitfalls

- **Keep the stack even.** Pushing a byte moves SP by 1, and leaves every later word and double word at an odd
  address, which costs a {term}`bus cycle` each. Push a byte as a double word: `MOVZBD R0, TOS`.
- **To look without popping,** use `0(SP)`.
- **Under a [scaled index](scaled-index.md), `TOS` neither pushes nor pops.** Only its address is used.
- **For several registers,** `SAVE` and `RESTORE` take fewer bytes than separate pushes.
- **The NS32016 Rev. N shifts wrongly** with `TOS` as the destination of `LSHW`, `LSHD`, `ASHW` or `ASHD`. National advises
  `0(SP)` instead {src}`UI85 pdf 3`. The Rev. K we tested got it right
  in 2,000 tries of each form {evidence}`measured`.

## See also

[Memory space](memory-space.md), [access classes](access-classes.md), {insn}`SAVE`, {insn}`ADJSPi`, {insn}`MEIi`
