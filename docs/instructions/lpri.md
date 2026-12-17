# LPR*i*: Load processor register

```{instruction} LPRi
```

## Description

`LPRi` loads one of the processor's [dedicated registers](../architecture/registers.md#dedicated-registers) {src}`ISR 5-86`. If the source is shorter than the register, the
rest of the register is filled with zeros. The PSR is the exception, as below.

Note the order: the register comes first, though it is the destination.

| *procreg* | Register | Privileged |
|---|---|---|
| `UPSR` | The PSR's low byte, whatever the operation's length | |
| `PSR` | The whole PSR. `LPRB PSR` changes only the low byte | Yes |
| `FP` | Frame pointer | |
| `SP` | The stack pointer in use, SP0 or SP1 | |
| `SB` | Static base | |
| `MOD` | Module register | |
| `INTBASE` | Dispatch table | Yes |
| `CFG`, `USP`, `DCR`, `DSR`, `CAR`, `BPC` | NS32532 and NS32GX32 only: configuration, SP1 by name, and debugging | Yes |

## Examples

```{example} LPRD FP, R0
:values: |
:  FP | H'AAAAAAAA | H'00543210
:  R0 | H'00543210 | H'00543210
```

```{example} LPRW MOD, 4(SB)
Change the current module. Only 16 bits are needed.
```

An operating system's first steps after reset, to make stacks and traps work:

```
        ADDR    @H'8000, R0
        LPRD    SP, R0          ; the interrupt stack, as S = 0
        ADDR    @H'0020, R0
        LPRW    MOD, R0         ; its module descriptor
        LPRD    SB, 0(R0)       ; and the static base found there
        ADDR    @H'0400, R0
        LPRD    INTBASE, R0     ; the dispatch table
```

## Timing

```{timings}
7 system-lpr-fp | LPRD FP, R6 | From a register
7 system-lpr-intbase | LPRD INTBASE, R6 | INTBASE or PSR
7 system-lpr-upsr | LPRB UPSR, R6 | UPSR
7 system-lpr-fp-m | LPRD FP, 4(R3) | From memory, even address
```

SP, SB and MOD take as long as FP. **It is slow,** at ten times the cost of a move between general registers.

### Cost model

Use the [shared model](../timing/cost-model.md), with these clocks for the operation {evidence}`modelled`:

```{model-clocks}
LPRi.register | From a register
LPRi | From memory
LPRi.INTBASE | INTBASE, as well
LPRi.PSR | PSR, as well
LPRi.UPSR | UPSR, as well
```

## Uses and pitfalls

- **Don't load SB in ordinary code.** The next return from another module or a trap reloads it from the module's descriptor {src}`ISR 5-86`.
- **`LPRD SP` moves the stack.** Set SP before anything can interrupt, and keep it even.
- **To change a few flags,** `BISPSRi` and `BICPSRi` are safer, as they leave the rest alone.
- **Loading flags:** `LPRB UPSR` sets C, T, L, F, Z and N together. `SPRB UPSR` saves them.
- **There is no way to load CFG or the PC** on the NS32016. Use {insn}`SETCFG` and {insn}`JUMP`.

## See also

{insn}`SPRi`, {insn}`BISPSRi`, {insn}`BICPSRi`, {insn}`SETCFG`, {insn}`ADJSPi`, [Registers](../architecture/registers.md)
