"""Diagrams, drawn as inline SVG that takes its colours from the page's theme."""
from __future__ import annotations

from html import escape

from ns32000_guide.isa import Family, layout

BIT_WIDTH = 30
ROW_HEIGHT = 34


def _svg(width: float, height: float, label: str, body: list[str], css_class: str = "") -> str:
    return (f'<div class="ns-diagram {css_class}"><svg viewBox="0 0 {width:g} {height:g}" '
            f'style="max-width:{width:g}px;min-width:min(30rem,{width:g}px)" role="img" aria-label="{escape(label, quote=True)}">'
            + "".join(body) + "</svg></div>")


def _text(x: float, y: float, text: str, css_class: str, anchor: str = "middle") -> str:
    return f'<text x="{x:g}" y="{y:g}" class="{css_class}" text-anchor="{anchor}">{escape(text)}</text>'


def bit_fields(fields: list[tuple[str, int, str]], label: str) -> str:
    """A register or instruction word. Each field is (text, width in bits, CSS role), most
    significant first. The text of a literal field is its bits."""
    total = sum(width for _, width, _ in fields)
    body, x, bit = [], 1.0, total - 1
    for text, width, role in fields:
        w = width * BIT_WIDTH
        body.append(f'<rect x="{x:g}" y="18" width="{w:g}" height="{ROW_HEIGHT}" class="ns-cell ns-{role}"/>')
        if role == "literal":
            body += [_text(x + (n + .5) * BIT_WIDTH, 40, b, "ns-bits") for n, b in enumerate(text)]
        else:
            body.append(_text(x + w / 2, 40, text, "ns-name ns-suffix" if role == "size" else "ns-name"))
        body.append(_text(x + BIT_WIDTH / 2, 12, str(bit), "ns-number"))
        if width > 1:
            body.append(_text(x + w - BIT_WIDTH / 2, 12, str(bit - width + 1), "ns-number"))
        x, bit = x + w, bit - width
    for byte in range(8, total, 8):
        edge = 1 + (total - byte) * BIT_WIDTH
        body.append(f'<line x1="{edge:g}" x2="{edge:g}" y1="52" y2="60" class="ns-tick"/>')
    return _svg(total * BIT_WIDTH + 2, 62, label, body)


def operand_role(family: Family, name: str | None) -> str:
    """The colour used for an operand, in encodings and examples alike."""
    name = (name or "").split(".")[0]
    if name in family.operand_names:
        return f"operand{family.operand_names.index(name) % 4}"
    return "size"


SHORT_LABELS = {"options.da": "DA", "options.ns": "-S", "cfglist.de": "DE", "polarity": "pol"}      # one bit each


def encoding(family: Family) -> str:
    fields = [(f.bits, f.width, "literal") if f.bits else (SHORT_LABELS.get(f.name, f.name), f.width, operand_role(family, f.name))
              for f in family.fields]
    spoken = ", ".join(f"bits {f.bits}" if f.bits else f"{f.name}, {f.width} bits" for f in family.fields)
    return bit_fields(fields, f"Encoding of {family.name}, most significant bit first: {spoken}")


def format_layout(number: str) -> str:
    """An instruction format, with its operands in the colours that instructions use."""
    fields, roles = [], {"gen": "operand0", "gen1": "operand0", "gen2": "operand1", "short": "operand2", "reg": "operand2",
                         "op": "literal-name", "cond": "operand2", "i": "size", "f": "size"}
    for f in layout(number):
        fields.append((f.bits, f.width, "literal") if f.bits else (f.name, f.width, roles[f.name]))
    return bit_fields(fields, f"Format {number}, most significant bit first: "
                      + ", ".join(f"{name}" + ("" if role == "literal" else f" ({width})") for name, width, role in fields))


def address_sum(terms: list[tuple[str, str]], result: str, operand: str) -> str:
    """Terms added to make an effective address, which points at an operand in memory."""
    box, gap, height, middle = 158, 34, 112, 46
    body, x = [], 1.0
    for n, (name, value) in enumerate(terms):
        if n:
            body.append(_text(x + gap / 2, middle + 6, "+", "ns-operator"))
            x += gap
        body += [f'<rect x="{x:g}" y="24" width="{box}" height="44" class="ns-cell ns-operand{n % 4}"/>',
                 _text(x + box / 2, 16, name, "ns-caption"), _text(x + box / 2, 51, value, "ns-bits")]
        x += box
    body.append(_text(x + gap / 2, middle + 6, "=", "ns-operator"))
    x += gap
    body += [f'<rect x="{x:g}" y="24" width="{box}" height="44" class="ns-cell ns-literal"/>',
             _text(x + box / 2, 16, "effective address", "ns-caption"), _text(x + box / 2, 51, result, "ns-bits")]
    x += box
    body += [f'<path d="M{x:g} 46 h{gap}" class="ns-arrow"/>',
             f'<path d="M{x + gap - 8:g} 41 l8 5 l-8 5 z" class="ns-arrowhead"/>']
    x += gap
    for n, y in enumerate((2, 24, 68)):
        role = "memory" if n != 1 else "result"
        body.append(f'<rect x="{x:g}" y="{y}" width="{box}" height="{44 if n == 1 else 22}" class="ns-cell ns-{role}"/>')
    body += [_text(x + box / 2, 51, operand, "ns-name"), _text(x + box / 2, 106, "memory", "ns-caption")]
    spoken = " plus ".join(f"{name} {value}" for name, value in terms)
    return _svg(x + box + 1, height, f"{spoken} gives the effective address {result}, where {operand} is held", body)


def sweep(points: list[tuple[int | None, float]], national: tuple[float, float], x_label: str,
          off_axis: str) -> str:
    """Measured points along an axis, with National's range as a band behind them. A point with
    no place on the axis stands apart at the left, under the label `off_axis`."""
    left, right, top, bottom = 108, 712, 14, 254
    places = [x for x, _ in points if x is not None]
    first, last = min(0, *places), max(places)
    ceiling = 20 * (int(max(*(y for _, y in points), national[1])) // 20 + 1)

    def across(x: int | None) -> float:
        return 70 if x is None else left + (right - left) * (x - first) / (last - first)

    def up(y: float) -> float:
        return bottom - (bottom - top) * y / ceiling

    body = []
    for y in range(0, ceiling + 1, 20):
        body += [f'<line x1="44" x2="{right + 8}" y1="{up(y):g}" y2="{up(y):g}" class="ns-grid"/>',
                 _text(38, up(y) + 4, str(y), "ns-number", "end")]
    low, high = national
    body += [f'<rect x="44" y="{up(high):g}" width="{right - 36}" height="{up(low) - up(high):g}" class="ns-band"/>',
             _text((left + right) / 2, up(high) + 18, f"National's estimate, {low:g} to {high:g}", "ns-note")
             if first < 0 else
             _text(left + 4, up(high) - 6, f"National's estimate, {low:g} to {high:g}", "ns-note", "start")]
    step = 4 if last - first < 40 else 8
    for x in range(-(-first // step * step), last + 1, step):
        body.append(_text(across(x), bottom + 18, str(x), "ns-number"))
    if None in (x for x, _ in points):
        body.append(_text(across(None), bottom + 18, off_axis, "ns-number"))
    body += [_text((left + right) / 2, bottom + 38, x_label, "ns-caption")]
    for x, y in points:
        where = off_axis if x is None else f"{x_label} {x}"
        body.append(f'<g class="ns-point"><title>{escape(where)}: {y:.1f} clocks</title>'
                    f'<circle cx="{across(x):g}" cy="{up(y):g}" r="10" class="ns-hit"/>'
                    f'<circle cx="{across(x):g}" cy="{up(y):g}" r="4.5" class="ns-dot"/></g>')
    on_axis = sorted((x, y) for x, y in points if x is not None)
    lowest = min(on_axis, key=lambda point: point[1])
    for (x, y), below in ((on_axis[0], 20 if on_axis[0] == lowest else -9), (on_axis[-1], -9),
                          *([(lowest, 20)] if first < 0 else [])):
        body.append(_text(across(x), up(y) + below, f"{y:.0f}", "ns-note"))
    body += [_text(across(None), up(y) - 10, f"{y:.0f}", "ns-note") for x, y in points if x is None]
    spoken = (f"Measured clocks go from {on_axis[0][1]:.0f} at {on_axis[0][0]}"
              + (f", down to {lowest[1]:.0f} at {lowest[0]}," if first < 0 else "")
              + f" to {on_axis[-1][1]:.0f} at {on_axis[-1][0]}. National's estimate is {low:g} to {high:g} throughout.")
    return _svg(730, 300, f"{x_label}: {spoken}", body)


def two_limits(rows: list[tuple[str, int, int]]) -> str:
    """Pairs of bars, execution above bus time. The longer, which sets the pace, has its value in bold."""
    left, right, pitch, bar, top = 210, 690, 50, 14, 34
    ceiling = max(max(a, b) for _, a, b in rows)
    scale = (right - left) / ceiling
    body = [f'<rect x="{left}" y="6" width="12" height="12" rx="2" class="ns-execution"/>',
            _text(left + 18, 16, "Execution", "ns-note", "start"),
            f'<rect x="{left + 100}" y="6" width="12" height="12" rx="2" class="ns-bus"/>',
            _text(left + 118, 16, "Bus", "ns-note", "start")]
    for n, (name, execution, bus) in enumerate(rows):
        y = top + n * pitch
        body.append(_text(left - 12, y + bar + 5, name, "ns-bits ns-small", "end"))
        for k, (kind, clocks) in enumerate((("execution", execution), ("bus", bus))):
            at, width = y + k * (bar + 2), clocks * scale
            longest = clocks == max(execution, bus)
            body += [f'<path d="M{left} {at} h{width - 4:g} a4 4 0 0 1 4 4 v{bar - 8} a4 4 0 0 1 -4 4 H{left} z" '
                     f'class="ns-{kind}"><title>{escape(name)}: {kind} {clocks} clocks</title></path>',
                     _text(left + width + 8, at + 11, str(clocks), "ns-note ns-longest" if longest else "ns-note",
                           "start")]
    height = top + len(rows) * pitch - 12
    body.append(f'<line x1="{left}" x2="{left}" y1="{top - 4}" y2="{height}" class="ns-tick"/>')
    spoken = "; ".join(f"{name}: execution {a}, bus {b}" for name, a, b in rows)
    return _svg(730, height + 4, f"Clocks for execution and for the bus. {spoken}", body)
