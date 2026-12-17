"""The guide's cost model, checked against every measured loop.

This is the rule in docs/timing/cost-model.md, which a person can apply by hand: each instruction
takes the longer of its execution time and its bus time, and a taken branch adds a refill. It is
simpler than ns32k-probe's timing model, whose internal clocks it uses.

Only `check` needs ns32k-probe; tools/refresh.sh makes it importable.
"""
from __future__ import annotations

from pathlib import Path

MEMORY = 1                  # clocks added to an instruction that moves data to or from memory
REFILL = 3                  # clocks added by a taken branch, besides fetching its target
FETCH = 2                   # clocks to fetch one byte of instruction: 4 for every 2
BUS_CYCLE = 4
FLUSHES = ("BICPSRi", "BISPSRi")


def bus_cycles(address: int, size: int) -> int:
    """The bus cycles that move `size` bytes: one for each 16-bit word of memory touched."""
    return (address + size + 1) // 2 - address // 2


def transfer_clocks(size: int, odd: bool) -> int:
    """What moving an operand adds to an instruction's execution time."""
    return BUS_CYCLE * bus_cycles(int(odd), size) - 1


def address_clocks(t: dict) -> dict[str, int]:
    """The clocks to find an operand in each mode, from the model's internal clocks."""
    pointer = transfer_clocks(4, False) + t["pointer"]
    return {"register": 0, "immediate": t["immediate"], "immediate.4": t["immediate"] + t["immediate.4"],
            "displacement": t["address"], "tos.read": t["tos.read"], "tos.write": t["tos.write"],
            "memory_relative": t["address"] + pointer + t["pointer.displacement"],
            "external": t["address"] + 2 * pointer + t["pointer.displacement"],
            "displacement.4": t["displacement.4"],
            **{f"index.{n}": t["index"] + t[f"index.{n}"] for n in (1, 2, 4, 8)}}


def _length(step) -> int:
    return step.basic + sum(step.implied) + sum(
        sum(op.displacements) + (op.size if op.mode == "immediate" else 0) for op in step.operands)


def estimate(steps) -> float:
    """The rule's clocks for one pass of a loop of executed instructions."""
    from ns32k_probe.timing.bus import IDEAL_BOARD, Bus
    from ns32k_probe.timing.chip import Chip

    class Unhurried(Bus):
        """A bus on which instructions are always ready, so that only execution takes time."""
        cycles = 0

        def prefetch(self, until):
            pass

        take = flush = prefetch

        def data(self, address, size):
            count = bus_cycles(address, size)
            self.cycles += count
            self.free = self.time + BUS_CYCLE * count
            return self.time, self.free

    chip = Chip(IDEAL_BOARD)
    chip.bus = bus = Unhurried(IDEAL_BOARD)
    total = 0
    for n, step in enumerate(steps):
        time, cycles = chip.time, bus.cycles
        chip.run(step)
        execution, moved = chip.time - time, bus.cycles - cycles
        total += max(execution + (MEMORY if moved else 0), FETCH * _length(step) + BUS_CYCLE * moved)
        if step.taken or step.name in FLUSHES:
            following = steps[(n + 1) % len(steps)]
            total += REFILL + BUS_CYCLE * bus_cycles(following.address, following.basic)
    return total


def check(results_dirpath: Path) -> dict:
    """How close the rule and the full model come to every measured loop."""
    from ns32k_probe.timing.oracle import PROBE_NUMBERS, compare
    from ns32k_probe.timing.kernels import Kernels

    traces = {}
    for number in PROBE_NUMBERS:
        for row, steps in Kernels.load(results_dirpath, number).traces():
            traces[number, row["index"]] = steps
    timed = compare(results_dirpath)

    def summary(modelled) -> dict:
        errors = sorted(abs(m / t.measured - 1) * 100 for m, t in zip(modelled, timed))
        return {"mean": round(sum(errors) / len(errors), 1), "median": round(errors[len(errors) // 2], 1),
                "within_5": round(100 * sum(e <= 5 for e in errors) / len(errors)), "worst": round(errors[-1])}

    return {"loops": len(timed), "rule": summary([estimate(traces[t.probe, t.row["index"]]) for t in timed]),
            "full": summary([t.modelled for t in timed])}
