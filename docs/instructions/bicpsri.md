# BICPSR*i*: Bit clear in PSR

```{instruction} BICPSRi
```

## Description

`BICPSRi` clears chosen flags in the [PSR](../architecture/processor-status-register.md), and leaves the rest alone. Each bit that is 1 in the source clears the flag
in the same place {src}`ISR 5-30`.

`BICPSRB` can reach only the user flags, and any program may use it. `BICPSRW` can reach all of them, and needs supervisor mode.

| Flag | Bit | Mask | | Flag | Bit | Mask |
|---|---|---|---|---|---|---|
| {flag}`C` | 0 | `1` | | {flag}`N` | 7 | `H'80` |
| {flag}`T` | 1 | `2` | | {flag}`U` | 8 | `H'100` |
| {flag}`L` | 2 | `4` | | {flag}`S` | 9 | `H'200` |
| {flag}`F` | 5 | `H'20` | | {flag}`P` | 10 | `H'400` |
| {flag}`Z` | 6 | `H'40` | | {flag}`I` | 11 | `H'800` |

## Examples

```{example} BICPSRB 1
:values: |
:  C | any | 0
Clear C, before adding with carry or adding decimal numbers.
```

```{example} BICPSRW H'800
Turn off maskable interrupts.
```

## Timing

```{timings}
7 system-bicpsrb-i | BICPSRB 1 | Byte, immediate | 32
7 system-bicpsrb-r | BICPSRB R5 | Byte, register | 30
7 system-bicpsrw-i | BICPSRW 1 | Word, immediate | 44
7 system-bicpsrw-r | BICPSRW R5 | Word, register | 42
```

National's figures take the instruction after it to be one word long.

### Cost model

Use the [shared model](../timing/cost-model.md), with these clocks for the operation, and add a [refill](../timing/cost-model.md#branches), as for a branch {evidence}`modelled`:

```{model-clocks}
BICPSRi.immediate | Immediate
BICPSRi.register | Register
BICPSRi.2 | A word, as well
```

**It is surprisingly slow.** The processor throws away the instructions that it has fetched, because changing {flag}`U` might change what they are.

## Uses and pitfalls

- **To clear C cheaply, add something that can't carry.** `ADDQD 0, R0` clears {flag}`C` and {flag}`F`, and changes nothing else, in 4 clocks {evidence}`inferred`.
- **Turning off interrupts** with `BICPSRW H'800` protects a sequence that mustn't be interrupted. Follow it with `BISPSRW H'800`.
- **It looks like `BICi`, but the mask comes alone.** Compare {insn}`BICi`.
- **There is no double word form** in National's manual. A Rev. K accepts one without complaint, and uses the low 16 bits {evidence}`measured`, but don't rely on it. In user mode it traps.

## See also

{insn}`BISPSRi`, {insn}`LPRi`, {insn}`BICi`, [Processor Status Register](../architecture/processor-status-register.md)
