# The Tube

The *Tube* is Acorn's name for the link between a BBC Micro and its second processor. A chip in the middle has four pairs of registers, each with one direction for each processor.

## Registers

Each register has a status byte and a data byte. Those of the 32016 are at even addresses {src}`ACSM 12`:

| Register | Status | Data | Used for |
|---|---|---|---|
| 1 | `FFFFF0` | `FFFFF2` | Characters to the screen, and events |
| 2 | `FFFFF4` | `FFFFF6` | Requests to the host, and their replies |
| 3 | `FFFFF8` | `FFFFFA` | Blocks of data |
| 4 | `FFFFFC` | `FFFFFE` | Control of those blocks, and errors |

In the status, bit 7 means that there is data to read, and bit 6 that there is room to write.

```
TUBE_S2: .equ   H'FFFFF4
TUBE_D2: .equ   H'FFFFF6

; Send the byte in R1, then wait for one in reply
exchange:
        TBITB   6, @TUBE_S2
        BFC     exchange        ; no room yet
        MOVB    R1, @TUBE_D2
wait:   TBITB   7, @TUBE_S2
        BFC     wait            ; nothing yet
        MOVB    @TUBE_D2, R1
        RET     0
```

Pandora uses these registers for its own purposes. A program that takes one over must agree with whatever runs in the host.

## How fast

The processors are the limit, and not the chip. With a BBC Master 128 as the host, in thousands of bytes a second {evidence}`measured` {src}`PROBE`:

| Method | To the host | To the 32016 |
|---|---|---|
| Both ends check the status of every byte | 81 | 81 |
| Register 3, one byte at a time, both checking | 92 | 75 |
| Register 3, two at a time, both checking | 89 | 95 |
| … only the 32016 checking | 129 | at least 143 |
| Pandora's blocks of 256 | 87 | at least 111 |

A byte sent and returned takes 17 to 18 µs.

## Pandora's transfers

A filing system in the host sends and collects data without checking. Acorn's rules tell it how long to leave between bytes. On this machine **some of those times are too short**, and data is lost without any sign of it {evidence}`measured`:

| Type | Transfer | Acorn's rule | Needed |
|---|---|---|---|
| 0 | Bytes to the host | 24 µs | 30 µs |
| 1 | Bytes to the 32016 | 24 µs | 29 µs |
| 2 | Pairs to the host | 26 µs | 36 µs |
| 3 | Pairs to the 32016 | 26 µs | 35.5 µs |
| 6 | Blocks of 256 to the host | 10 µs a byte | 11.5 µs |
| 7 | Blocks of 256 to the 32016 | 10 µs a byte | 9 µs or less |

The board was designed for up to 10 MHz. At that speed Pandora would keep every rule {evidence}`inferred`.

**Acorn knew.** A special version of its disc system, ADFS 1.40, has extra delays in every hard-disc loop that uses the Tube. We compared its code with that of version 1.30. Loading whole sectors takes 22 µs a byte instead of 10. With an ordinary
ADFS, saving to a hard disc would probably lose bytes {evidence}`inferred`. Floppy discs are slow enough to be safe.

## Advice

- To send much to the 32016, use type 7. To the host, use type 6 and leave at least 12 µs a byte.
- For types 0 to 3, leave 32 µs a byte or 38 µs a pair.
- For more speed, use register 3 in pairs with code of your own at both ends.
- For a few bytes, use the registers directly. A system call takes as long as 20 to 30 bytes.

If both processors use the Tube at the same moment, the 32016's clock pauses. At worst this cost us 6% {evidence}`measured`.

Even alone, the 32016 takes about 1 clock longer to read or write a Tube register than to do the same in memory {evidence}`measured`. The circuit diagram doesn't show why.

## See also

[Acorn's 32016 machines](acorn-32016.md), [Pandora and Panos](pandora.md)
