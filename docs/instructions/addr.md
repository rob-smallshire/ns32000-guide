# ADDR: Compute an address

```{instruction} ADDR
```

## Description

`ADDR` works out the address of its source and stores that, instead of what is there. The memory at that address isn't
read {src}`ISR 5-22`. Other processors call this "load effective address".

The source can use any mode that gives an address. A register as the source means the address that the register
holds, so `ADDR R1, R0` copies R1 {src}`ISR 4-17`. See [access classes](../addressing-modes/access-classes.md).

## Examples

```{example} ADDR 4(FP), R0
:values: |
:  FP | H'00001000 | H'00001000
:  R0 | H'AAAAAAAA | H'00001004
The address of a local variable or parameter, to pass to a procedure, say.
```

```{example} ADDR 12(R1)[R2:D], R3
The address of an array element, worked out once for use many times.
```

```{example} ADDR @1000, R0
:values: |
:  R0 | H'AAAAAAAA | H'000003E8
Load the number 1000, in four bytes instead of six.
```

## Timing

```{timings}
- | ADDR 4(R3), R0 | Register relative
- | ADDR @1000, R0 | Absolute
- | ADDR 0(R1)[R2:D], R0 | Scaled index
- | ADDR 0(0(FP)), R0 | Memory relative
- | ADDR 4(R3), TOS | Pushed, even stack
```

We haven't timed it alone, but it appears in the set-up of other tests. Those give 12.5 clocks for a program memory operand
with a four-byte {term}`displacement`, just what fetching its six bytes takes {evidence}`measured`.

### Cost model

Use 0 clocks for the operation in the [shared model](../timing/cost-model.md) {evidence}`modelled`. All the time goes on finding the
address. Nothing is transferred, unless the address itself goes to memory or comes from a pointer there.

## Arithmetic with addresses

`ADDR` is also a three-operand addition that changes no flags:

| To get | Write |
|---|---|
| R1 + 100 in R0 | `ADDR 100(R1), R0` |
| R1 + R2 in R0 | `ADDR 0(R1)[R2:B], R0` |
| R1 + 8 × R2 + 4 in R0 | `ADDR 4(R1)[R2:Q], R0` |
| R0 × 5 in R0 | `ADDR 0(R0)[R0:D], R0` |

See [Multiplying by a constant](muli.md#multiplying-by-a-constant) for what this saves, and a caution about numbers longer than 24
bits on the NS32016.

## Uses and pitfalls

- **It doesn't check anything.** The address needn't exist, or be one the program may use.
- **With [external](../addressing-modes/external.md) mode, the entry must be for a variable.** For a procedure, the link table holds a
  descriptor, and `ADDR` copies that {src}`ISR 5-22`.
- **On an NS32016 Rev. N,** write `ADDR 0(R1)[R2:D], R0`, not `ADDR R1[R2:D], R0`. See
  [the fault](../addressing-modes/scaled-index.md#other-uses).
- **For the address of a bit,** use `CVTP`.

## See also

{insn}`MOVi`, {insn}`ADDQi`, {insn}`INDEXi`, {insn}`CVTP`
