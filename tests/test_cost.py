"""The cost model, and the figures its page works through by hand."""
from ns32000_guide import cost
from ns32000_guide.extension import cost_model, timings


def test_a_transfer_takes_a_bus_cycle_for_each_word_touched():
    assert [cost.bus_cycles(0, n) for n in (1, 2, 4, 8)] == [1, 1, 2, 4]
    assert [cost.bus_cycles(1, n) for n in (1, 2, 4, 8)] == [1, 2, 3, 5]


def clocks(address: int, transfer: int, operation: int, length: int, cycles: int) -> int:
    memory = cost.MEMORY if cycles else 0
    return max(cost_model()["clocks"]["decode"] + address + transfer + operation + memory,
               length * cost.FETCH + cycles * cost.BUS_CYCLE)


def test_the_rule_by_hand_is_close_to_each_measurement():
    """The operation clocks here are those on the ADDi and MOVi pages."""
    a = cost.address_clocks(cost_model()["clocks"])
    even, odd = cost.transfer_clocks(4, False), cost.transfer_clocks(4, True)
    for key, estimate in {
        ("2", "movd-rr"): clocks(0, 0, 1, 2, 0),
        ("2", "addd-rr"): clocks(0, 0, 1, 2, 0),
        ("3", "m-immb"): clocks(a["immediate"], 0, 0, 3, 0),
        ("3", "addd-u8"): clocks(a["immediate.4"], 0, 1, 6, 0),
        ("3", "mi-addd-a"): clocks(a["displacement"], even, 4, 3, 2),
        ("3", "mi-addd-o"): clocks(a["displacement"], odd, 4, 3, 3),
        ("3", "mi-addd-to-a"): clocks(a["displacement"], 2 * even, 2, 3, 4),
        ("3", "mi-addd-to-o"): clocks(a["displacement"], 2 * odd, 2, 3, 6),
        ("3", "m-rel0"): clocks(a["displacement"], even, 2, 3, 2),
        ("3", "m-rel-w"): clocks(a["displacement"], even, 2, 4, 2),
        ("3", "m-rel-d"): clocks(a["displacement"] + a["displacement.4"], even, 2, 6, 2),
        ("3", "m-mm0"): clocks(2 * a["displacement"], 2 * even, 4, 4, 4),
        ("3", "base-ma"): clocks(a["displacement"], even, 6, 3, 2),
        ("3", "m-msb0"): clocks(a["memory_relative"], even, 2, 4, 4),
        ("3", "m-ext0"): clocks(a["external"], even, 2, 4, 6),
        ("3", "m-xd"): clocks(a["displacement"] + a["index.4"], even, 2, 4, 2),
    }.items():
        measured = float(timings()[key]["measured_min"])
        assert abs(estimate / measured - 1) < 0.11, (key, estimate, measured)


def test_the_page_claims_no_more_than_the_check_found():
    accuracy = cost_model()["accuracy"]
    assert accuracy["loops"] == 2837
    assert accuracy["rule"]["mean"] < 1.6 and accuracy["rule"]["within_5"] >= 90
