# Addressing modes

Most NS32000 operands are *general*: the same set of modes is open to each of them, whatever the
instruction. {insn}`ADDi`, for example, can add one memory location straight to another.

| Mode | Syntax | Operand |
|---|---|---|
| {anchor}`mode-register`Register | `R3`, `F2` | The register itself |
| {anchor}`mode-immediate`Immediate | `1234` | A value in the instruction |
| {anchor}`mode-absolute`Absolute | `@H'8000` | At a fixed address |
| [Register relative](register-relative.md) | `8(R3)` | At a register plus a displacement |
| {anchor}`mode-memory-space`Memory space | `8(FP)`, `8(SP)`, `8(SB)`, `*+8` | At a dedicated register plus a displacement |
| {anchor}`mode-memory-relative`Memory relative | `4(8(FP))` | Through a pointer in memory |
| {anchor}`mode-external`External | `EXT(2)+4` | Through the module's link table |
| {anchor}`mode-top-of-stack`Top of stack | `TOS` | On the stack, pushed or popped |
| {anchor}`mode-scaled-index`Scaled index | `8(R3)[R1:D]` | At any of the above memory modes, plus a register times 1, 2, 4 or 8 |

```{toctree}
:hidden:
register-relative
```
