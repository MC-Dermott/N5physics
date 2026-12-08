"""Mark-by-mark worked solutions for calculations, read from the working each generator already provides.

SQA's usual allocation: 1 mark for each relationship, 1 for its substitution and 1 for the final answer
(with unit), so a one-step calculation is out of 3. Rearranging, unit conversions and intermediate
answers earn nothing. Working that doesn't show a relationship followed by an answer (graph readings,
halving tables, scale diagrams…) is left unmarked rather than given invented marks.
"""
import re

from utils.notes import split_equations

RELATIONSHIP = "relationship"
SUBSTITUTION = "substitution"
ANSWER = "final answer"

_GREEK = (r"alpha|beta|gamma|delta|Delta|epsilon|varepsilon|theta|lambda|mu|nu|pi|rho|sigma|tau|phi|Phi|"
          r"omega|Omega|psi|ell|hbar")
_FORMULA_NUMBERS = {"0", "1", "2", "3", "4", "12"}      # as in ½mv², 4πr², 2as, 1/T
_NUMBER = r"\d+(?:\.\d+)?"


def _top_level_split(equation):
    """The sides of an equation: split at "=" (or ≈) that isn't inside brackets."""
    sides, depth, last = [], 0, 0
    for m in re.finditer(r"\\\{|\\\}|[{(\[]|[})\]]|=|\\approx", equation):
        token = m.group()
        if token in ("{", "(", "["):
            depth += 1
        elif token in ("}", ")", "]"):
            depth -= 1
        elif token in ("=", r"\approx") and depth == 0:
            sides.append(equation[last:m.start()].strip())
            last = m.end()
    sides.append(equation[last:].strip())
    return sides


def _bare(side):
    """A side with units, spacing, subscripts and powers of ten removed."""
    s = re.sub(r"(?<=\d)(?:,|\\,| )(?=\d{3}(?!\d))", "", side)
    s = re.sub(r"\\(?:left|right|,|;|:|!|quad|qquad| )", " ", s)
    s = re.sub(r"\\Omega\s*$", "", s)
    s = re.sub(r"_(?:\{(?:[^{}]|\{[^{}]*\})*\}|\\[a-zA-Z]+|\w)", "", s)
    s = re.sub(r"(?:\\times|\\cdot|×)\s*10\^(?:\{-?\d+\}|\d)", "", s)
    s = s.replace("{,}", "")
    s = re.sub(r"(?<=\d)(?:,|\\,| )(?=\d{3}(?!\d))", "", s)        # 337 500 or 2,260,000
    s = re.sub(r"(?<=\d)e[-+]?\d+", "", s)                            # 5e-05
    return s.strip()


_VALUE = re.compile(
    rf"^\s*[-+−]?\s*(?:\\pm\s*)?{_NUMBER}\s*(?:\^\{{?\\circ\}}?|\\%|%|°)?\s*"
    r"(?:(?:\\(?:text|mathrm|textrm)\{(?:[^{}]|\{[^{}]*\})*\}|\\mu|\\Omega|\\circ|[a-zA-ZΩµ°/]{1,6})"
    r"(?:\^\{?-?\d+\}?)?\s*)*[.,]?$")


def _kind(side):
    """"value" (one number, maybe with a unit), "symbols" (a formula) or "numbers" (numbers being worked)."""
    s = _bare(side)
    if _VALUE.match(s):
        return "value"
    s = re.sub(r"\\(?:text|mathrm|textrm|mathit|mathbf)\{((?:[^{}]|\{[^{}]*\})*)\}", r" x ", s)
    s = re.sub(r"\\[td]?frac\s*(?:12|\{1\}\{2\})", " ", s)            # the ½ in a formula
    s = re.sub(r"\^(?:\{-?\d+\}|\d)", " ", s)                           # powers
    numbers = re.findall(_NUMBER, s)
    letters = re.search(rf"\\(?:{_GREEK})\b|(?<![\\a-zA-Z])[a-zA-Z]", s)
    if letters and all(n in _FORMULA_NUMBERS for n in numbers):
        return "symbols"
    return "numbers"


def _single_symbol(side):
    s = re.sub(r"\\(?:text|mathrm|textrm|vec|bar|mathbf|mathit)\{((?:[^{}]|\{[^{}]*\})*)\}", "x", _bare(side))
    return bool(re.fullmatch(rf"\s*(?:\\Delta\s*)?(?:\\(?:{_GREEK})|[a-zA-Z]+)'?\s*", s))


def _classify(left, right):
    kinds = (_kind(left), _kind(right))
    if "numbers" in kinds:
        return "sub"
    if kinds == ("symbols", "symbols"):
        return "rel"
    if "symbols" in kinds:
        value, symbols = (left, right) if kinds[0] == "value" else (right, left)
        if _single_symbol(symbols):
            return "val"
        return "rel" if _bare(value) == "0" else "sub"      # 0 = m₁v₁ + m₂v₂ is a relationship
    return "val"


def _pieces(equation):
    """[(latex, kind)] for one line, splitting "E = ½CV² = ½ × … = 0.009 J" into one piece per step."""
    sides = _top_level_split(equation)
    if len(sides) < 2:
        return [(equation, "other")]
    pieces = [(f"{sides[0]} = {side}", _classify(sides[0], side)) for side in sides[1:]]
    return pieces if len(sides) > 2 else [(equation, pieces[0][1])]


def mark_working(working):
    """[(step, mark, label)] for the working, one entry per line to show; mark is 0 where the line earns
    nothing. None when the working can't be marked."""
    lines = []          # [step, kind, mark, label]
    for step in working:
        if step["type"] != "latex":
            lines.append([step, None, 0, ""])
            continue
        for equation in split_equations(step["content"]):
            for latex, kind in _pieces(equation):
                lines.append([{"type": "latex", "content": latex}, kind, 0, ""])

    # Group the equations by the relationship each belongs to (rearranged forms stay in the same group).
    groups, setup, previous = [], [], None
    for line in lines:
        kind = line[1]
        if kind is None:
            continue
        if kind == "rel" and (previous != "rel" or not groups):
            groups.append([line])
        elif groups:
            groups[-1].append(line)
        else:
            setup.append(line)
        previous = kind

    equations = [line for line in lines if line[1] is not None]
    if not groups or not equations:
        return None
    final = equations[-1]
    if final[1] != "val" or not any(final is line for line in groups[-1]):
        return None

    first_sub = next((line for line in setup if line[1] == "sub"), None)
    if first_sub:                    # a calculation needed before the first relationship, e.g. V_R = 9 − 1.8
        first_sub[2:] = [1, "working"]
    for group in groups:
        group[0][2:] = [1, RELATIONSHIP]
        sub = next((line for line in group if line[1] == "sub"), None)
        if sub:
            sub[2:] = [1, SUBSTITUTION]
        elif group is not groups[-1]:
            values = [line for line in group if line[1] == "val"]
            if values:
                values[-1][2:] = [1, SUBSTITUTION]
    if any(line[1] == "sub" for line in groups[-1]):
        final[2:] = [1, ANSWER]
    else:                            # the numbers go straight to the answer, so that line earns both
        final[2:] = [2, f"{SUBSTITUTION} and {ANSWER}"]
    return [(line[0], line[2], line[3]) for line in lines]
