# MOV*i*: Move

```{instruction} MOVi
```

## Description

`MOVi` copies the source to the destination. It covers what other processors split into load, store
and push instructions, because either operand can be a register, memory or the top of the stack.

No flags change, so you can move data between a comparison and the branch that depends on it.

`MOVB` and `MOVW` change only the low part of a destination register. They don't clear or extend
the rest. Use {insn}`MOVZiD` or {insn}`MOVXiD` when you need the whole register to hold the value.

## Examples

```{example} MOVD R0, 8(SB)
:values: |
:  R0 | H'12345678 | H'12345678
:  8(SB) | H'00000000 | H'12345678
Store a register in a static variable. In memory the bytes run `78 56 34 12`: the least significant
byte has the lowest address.
```

```{example} MOVW H'1234, R0
:values: |
:  R0 | H'AAAAAAAA | H'AAAA1234
Load a constant. Inside an *instruction* the constant is stored most significant byte first, as
`12 34`. That is the opposite of data, and easy to trip over when reading a memory dump.
```

```{example} MOVD R0, TOS
Push a register. `MOVD TOS, R0` pops it again.
```

## Timing

```{timings}
2 movd-rr | MOVD R1, R0 | Registers | 3
3 m-immb | MOVB 5, R0 | Byte immediate | 7
3 m-immd | MOVD H'12345678, R0 | Double-word immediate | 7
3 m-relb0 | MOVB 0(R3), R0 | Byte from memory | 11
3 m-rel0 | MOVD 0(R3), R0 | Double word from memory, even address | 15
3 m-rel1 | MOVD 1(R3), R0 | Double word from memory, odd address | 19
3 base-ma | MOVD R2, 4(R3) | Double word to memory, even address | 15
3 base-mo | MOVD R2, 5(R3) | Double word to memory, odd address | 19
3 m-mm0 | MOVD 0(R3), 8(R3) | Memory to memory, both even | 25
```

[How to read these figures](../timing/index.md#reading-the-timing-tables)

### Cost model

Use the [shared model](../timing/cost-model.md), with these clocks for the operation {evidence}`modelled`:

| Source | Destination | Clocks |
|---|---|---|
| Register or immediate | Register | -1 |
| Memory | Register | 1 |
| Register | Memory | 5 |
| Memory | Memory | 3 |

The test ran many moves in a row, so each had to wait for its own two bytes to be fetched. That is why
a register move takes 4 clocks rather than National's 3.

## Uses and pitfalls

- **Small constants:** {insn}`MOVQi` loads -8 to 7 in two bytes. `MOVQD 0, R0` is the way to
  clear a register.
- **Addresses:** {insn}`ADDR` loads the address of an operand rather than its value.
- **Blocks:** {insn}`MOVMi` copies up to 16 bytes, and {insn}`MOVSi` copies strings of any length.
- **Mixing lengths:** after a `MOVB` into a register, a `D` instruction on that register also uses the
  three old bytes above it. That is safe only if you know what they hold.

## See also

{insn}`MOVQi`, {insn}`MOVXiD`, {insn}`MOVZiD`, {insn}`MOVMi`, {insn}`MOVSi`, {insn}`ADDR`, {insn}`MOVf`
