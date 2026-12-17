# CASE*i*: Case branch

```{instruction} CASEi
```

## Description

`CASEi` adds its operand to the program counter, as a signed number. With an operand taken from a table, it chooses one of many places to go:
the `switch` or `case` statement of a high-level language {src}`ISR 5-35`.

Each entry in the table is the distance from the first byte of the `CASEi` itself to one of the places. The table usually follows the
instruction, and [scaled indexing](../addressing-modes/scaled-index.md) picks the entry.

## Examples

```{example} CASEB *+4[R7:B]
The table starts 4 bytes on, straight after this instruction. R7 chooses the entry.
```

A choice between three cases, with the number checked first:

```
        CMPD    R0, 2
        BHI     default         ; unsigned, so negative numbers go too
choose: CASEW   table[R0:W]
table:  .word   zero - choose, one - choose, two - choose
zero:   MOVQD   1, R1
        BR      done
one:    MOVQD   3, R1
        BR      done
two:    MOVQD   5, R1
        BR      done
default:
        MOVQD   -1, R1
done:
```

## Timing

```{timings}
3 case | CASEB *+4[R1:B] | Byte table in program memory | 30
7 calls-casew-table | CASEW t[R5:W] | Word table | –
7 calls-cased-table | CASED t[R5:D] | Double-word table | –
7 calls-cased-register | CASED R2 | Register, any length | –
```

### Cost model

Use the [shared model](../timing/cost-model.md), with these clocks for the operation, and add the [refill](../timing/cost-model.md#branches) {evidence}`modelled`:

```{model-clocks}
CASEi.before | From memory
CASEi.register | From a register
```

## Uses and pitfalls

- **Check the index first.** An index outside the table takes whatever follows it as a distance.
- **For cases that don't start at zero,** `CHECKi` tests the range and subtracts the lower bound in one instruction, ready for `CASEi`.
- **Byte entries reach 127 bytes forward.** Use `CASEW` and a table of words for longer code. Double words are never needed for code
  within 32 KB.
- **In old code, look for the table.** A `CASEi` is almost always followed by data, not instructions, and a disassembler that doesn't know this
  will go astray. The smallest positive entry usually shows where the table ends {evidence}`inferred`.

## See also

{insn}`CHECKi`, {insn}`JUMP`, {insn}`BR`, [Program memory](../addressing-modes/memory-space.md), [Disassembling an old program](../software/disassembling.md)
