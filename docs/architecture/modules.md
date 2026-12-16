# Modules

A *module* is a part of a program that was compiled on its own. It has its own code, its own static variables and its own list of what it uses from
elsewhere. On most processors modules exist only until the program is linked. The NS32000 keeps them while the program runs, and has instructions to move
between them.

The gain is that a module can be placed anywhere in memory, even in ROM, without changing its code. Only the tables that lead to it need
filling in.

## The pieces

```{memory-picture} A module descriptor, 16 bytes. The MOD register holds its address
MOD + 12 | reserved | reserved
MOD + 8 | program base: where the module's code starts | operand2
MOD + 4 | link base: where its link table starts | operand1
MOD | static base: where its static variables start | operand0
```

- The **module table** holds a descriptor for every module {src}`ISR 2-21`. "Table" is a loose word, as the descriptors needn't be together.
- The **link table** of each module lists the outside things it uses. An entry is four bytes {src}`ISR 2-23`.
- The **SB register** holds the current module's static base, copied from its descriptor.

A link table's entry for a variable is just its address:

```{bit-fields} Link table entry for a variable
address of the variable | 32 | operand0
```

For a procedure it is a *procedure descriptor*:

```{bit-fields} Link table entry for a procedure: a procedure descriptor
offset from its module's program base | 16 | operand1
address of its module descriptor | 16 | operand0
```

Nothing in the table says which kind an entry is. The instruction that uses it has to know.

## Using them

| To reach | Use |
|---|---|
| This module's own static variables | `4(SB)`, [memory space](../addressing-modes/memory-space.md) |
| A variable in another module | `EXT(n)`, [external mode](../addressing-modes/external.md) |
| A procedure in this module | `BSR` |
| A procedure in another module | `CXP EXT(n)` |
| A procedure in any module, through a pointer | `CXPD` |

A call to another module changes MOD, SB and PC together, so the procedure finds its own link table and variables:

```{memory-picture} From CXP EXT(1) to the procedure
MOD + 4 | 1. the caller's link base | operand1
link base + 4 | 2. entry 1: a procedure descriptor | operand1
new MOD | 3. the new SB | operand0
new MOD + 8 | 4. the new program base, to which the offset is added | operand2
```

`RXP` restores MOD from the stack, and SB from the caller's descriptor.

Trap and interrupt handlers are reached in the same way. The [dispatch table](traps.md#the-dispatch-table) is a table of procedure descriptors, so each handler runs in a
module of its own choosing.

## Limits

- **Descriptors must lie in the first 64 KB of memory,** as MOD has 16 bits. That allows up to 4,096 of them
  {src}`ISR 2-21`.
- **An entry point can be at most 64 KB from its program base.** The code can be longer.

## Doing without

A program can ignore all this. If it is linked as one piece, it can use `BSR` and [absolute](../addressing-modes/absolute.md) or
[program memory](../addressing-modes/memory-space.md) modes for everything. MOD and SB still need care in two cases:

- A trap or interrupt pushes MOD and its return reloads it, so MOD must always point to a descriptor whose first double word is the right SB.
- An operating system may start the program with MOD and SB set for its own purposes.

`CXP` and `RXP` take about twice as long as `BSR` and `RET` {evidence}`measured`, and external mode more than twice as long as register relative.

## In later processors

The NS32532 can do without modules for traps. With the DE bit set in CFG, its dispatch table holds plain addresses, and MOD isn't touched
{src}`32532DS pdf 33, 35`. That is quicker, but the handler can't then use `CXP`, external mode or SB, because they still belong to the
interrupted program.

## See also

{insn}`CXP`, {insn}`CXPD`, {insn}`RXP`, {insn}`LPRi`, [External mode](../addressing-modes/external.md),
[Procedures and stack frames](../guide/procedures.md)
