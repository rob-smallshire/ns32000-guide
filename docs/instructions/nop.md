# NOP: No operation

```{instruction} NOP
```

## Description

`NOP` does nothing, and takes one byte {src}`ISR 5-119`.

## Examples

```{example} NOP
```

## Timing

```{timings}
2 nop | NOP | In a long run of them | 3
```

### Cost model

Use 3 clocks: its decoding, and no more {evidence}`modelled`.

## Uses and pitfalls

- **To patch out an instruction,** replace each of its bytes with `A2`.
- **To align the target of a branch,** it costs 3 clocks each time it is reached. An even target saves at most 4, so it pays only if the code
  before the label rarely falls into it.
- **As a delay it is a poor clock.** The time depends on the memory's speed, and differs on every member of the family.

## See also

{insn}`BR`, {insn}`WAIT`, {insn}`DIA`
