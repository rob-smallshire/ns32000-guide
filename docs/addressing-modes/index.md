# Addressing modes

Most NS32000 operands are *general*: the same set of modes is open to each of them, whatever the
instruction. {insn}`ADDi`, for example, can add one memory location straight to another.

| Mode | Syntax | Operand |
|---|---|---|
| Register | `R3`, `F2` | The register itself |
| Immediate | `1234` | A value in the instruction |
| Absolute | `@H'8000` | At a fixed address |
| [Register relative](register-relative.md) | `8(R3)` | At a register plus a displacement |
| Memory space | `8(FP)`, `8(SP)`, `8(SB)`, `*+8` | At a dedicated register plus a displacement |
| Memory relative | `4(8(FP))` | Through a pointer in memory |
| External | `EXT(2)+4` | Through the module's link table |
| Top of stack | `TOS` | On the stack, pushed or popped |
| Scaled index | `8(R3)[R1:D]` | At any of the above memory modes, plus a register times 1, 2, 4 or 8 |

```{toctree}
:hidden:
register-relative
```
