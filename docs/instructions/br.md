# BR: Branch

```{instruction} BR
```

## Description

`BR` goes to another instruction, always. The machine instruction holds the distance from its own first byte to the target, so the
program can be moved in memory without changing it {src}`ISR 5-33`.

In a program, write the target's label. `*+10` also works, meaning 10 bytes on from the start of this instruction.

## Examples

```{example} BR *+10
Skip to the instruction 10 bytes on from this one.
```

```{example} BR *-154
Go back 154 bytes. That is too far for a one-byte displacement.
```

## Timing

```{timings}
3 br | BR *+2 | One-byte displacement | 16
3 br-w | BR (*+3):W | Two-byte displacement | 16
3 br-d | BR (*+5):D | Four-byte displacement | 16
```

National's own entry for `BR` seems to be a misprint. It repeats the `CASEi` entry, and allows for an operand that `BR` doesn't have
{src}`ISR B-6`. The figures above are its ones for a conditional branch that is taken, which is what `BR` turned out to match.

### Cost model

Use 11 clocks for the execution, and add the [refill](../timing/cost-model.md#branches) {evidence}`modelled`. A four-byte displacement takes
one more fetch, about 4 clocks.

## Uses and pitfalls

- **Distance hardly matters.** A one-byte {term}`displacement` reaches from -64 to 63, and a two-byte one about 8 KB either way. The
  assembler picks the shortest that will do. See [displacements](../encoding/displacements.md).
- **To reach an address held in a register or in memory,** use `JUMP`.
- **On the NS32016, keep to the first 16 MB.** A Rev. K given a four-byte displacement that led past it wrapped round to the beginning
  {evidence}`measured`. National leaves that undefined.

## See also

{insn}`Bcond`, {insn}`JUMP`, {insn}`CASEi`, {insn}`BSR`
