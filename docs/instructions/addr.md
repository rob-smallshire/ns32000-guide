# ADDR: Compute an address

```{instruction} ADDR
```

## Description

`ADDR` works out the address of its source and stores that, instead of what is there. The memory at that address isn't
read {src}`ISR 5-22`. Other processors call this "load effective address".

The source can use any mode that gives an address. An [immediate](../addressing-modes/immediate.md) has none. On a Rev. K, `ADDR` of one gives the address of the byte after the instruction {evidence}`measured`. A register as the source means the address that the register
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
7 modes-addr-relative | ADDR 0(R3), R0 | Register relative
7 modes-addr-absolute | ADDR @buf1, R0 | Absolute, two-byte displacement
7 modes-addr-register | ADDR R3, R0 | A register, for the address it holds
7 modes-addr-index-d | ADDR 0(R3)[R4:D], R0 | Scaled index
7 modes-addr-memory | ADDR 0(0(SB)), R0 | Memory relative
7 modes-addr-external | ADDR EXT(0), R0 | External
7 modes-addr-to-memory | ADDR 0(R3), 4(R3) | To memory
```

It is a quick way to add: most forms take less time than reading one operand from memory.

### Cost model

Use the [shared model](../timing/cost-model.md), with these clocks for the operation {evidence}`modelled`:

```{model-clocks}
ADDR | To a register
ADDR.memory | To memory
index.address | If there is a scaled index, as well
```

Most of the time goes on finding the address. Nothing is transferred, unless the address itself goes to memory or comes from a pointer there.

## Arithmetic with addresses

`ADDR` is also a three-operand addition that changes no flags:

| To get | Write |
|---|---|
| R1 + 100 in R0 | `ADDR 100(R1), R0` |
| R1 + R2 in R0 | `ADDR 0(R1)[R2:B], R0` |
| R1 + 8 × R2 + 4 in R0 | `ADDR 4(R1)[R2:Q], R0` |
| R0 × 5 in R0 | `ADDR 0(R0)[R0:D], R0` |

See [Multiplying by a constant](muli.md#multiplying-by-a-constant) for what this saves. The sum keeps all 32 bits, though the
NS32016 has only 24 address lines {evidence}`measured`.

## Uses and pitfalls

- **It doesn't check anything.** The address needn't exist, or be one the program may use.
- **With [external](../addressing-modes/external.md) mode, the entry must be for a variable.** For a procedure, the link table holds a
  descriptor, and `ADDR` copies that {src}`ISR 5-22`.
- **On an NS32016 Rev. N,** write `ADDR 0(R1)[R2:D], R0`, not `ADDR R1[R2:D], R0`. See
  [the fault](../addressing-modes/scaled-index.md#other-uses).
- **For the address of a bit,** use `CVTP`.

## See also

{insn}`MOVi`, {insn}`ADDQi`, {insn}`INDEXi`, {insn}`CVTP`
