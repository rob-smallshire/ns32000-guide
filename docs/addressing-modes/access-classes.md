# Access classes

An instruction uses each general operand in one of five ways, its *access class*. Most addressing modes mean the same in all
of them. Three don't: register, immediate and top of stack.

| Access class | What the instruction does | Register, `R3` | Immediate | Top of stack |
|---|---|---|---|---|
| `read` | Reads the operand | The register | Allowed | Pops |
| `write` | Writes it, without reading it | The register | Not defined | Pushes |
| `rmw` | Reads it, then writes it | The register | Not defined | In place |
| `addr` | Uses only its address | Memory that R3 points to | Not defined | In place |
| `regaddr` | Uses its address, or the register itself | The register | Not defined | In place |

Source: {src}`ISR 4-4, 4-5`. The panel at the head of each instruction's page gives the class of each operand, in the Access
column.

Under a [scaled index](scaled-index.md), every operand counts as `addr`. That is why `R3[R1:D]` uses R3 as a
pointer.

## Examples

| Instruction | Operand | Class | So |
|---|---|---|---|
| `MOVD TOS, R0` | `TOS` | `read` | it pops |
| `NEGD TOS, TOS` | both | `read`, then `write` | it pops, then pushes the result |
| `ADDD R1, TOS` | `TOS` | `rmw` | the top of the stack changes in place |
| `JUMP R3` | `R3` | `addr` | it jumps to the address that R3 holds |
| `SBITD R1, R0` | `R0` | `regaddr` | it sets a bit in R0 itself |

`regaddr` belongs to the bit and bit field instructions. In a register they work on its 32 bits. In memory they can
reach bits far beyond the address they are given.

## See also

[Register](register.md), [immediate](immediate.md), [top of stack](top-of-stack.md), [Codes of the addressing modes](../encoding/modes.md), [Choosing an addressing mode](../guide/choosing-modes.md)
