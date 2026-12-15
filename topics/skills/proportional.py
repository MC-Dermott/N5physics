"""Skills: proportional thinking (N5 and Higher).

Straight lines through the origin: what to plot to get one (y against x for direct proportion, y against 1/x for inverse,
y against x² or 1/x² at Higher), reading the relationship from a graph, and what the gradient is equal to.
Higher also has an Inverse Square Laws topic. Mirrors the Skills Gym activities on the S3 revision site."""
import random

import plotly.graph_objects as go

from core.models.question_model import PhysicsQuestion
from utils.make_question import make_question

_SUP = {"2": "²", "-": "⁻", "1": "¹"}
_LINE, _AXIS, _GRID, _POINT, _MARK = "#1f4e8c", "#555555", "rgba(0,0,0,0.12)", "#c0392b", "#e67e22"


def _v(name, sym, unit):
    return {"n": name, "s": sym, "u": unit}


# y: dependent quantity, x: the quantity it is proportional to (to the power n), ks: possible values of the constant,
# k: what the gradient is (name, unit, three wrong options). Higher-only entries have "higher": True.
ENTRIES = [
    {"y": _v("voltage", "V", "V"), "x": _v("current", "I", "A"), "n": 1, "xs": [0.1, 0.2, 0.3, 0.4, 0.5], "ks": [10, 20, 25, 40, 50],
     "ctx": "A student measures the voltage across a resistor for different currents through it. The resistor is not changed.",
     "k": ("the resistance, R", "Ω", ["the power, P", "the charge, Q", "the current, I"])},
    {"y": _v("distance", "d", "m"), "x": _v("time", "t", "s"), "n": 1, "xs": [2, 4, 6, 8, 10], "ks": [2, 3, 5, 8, 12],
     "ctx": "A car travels at a steady speed. A student records the distance it has travelled at different times.",
     "k": ("the average speed, v", "m/s", ["the acceleration, a", "the time, t", "the force, F"])},
    {"y": _v("charge", "Q", "C"), "x": _v("time", "t", "s"), "n": 1, "xs": [10, 20, 30, 40, 50], "ks": [0.2, 0.5, 1.5, 2],
     "ctx": "A steady current flows in a circuit. A student measures the charge that has passed a point after different times.",
     "k": ("the current, I", "A", ["the voltage, V", "the resistance, R", "the energy, E"])},
    {"y": _v("force", "F", "N"), "x": _v("acceleration", "a", "m/s²"), "n": 1, "xs": [0.5, 1, 1.5, 2, 2.5], "ks": [0.5, 1, 2, 4],
     "ctx": "A trolley of fixed mass is pulled by different resultant forces. A student measures the acceleration for each force.",
     "k": ("the mass, m", "kg", ["the weight, W", "the speed, v", "the time, t"])},
    {"y": _v("energy", "E", "J"), "x": _v("time", "t", "s"), "n": 1, "xs": [10, 20, 30, 40, 50], "ks": [20, 50, 60, 100],
     "ctx": "A heater has a constant power. A student measures the energy it transfers after different times.",
     "k": ("the power, P", "W", ["the current, I", "the voltage, V", "the charge, Q"])},
    {"y": _v("work done", "Ew", "J"), "x": _v("distance", "d", "m"), "n": 1, "xs": [1, 2, 3, 4, 5], "ks": [2, 5, 10, 20],
     "ctx": "A constant force pulls a trolley along a bench. A student measures the work done by the force over different distances.",
     "k": ("the force, F", "N", ["the power, P", "the speed, v", "the energy, E"])},
    {"y": _v("heat energy", "Eh", "J"), "x": _v("temperature change", "ΔT", "°C"), "n": 1, "xs": [5, 10, 15, 20, 25], "ks": [400, 800, 1200],
     "ctx": "A student heats a block of metal and measures the heat energy supplied for different temperature changes.",
     "k": ("c × m, the specific heat capacity × the mass", "J/°C", ["c ÷ m", "the power, P", "the time, t"])},
    {"y": _v("pressure", "p", "kPa"), "x": _v("temperature", "T", "K"), "n": 1, "xs": [200, 250, 300, 350, 400], "ks": [0.4, 0.5, 0.6],
     "ctx": "A sealed container of gas has a fixed volume. A student heats it and measures the pressure at different temperatures (in kelvin).",
     "k": ("p ÷ T, a constant", "kPa/K", ["T ÷ p", "p × T", "p + T"])},
    {"y": _v("volume", "V", "litres"), "x": _v("temperature", "T", "K"), "n": 1, "xs": [200, 250, 300, 350, 400], "ks": [0.01, 0.02, 0.025],
     "ctx": "A gas is kept at a constant pressure. A student measures its volume at different temperatures (in kelvin).",
     "k": ("V ÷ T, a constant", "litres/K", ["T ÷ V", "V × T", "V − T"])},
    {"y": _v("pressure", "p", "kPa"), "x": _v("volume", "V", "litres"), "n": -1, "xs": [2, 4, 5, 8, 10], "ks": [120, 200],
     "ctx": "A student squeezes a fixed mass of gas at a constant temperature and measures the pressure for different volumes.",
     "k": ("p × V, a constant", "kPa litres", ["p ÷ V", "V ÷ p", "p + V"])},
    {"y": _v("current", "I", "A"), "x": _v("resistance", "R", "Ω"), "n": -1, "xs": [10, 20, 25, 50, 100], "ks": [6, 12],
     "ctx": "A student keeps the voltage of a power supply the same and measures the current for different resistances.",
     "k": ("the voltage, V", "V", ["the power, P", "the charge, Q", "the time, t"])},
    {"y": _v("frequency", "f", "Hz"), "x": _v("wavelength", "λ", "m"), "n": -1, "xs": [0.1, 0.2, 0.25, 0.5, 1], "ks": [2, 4],
     "ctx": "Waves of different wavelengths travel at the same speed in a ripple tank. A student works out the frequency of each.",
     "k": ("the wave speed, v", "m/s", ["the period, T", "the amplitude, A", "the distance, d"])},
    {"y": _v("time", "t", "s"), "x": _v("speed", "v", "m/s"), "n": -1, "xs": [4, 5, 10, 20, 25], "ks": [100, 200],
     "ctx": "A cyclist rides the same course at different average speeds and records the time taken each time.",
     "k": ("the distance, d", "m", ["the acceleration, a", "the force, F", "the mass, m"])},
    {"y": _v("acceleration", "a", "m/s²"), "x": _v("mass", "m", "kg"), "n": -1, "xs": [0.5, 1, 2, 4, 5], "ks": [2, 4, 5],
     "ctx": "The same resultant force accelerates trolleys of different masses. A student measures the acceleration of each.",
     "k": ("the resultant force, F", "N", ["the weight, W", "the speed, v", "the time, t"])},
    {"y": _v("pressure", "p", "Pa"), "x": _v("area", "A", "m²"), "n": -1, "xs": [0.01, 0.02, 0.04, 0.05, 0.1], "ks": [20, 50, 100],
     "ctx": "Different blocks are pressed down on soft sand by the same force. A student works out the pressure under each block.",
     "k": ("the force, F", "N", ["the weight, W", "the mass, m", "the area, A"])},
    # ── Higher only ──
    {"higher": True, "y": _v("kinetic energy", "Ek", "J"), "x": _v("speed", "v", "m/s"), "n": 2, "xs": [2, 4, 6, 8, 10], "ks": [0.5, 1, 2],
     "ctx": "A trolley of fixed mass is released from different speeds. A student calculates its kinetic energy at each speed.",
     "k": ("½m, half the mass", "kg", ["m, the mass", "2m, twice the mass", "mg, the weight"])},
    {"higher": True, "y": _v("power", "P", "W"), "x": _v("current", "I", "A"), "n": 2, "xs": [1, 2, 3, 4, 5], "ks": [2, 5, 10],
     "ctx": "A student measures the power dissipated in a fixed resistor for different currents.",
     "k": ("the resistance, R", "Ω", ["the voltage, V", "1/R", "the charge, Q"])},
    {"higher": True, "y": _v("irradiance", "I", "W/m²"), "x": _v("distance", "d", "m"), "n": -2, "xs": [1, 2, 4, 5, 10], "ks": [100, 400],
     "ctx": "A small lamp is a point source of light. A student measures the irradiance at different distances from it.",
     "k": ("the constant k, where I = k/d²", "W", ["the power per unit area", "the distance, d", "the wavelength, λ"])},
    {"higher": True, "y": _v("gravitational potential energy", "Ep", "J"), "x": _v("height", "h", "m"), "n": 1, "xs": [1, 2, 3, 4, 5], "ks": [2, 5, 10, 20],
     "ctx": "A student lifts a fixed mass to different heights and calculates the gravitational potential energy gained.",
     "k": ("the weight, mg", "N", ["the mass, m", "the speed, v", "the power, P"])},
    {"higher": True, "y": _v("momentum", "p", "kg m/s"), "x": _v("speed", "v", "m/s"), "n": 1, "xs": [1, 2, 3, 4, 5], "ks": [0.5, 2, 4],
     "ctx": "A trolley of fixed mass travels at different speeds. A student calculates its momentum at each speed.",
     "k": ("the mass, m", "kg", ["the force, F", "the impulse", "the time, t"])},
    {"higher": True, "y": _v("charge stored", "Q", "mC"), "x": _v("voltage", "V", "V"), "n": 1, "xs": [2, 4, 6, 8, 10], "ks": [2, 5, 10],
     "ctx": "A student charges a capacitor to different voltages and measures the charge stored on it each time.",
     "k": ("the capacitance, C", "mF", ["the resistance, R", "the energy, E", "the current, I"])},
    # ── Advanced Higher only ──
    {"ah": True, "y": _v("torque", "τ", "N m"), "x": _v("angular acceleration", "α", "rad/s²"), "n": 1, "xs": [0.5, 1, 1.5, 2, 2.5], "ks": [0.5, 1, 2, 4],
     "ctx": "A student applies different torques to a flywheel and measures its angular acceleration each time.",
     "k": ("the moment of inertia, I", "kg m²", ["the angular momentum, L", "the radius, r", "the angular velocity, ω"])},
    {"ah": True, "y": _v("angular momentum", "L", "kg m²/s"), "x": _v("angular velocity", "ω", "rad/s"), "n": 1, "xs": [1, 2, 3, 4, 5], "ks": [0.2, 0.5, 2],
     "ctx": "A student spins a turntable at different angular velocities and calculates its angular momentum each time.",
     "k": ("the moment of inertia, I", "kg m²", ["the torque, τ", "the radius, r", "the angular acceleration, α"])},
    {"ah": True, "y": _v("linear speed", "v", "m/s"), "x": _v("distance from the axis", "r", "m"), "n": 1, "xs": [0.1, 0.2, 0.3, 0.4, 0.5], "ks": [2, 5, 10],
     "ctx": "Points at different distances from the axis of a rotating disc move at different speeds. The disc rotates at a steady rate.",
     "k": ("the angular velocity, ω", "rad/s", ["the angular acceleration, α", "the period, T", "the torque, τ"])},
    {"ah": True, "y": _v("torque", "τ", "N m"), "x": _v("force", "F", "N"), "n": 1, "xs": [10, 20, 30, 40, 50], "ks": [0.2, 0.5, 1],
     "ctx": "A student applies different forces at the same point on a spanner, at right angles to it, and calculates the torque.",
     "k": ("the perpendicular distance from the axis, r", "m", ["the moment of inertia, I", "the angular momentum, L", "the work done, Ew"])},
    {"ah": True, "y": _v("rotational kinetic energy", "Ekr", "J"), "x": _v("angular velocity", "ω", "rad/s"), "n": 2, "xs": [1, 2, 3, 4, 5], "ks": [0.5, 1, 2.5],
     "ctx": "A flywheel is spun at different angular velocities. A student calculates its rotational kinetic energy each time.",
     "k": ("½I, half the moment of inertia", "kg m²", ["I, the moment of inertia", "the torque, τ", "the angular momentum, L"])},
    {"ah": True, "y": _v("radial acceleration", "ar", "m/s²"), "x": _v("angular velocity", "ω", "rad/s"), "n": 2, "xs": [1, 2, 3, 4, 5], "ks": [0.5, 1, 2],
     "ctx": "A mass moves in a circle of fixed radius at different angular velocities. A student calculates the radial acceleration each time.",
     "k": ("the radius, r", "m", ["the speed, v", "the period, T", "the mass, m"])},
    {"ah": True, "y": _v("centripetal force", "F", "N"), "x": _v("angular velocity", "ω", "rad/s"), "n": 2, "xs": [1, 2, 3, 4, 5], "ks": [0.2, 0.5, 1],
     "ctx": "A mass on a string moves in a horizontal circle at different angular velocities. A student measures the tension (centripetal force).",
     "k": ("m × r, the mass × the radius", "kg m", ["m ÷ r", "the speed, v", "the angular momentum, L"])},
    {"ah": True, "y": _v("radial acceleration", "ar", "m/s²"), "x": _v("speed", "v", "m/s"), "n": 2, "xs": [2, 4, 6, 8, 10], "ks": [0.5, 1, 2],
     "ctx": "A car drives round a circular bend of fixed radius at different speeds. A student calculates the radial acceleration each time.",
     "k": ("1 ÷ r, the reciprocal of the radius", "1/m", ["r, the radius", "the mass, m", "the angular velocity, ω"])},
    {"ah": True, "y": _v("radial acceleration", "ar", "m/s²"), "x": _v("radius", "r", "m"), "n": -1, "xs": [0.5, 1, 2, 4, 5], "ks": [4, 9, 16],
     "ctx": "A car drives round bends of different radii at the same speed. A student calculates the radial acceleration for each bend.",
     "k": ("v², the speed squared", "m²/s²", ["the speed, v", "the angular velocity, ω", "the radius, r"])},
    {"ah": True, "y": _v("angular velocity", "ω", "rad/s"), "x": _v("moment of inertia", "I", "kg m²"), "n": -1, "xs": [0.5, 1, 2, 4, 5], "ks": [2, 4, 10],
     "ctx": "A skater's angular momentum stays the same as she changes her moment of inertia by moving her arms. A student calculates her angular velocity for different moments of inertia.",
     "k": ("the angular momentum, L", "kg m²/s", ["the torque, τ", "the angular acceleration, α", "the radius, r"])},
    {"ah": True, "y": _v("photon energy", "E", "10⁻¹⁹ J"), "x": _v("frequency", "f", "10¹⁴ Hz"), "n": 1, "xs": [4, 5, 6, 7, 8], "ks": [6.63],
     "ctx": "A student calculates the energy of photons of different frequencies.",
     "k": ("the Planck constant, h", "10⁻³⁴ J s", ["the work function, W", "the wavelength, λ", "the speed of light, c"])},
    {"ah": True, "y": _v("wavelength", "λ", "10⁻¹⁰ m"), "x": _v("momentum", "p", "10⁻²⁴ kg m/s"), "n": -1, "xs": [1, 2, 2.5, 5, 10], "ks": [6.63],
     "ctx": "A student calculates the de Broglie wavelength of electrons with different momenta.",
     "k": ("the Planck constant, h", "10⁻³⁴ J s", ["the kinetic energy, Ek", "the frequency, f", "the speed of light, c"])},
    {"ah": True, "y": _v("gravitational field strength", "g", "N/kg"), "x": _v("distance from the centre of a planet", "r", "10⁶ m"), "n": -2, "xs": [2, 4, 5, 8, 10], "ks": [100, 400],
     "ctx": "A student calculates the gravitational field strength at different distances from the centre of a planet.",
     "k": ("GM, the gravitational constant × the mass of the planet", "N/kg × (10⁶ m)²", ["the mass of the planet, M", "G, the gravitational constant", "the radius of the planet, R"])},
    {"ah": True, "y": _v("apparent brightness", "b", "W/m²"), "x": _v("distance", "d", "m"), "n": -2, "xs": [1, 2, 4, 5, 10], "ks": [100, 400],
     "ctx": "A student measures the apparent brightness of a small lamp at different distances from it.",
     "k": ("L ÷ 4π, the luminosity divided by 4π", "W", ["L × 4π", "the luminosity, L", "4πd²"])},
    {"ah": True, "y": _v("wave energy", "E", "μJ"), "x": _v("amplitude", "A", "mm"), "n": 2, "xs": [1, 2, 3, 4, 5], "ks": [2, 5, 10],
     "ctx": "A student measures the energy carried by waves of different amplitudes.",
     "k": ("the constant k, where E = kA²", "μJ/mm²", ["the wavelength, λ", "the frequency, f", "the wave speed, v"])},
    {"ah": True, "y": _v("fringe separation", "Δx", "mm"), "x": _v("distance to the screen", "D", "m"), "n": 1, "xs": [0.5, 1, 1.5, 2, 2.5], "ks": [1, 2, 3],
     "ctx": "In a double-slit experiment a student measures the fringe separation at different distances D from the slits to the screen.",
     "k": ("λ ÷ d, the wavelength ÷ the slit separation", "mm/m", ["λ × d", "d ÷ λ", "the slit separation, d"])},
]


def _fmt(n):
    n = float(f"{n:.3g}")
    return str(int(n)) if n == int(n) else str(n)


def _sup(n):
    return {1: "", -1: "⁻¹", 2: "²", -2: "⁻²"}[n]


def _ent(level):
    if level == "AH":      # AH pupils know the Higher relationships too, but most questions use the AH ones
        ah = [e for e in ENTRIES if e.get("ah")]
        return ah * 2 + [e for e in ENTRIES if e.get("higher")]
    return [e for e in ENTRIES if level == "Higher" and not e.get("ah") or not e.get("higher") and not e.get("ah")]


def _data(e, k=None):
    k = random.choice(e["ks"]) if k is None else k
    xs = e["xs"]
    return k, xs, [k * x ** e["n"] for x in xs]


def _pw(x, p):
    """Label of x to the power p: V, 1/V, V², 1/V²."""
    return {1: x, -1: f"1/{x}", 2: f"{x}²", -2: f"1/{x}²"}[p]


def _punit(u, p):
    wrap = f"({u})" if any(c in u for c in "/ ²") else u
    return {1: u, -1: f"1/{wrap}", 2: f"{wrap}²", -2: f"1/{wrap}²"}[p]


def _axis(v, p):
    return f"{_pw(v['s'], p)} ({_punit(v['u'], p)})"


def _plotted(xs, p):
    return [x ** p for x in xs]


def _through_origin(ys, xs):
    r = [y / x for y, x in zip(ys, xs)]
    return all(abs(q - r[0]) <= 1e-6 * abs(r[0]) for q in r)


def _table(e, xs, ys):
    head = f"| {e['x']['s']} ({e['x']['u']}) | " + " | ".join(_fmt(x) for x in xs) + " |"
    sep = "|---|" + "---|" * len(xs)
    row = f"| {e['y']['s']} ({e['y']['u']}) | " + " | ".join(_fmt(y) for y in ys) + " |"
    return "\n".join([head, sep, row])


def _fig(xl, yl, xs, ys, line=False, curve=None, marks=()):
    fig = go.Figure()
    xmax, ymax = max(xs) * 1.12, max(ys) * 1.15
    if line:
        k = ys[0] / xs[0]
        ex = min(xmax, ymax / k)
        fig.add_trace(go.Scatter(x=[0, ex], y=[0, k * ex], mode="lines", line=dict(color=_LINE, width=3), showlegend=False, hoverinfo="skip"))
    if curve:
        cx = [min(xs) * 0.6 + (xmax - min(xs) * 0.6) * i / 80 for i in range(81)]
        pts = [(x, curve(x)) for x in cx if curve(x) <= ymax]
        fig.add_trace(go.Scatter(x=[p[0] for p in pts], y=[p[1] for p in pts], mode="lines", line=dict(color=_LINE, width=3), showlegend=False, hoverinfo="skip"))
    fig.add_trace(go.Scatter(x=xs, y=ys, mode="markers", marker=dict(color=_POINT, size=9), showlegend=False))
    for (mx, my) in marks:
        fig.add_trace(go.Scatter(x=[mx], y=[my], mode="markers+text", text=[f"({_fmt(mx)}, {_fmt(my)})"], textposition="top right",
                                 textfont=dict(size=13, color=_MARK), marker=dict(color=_MARK, size=13, symbol="circle-open", line=dict(width=3)), showlegend=False))
        fig.add_shape(type="line", x0=0, x1=mx, y0=my, y1=my, line=dict(color=_MARK, width=1.5, dash="dash"))
        fig.add_shape(type="line", x0=mx, x1=mx, y0=0, y1=my, line=dict(color=_MARK, width=1.5, dash="dash"))
    fig.update_xaxes(title_text=xl, range=[0, xmax], zeroline=True, zerolinecolor=_AXIS, gridcolor=_GRID, linecolor=_AXIS)
    fig.update_yaxes(title_text=yl, range=[0, ymax], zeroline=True, zerolinecolor=_AXIS, gridcolor=_GRID, linecolor=_AXIS)
    fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", margin=dict(l=55, r=20, t=20, b=50), height=330, showlegend=False,
                      font=dict(size=12))
    return fig


NOTES = """
## Skills: Proportional thinking

A graph is a **straight line through the origin** when one quantity is **directly proportional** to what is plotted on the x-axis.

| If… | …plot | The gradient is |
|---|---|---|
| y is **directly proportional** to x (y ∝ x) | y against x | y ÷ x, a constant |
| y is **inversely proportional** to x (y ∝ 1/x) | y against **1/x** | y × x, a constant |
| y ∝ x² (Higher) | y against **x²** | y ÷ x², a constant |
| y ∝ 1/x² (an **inverse square law**, Higher) | y against **1/x²** | y × x², a constant |

How to tell: **double** x. If y doubles it is direct; if y halves it is inverse; if y becomes four times bigger it is ∝ x²;
if y becomes one quarter it is ∝ 1/x².

The gradient of a straight line through the origin is the **constant** in the relationship, and it usually has a meaning: in
V = IR the gradient of V against I is the resistance R; in d = vt the gradient of d against t is the speed v.
"""


def _classify(text, correct, distractors, level, figure=None, qtype="Proportional Thinking", topic="Skills"):
    options = [correct] + [d["value"] for d in distractors]
    random.shuffle(options)
    q = PhysicsQuestion(
        question_text=text, correct_answer=correct, unit="",
        distractors=[{"value": d["value"], "mistake": d["mistake"], "working": []} for d in distractors],
        working=[{"type": "text", "content": f"The correct answer is: **{correct}**"}],
        notes=NOTES, topic=topic, question_type=qtype, level=level,
        metadata={"type": "classification", "options": options},
    )
    if figure is not None:
        q.metadata["main_figure"] = figure
    return q


def _rule(e):
    n = e["n"]
    return {1: f"{e['y']['n']} is directly proportional to {e['x']['n']}: when {e['x']['s']} doubles, {e['y']['s']} doubles.",
            -1: f"{e['y']['n']} is inversely proportional to {e['x']['n']}: when {e['x']['s']} doubles, {e['y']['s']} halves.",
            2: f"{e['y']['n']} is proportional to {e['x']['n']} squared: when {e['x']['s']} doubles, {e['y']['s']} is four times bigger.",
            -2: f"{e['y']['n']} is inversely proportional to the square of {e['x']['n']}: when {e['x']['s']} doubles, {e['y']['s']} falls to a quarter."}[n]


def _const_text(e, p):
    """The 'y ÷ x = constant' statement for a straight line of y against x**p."""
    y, x = e["y"]["s"], e["x"]["s"]
    return {1: f"{y} ÷ {x} = constant", -1: f"{y} × {x} = constant", 2: f"{y} ÷ {x}² = constant", -2: f"{y} × {x}² = constant"}[p]


# ── 1. Choose the axes ───────────────────────────────────────────────────────

def gen_choose_axes(level="N5"):
    e = random.choice(_ent(level))
    k, xs, ys = _data(e)
    n = e["n"]
    yn, xn = e["y"]["s"], e["x"]["s"]
    powers = (1, -1, 2, -2) if level in ("Higher", "AH") else (1, -1)
    cands = [(yp, xp) for yp in (1, -1) for xp in powers]
    bad = [(yp, xp) for yp, xp in cands if not _through_origin(_plotted(ys, yp), _plotted(xs, xp))]
    correct = (1, n)
    random.shuffle(bad)
    bad = bad[:3 if level in ("Higher", "AH") else 2]
    lab = lambda yp, xp: f"{_pw(yn, yp)} against {_pw(xn, xp)}"
    why = lambda yp, xp: f"That graph is a curve, not a straight line through the origin: {_rule(e)}"
    q = _classify(
        f"{e['ctx']}\n\n" + _table(e, xs, ys) +
        "\n\n**Which graph would give a straight line through the origin?**",
        lab(*correct), [{"value": lab(*b), "mistake": why(*b)} for b in bad], level, qtype="Choose the Axes")
    q.working = [{"type": "text", "content": _rule(e)},
                 {"type": "text", "content": f"So plot **{lab(*correct)}**: the points then lie on a straight line through the origin."}]
    return q


# ── 2. Name the relationship from a graph ────────────────────────────────────

def gen_name_relationship(level="N5"):
    e = random.choice(_ent(level))
    k, xs, ys = _data(e)
    n, yn, xn = e["n"], e["y"]["s"], e["x"]["s"]
    # a curve of y against x (with two marked points, x doubled) for inverse relationships, else a straight line
    pair = next(((a, b) for a in xs for b in xs if abs(b - 2 * a) < 1e-9), None) if n < 0 else None
    use_curve = bool(pair) and random.random() < 0.5
    if use_curve:
        a, b = pair
        fig = _fig(_axis(e["x"], 1), _axis(e["y"], 1), xs, ys, curve=lambda x: k * x ** n, marks=[(a, k * a ** n), (b, k * b ** n)])
        intro = f"{e['ctx']} The graph shows the results."
        text = intro + "\n\n**Which statement describes the relationship between " + f"{yn} and {xn}?**"
    else:
        fig = _fig(_axis(e["x"], n), _axis(e["y"], 1), _plotted(xs, n), ys, line=True)
        text = f"{e['ctx']} The graph shows the results.\n\n**Which statement describes the relationship between {yn} and {xn}?**"
    correct = _const_text(e, n)
    others = [p for p in ((1, -1, 2, -2) if level in ("Higher", "AH") else (1, -1)) if p != n]
    dis = [{"value": _const_text(e, p), "mistake": f"That is the relationship for {_rule(dict(e, n=p)).split(':')[0].split(' is ', 1)[1] if False else ''}"} for p in others]
    dis = [{"value": _const_text(e, p), "mistake": f"Check what happens when {xn} doubles. {_rule(e)} So {correct}, not {_const_text(e, p)}."} for p in others]
    if level not in ("Higher", "AH"):
        dis += [{"value": f"{yn} + {xn} = constant", "mistake": f"Adding is not proportion. {_rule(e)} So {correct}."},
                {"value": f"{yn} − {xn} = constant", "mistake": f"Subtracting is not proportion. {_rule(e)} So {correct}."}]
    random.shuffle(dis)
    q = _classify(text, correct, dis[:3], level, figure=fig, qtype="Name the Relationship")
    if use_curve:
        q.working = [{"type": "text", "content": f"The curve falls: when {xn} doubles from {_fmt(pair[0])} to {_fmt(pair[1])}, {yn} changes from {_fmt(k * pair[0] ** n)} to {_fmt(k * pair[1] ** n)}."},
                     {"type": "text", "content": f"{_rule(e)} So **{correct}**."}]
    else:
        q.working = [{"type": "text", "content": f"The graph of {yn} against {_pw(xn, n)} is a straight line through the origin, so {yn} ∝ {_pw(xn, n)}."},
                     {"type": "text", "content": f"{_rule(e)} So **{correct}**."}]
    return q


_CMP = {  # (y, x, n): compare the gradient with the relationships sheet
    ("V", "I", 1): "Compare with V = IR. Rearranging gives R = V ÷ I, so the gradient is a resistance.",
    ("d", "t", 1): "Compare with d = v̄t. Rearranging gives v̄ = d ÷ t, so the gradient is an average speed.",
    ("Q", "t", 1): "Compare with Q = It. Rearranging gives I = Q ÷ t, so the gradient is a current.",
    ("F", "a", 1): "Compare with F = ma. Rearranging gives m = F ÷ a, so the gradient is a mass.",
    ("E", "t", 1): "Compare with P = E ÷ t. The gradient is E ÷ t, so it is a power.",
    ("Ew", "d", 1): "Compare with Ew = Fd. Rearranging gives F = Ew ÷ d, so the gradient is a force.",
    ("Eh", "ΔT", 1): "Compare with Eh = cmΔT. Rearranging gives cm = Eh ÷ ΔT, so the gradient is the specific heat capacity × the mass.",
    ("p", "T", 1): "For a fixed volume of gas, p ÷ T is constant (p₁ ÷ T₁ = p₂ ÷ T₂). The gradient is that constant, p ÷ T.",
    ("V", "T", 1): "For a gas at constant pressure, V ÷ T is constant (V₁ ÷ T₁ = V₂ ÷ T₂). The gradient is that constant, V ÷ T.",
    ("p", "V", -1): "For a fixed mass of gas at constant temperature, p × V is constant (p₁V₁ = p₂V₂). The gradient is that constant, p × V.",
    ("I", "R", -1): "Compare with V = IR. The gradient is I × R, which is a voltage.",
    ("f", "λ", -1): "Compare with v = fλ. The gradient is f × λ, which is a wave speed.",
    ("t", "v", -1): "Compare with d = v̄t. The gradient is t × v, which is a distance.",
    ("a", "m", -1): "Compare with F = ma. The gradient is a × m, which is a force.",
    ("p", "A", -1): "Compare with p = F ÷ A. Rearranging gives F = p × A, so the gradient is a force.",
    ("Ek", "v", 2): "Compare with Ek = ½mv². Rearranging gives ½m = Ek ÷ v², so the gradient is half the mass.",
    ("P", "I", 2): "Compare with P = I²R. Rearranging gives R = P ÷ I², so the gradient is a resistance.",
    ("I", "d", -2): "For a point source I = k ÷ d². Rearranging gives k = I × d², so the gradient is the constant k.",
    ("Ep", "h", 1): "Compare with Ep = mgh. Rearranging gives mg = Ep ÷ h, so the gradient is a weight (mg).",
    ("p", "v", 1): "Compare with p = mv. Rearranging gives m = p ÷ v, so the gradient is a mass.",
    ("τ", "α", 1): "Compare with τ = Iα. Rearranging gives I = τ ÷ α, so the gradient is the moment of inertia.",
    ("L", "ω", 1): "Compare with L = Iω. Rearranging gives I = L ÷ ω, so the gradient is the moment of inertia.",
    ("v", "r", 1): "Compare with v = rω. Rearranging gives ω = v ÷ r, so the gradient is the angular velocity.",
    ("τ", "F", 1): "Compare with τ = Fr. Rearranging gives r = τ ÷ F, so the gradient is the perpendicular distance r.",
    ("Ekr", "ω", 2): "Compare with Ek = ½Iω². Rearranging gives ½I = Ek ÷ ω², so the gradient is half the moment of inertia.",
    ("ar", "ω", 2): "Compare with ar = rω². Rearranging gives r = ar ÷ ω², so the gradient is the radius.",
    ("F", "ω", 2): "Compare with F = mrω². Rearranging gives mr = F ÷ ω², so the gradient is the mass × the radius.",
    ("ar", "v", 2): "Compare with ar = v² ÷ r. Rearranging gives 1 ÷ r = ar ÷ v², so the gradient is the reciprocal of the radius.",
    ("ar", "r", -1): "Compare with ar = v² ÷ r. The gradient is ar × r, which is v², the speed squared.",
    ("ω", "I", -1): "Compare with L = Iω. The gradient is ω × I, which is the angular momentum L.",
    ("E", "f", 1): "Compare with E = hf. Rearranging gives h = E ÷ f, so the gradient is the Planck constant.",
    ("λ", "p", -1): "Compare with λ = h ÷ p. The gradient is λ × p, which is the Planck constant h.",
    ("g", "r", -2): "Compare with g = GM ÷ r². The gradient is g × r², which is GM.",
    ("b", "d", -2): "Compare with b = L ÷ 4πd². The gradient is b × d², which is L ÷ 4π.",
    ("E", "A", 2): "Compare with E = kA². Rearranging gives k = E ÷ A², so the gradient is the constant k.",
    ("Δx", "D", 1): "Compare with Δx = λD ÷ d. Rearranging gives λ ÷ d = Δx ÷ D, so the gradient is the wavelength ÷ the slit separation.",
    ("Q", "V", 1): "Compare with Q = CV. Rearranging gives C = Q ÷ V, so the gradient is a capacitance.",
}


def _why(e):
    """Explains the gradient from the quantities it is made of, then compares with the relationships sheet."""
    n, y, x = e["n"], e["y"], e["x"]
    xs_ = _pw(x["s"], n)
    if n > 0:
        base = (f"The gradient is the change in {y['n']} ÷ the change in {x['n'] if n == 1 else x['s'] + '²'} "
                f"({y['u']} ÷ {_punit(x['u'], n)}), so on this graph it is {y['n']} ÷ {x['n']}{' squared' if n == 2 else ''}.")
    else:
        base = (f"The gradient is the change in {y['n']} ÷ the change in {xs_}, which works out as "
                f"{y['n']} × {x['n']}{' squared' if n == -2 else ''}.")
    return f"{base} {_CMP[(y['s'], x['s'], n)]}"


# ── 3. What the gradient equals ──────────────────────────────────────────────

def gen_gradient_meaning(level="N5"):
    e = random.choice(_ent(level))
    k, xs, ys = _data(e)
    n, yn, xn = e["n"], e["y"]["s"], e["x"]["s"]
    name, unit, bad = e["k"]
    fig = _fig(_axis(e["x"], n), _axis(e["y"], 1), _plotted(xs, n), ys, line=True)
    q = _classify(f"{e['ctx']} The graph shows the results. It is a straight line through the origin.\n\n**What is the gradient of the graph equal to?**",
                  name, [{"value": b, "mistake": f"{_why(e)} So the gradient is {name}, not {b}."} for b in bad],
                  level, figure=fig, qtype="What the Gradient Equals")
    q.working = [{"type": "text", "content": _why(e)},
                 {"type": "text", "content": f"So the gradient is **{name}**."}]
    return q


# ── 4. Gradient value ────────────────────────────────────────────────────────

def gen_gradient_value(level="N5"):
    e = random.choice(_ent(level))
    k, xs, ys = _data(e)
    n, yn, xn = e["n"], e["y"]["s"], e["x"]["s"]
    px = _plotted(xs, n)
    i, j = random.choice([(0, 2), (1, 3), (1, 4), (0, 3)])
    x1, y1, x2, y2 = px[i], ys[i], px[j], ys[j]
    # use readable numbers: round the marked values as displayed
    x1, y1, x2, y2 = (float(f"{v:.3g}") for v in (x1, y1, x2, y2))
    dy, dx = y2 - y1, x2 - x1
    grad = dy / dx
    name, unit, _ = e["k"]
    xl = _pw(xn, n)
    fig = _fig(_axis(e["x"], n), _axis(e["y"], 1), px, ys, line=True, marks=[(x1, y1), (x2, y2)])
    cands = [(1 / grad, "Divided the wrong way round: gradient = change in x ÷ change in y."),
             (dy, "That is only the change in y. Divide by the change in x as well."),
             (y2 / (x2 - x1 if x2 != x1 else 1), "Used the y value of one point but the change in x. Use the change in y and the change in x."),
             (dx, "That is only the change in x. The gradient is change in y ÷ change in x."),
             (grad * 2, "Check the subtraction: use (y₂ − y₁) and (x₂ − x₁).")]
    opts, seen = [{"value": grad, "mistake": None,
                   "working": [{"type": "text", "content": "gradient = (y₂ − y₁) ÷ (x₂ − x₁)"},
                               {"type": "text", "content": f"gradient = ({_fmt(y2)} − {_fmt(y1)}) ÷ ({_fmt(x2)} − {_fmt(x1)})"},
                               {"type": "text", "content": f"gradient = {_fmt(dy)} ÷ {_fmt(dx)} = {_fmt(grad)} {unit}"},
                               {"type": "text", "content": _why(e)}]}], [grad]
    for v, why in cands:
        if all(abs(v - s) > 0.04 * abs(s) for s in seen) and v > 0:
            seen.append(v)
            opts.append({"value": v, "mistake": why, "working": []})
        if len(opts) == 4:
            break
    for m in (2, 0.5, 10, 0.1, 3, 5):
        if len(opts) >= 4:
            break
        v = grad * m
        if all(abs(v - s_) > 0.04 * abs(s_) for s_ in seen):
            seen.append(v)
            opts.append({"value": v, "mistake": "Check the subtraction and the division: gradient = (y₂ − y₁) ÷ (x₂ − x₁).", "working": []})
    text = (f"{e['ctx']} The graph shows the results, with two points on the line marked.\n\n"
            f"**Calculate the gradient of the graph.**")
    q = make_question(text, grad, opts, unit,
                      scaffold=[{"question": f"Change in {yn} between the two marked points ({e['y']['u']})", "answer": dy, "unit": e["y"]["u"]},
                                {"question": f"Change in {xl} between the two marked points ({_punit(e['x']['u'], n)})", "answer": dx, "unit": _punit(e["x"]["u"], n)}],
                      notes=NOTES, topic="Skills", question_type="Gradient Value", level=level)
    q.metadata["main_figure"] = fig
    q.working = opts[0]["working"]
    return q


# ── Higher: inverse square laws ──────────────────────────────────────────────

_ISL = [  # (quantity, source, "distance" word, symbol of distance)
    ("irradiance of the light", "a point source of light", "distance from the source", "d"),
    ("gravitational force on the satellite", "the centre of the planet", "distance from the centre of the planet", "r"),
    ("irradiance of the light", "a small lamp", "distance from the lamp", "d"),
]


def _factor_phrase(f):
    """'It is multiplied by 4' / 'It is divided by 9' for a factor f (a power of a whole number or its reciprocal)."""
    return f"It is multiplied by {_fmt(f)}" if f >= 1 else f"It is divided by {_fmt(1 / f)}"


def gen_isl_factor(level="Higher"):
    quantity, src, dword, sym = random.choice(_ISL)
    m = random.choice([2, 3, 4, 5, 0.5])
    how = "**halved**" if m < 1 else f"**multiplied by {_fmt(m)}** (it becomes {_fmt(m)} times as far away)"
    text = f"The {dword} is {how}. What happens to the {quantity}?"
    right = 1 / m ** 2
    correct = _factor_phrase(right)
    wrong = [(1 / m, "That is inverse proportion (1/d). Light and gravity follow an inverse **square** law: square the factor."),
             (m, "The quantity gets smaller as the distance increases, so it is divided, not multiplied."),
             (m ** 2, "The quantity gets smaller as the distance increases, so it is divided, not multiplied.")]
    dis = [{"value": _factor_phrase(f), "mistake": why} for f, why in wrong]
    q = _classify(text, correct, dis, level, qtype="Inverse Square Laws: Changing the Distance", topic="Skills")
    q.working = [{"type": "text", "content": "For an inverse square law, quantity ∝ 1/distance², so quantity × distance² = constant."},
                 {"type": "text", "content": f"Distance × {_fmt(m)} means 1/distance² is multiplied by 1/{_fmt(m)}² = {_fmt(right)}. **{correct}.**"}]
    return q


def gen_isl_calc(level="Higher"):
    d1 = random.choice([1, 2, 3, 4, 5])
    f = random.choice([2, 3, 4, 5])
    d2 = round(d1 * f if random.random() < 0.6 else d1 / f if d1 % f == 0 else d1 * f, 2)
    k = random.choice([36, 48, 72, 90, 120, 180, 200, 360])
    I1 = round(k / d1 ** 2, 3)
    I2 = k / d2 ** 2
    kk = I1 * d1 ** 2
    text = (f"A small lamp acts as a point source of light. At a distance of {_fmt(d1)} m from the lamp the irradiance is {_fmt(I1)} W/m².\n\n"
            f"**Calculate the irradiance at a distance of {_fmt(d2)} m from the lamp.**")
    ans = kk / d2 ** 2
    wrong = [(I1 * d2 / d1, "That uses inverse proportion (I × d = constant). Light follows an inverse **square** law: I × d² = constant."),
             (I1 * (d1 / d2), "That uses inverse proportion. Use I × d² = constant."),
             (I1 * (d2 / d1) ** 2, "That multiplies by the square of the distance ratio; the irradiance falls as the distance increases, so divide."),
             (kk / d2, "Square the distance: I = k ÷ d²."), (kk * d2 ** 2, "Divide by d², do not multiply.")]
    opts, seen = [{"value": ans, "mistake": None,
                   "working": [{"type": "text", "content": "I₁d₁² = I₂d₂²"},
                               {"type": "text", "content": f"{_fmt(I1)} × {_fmt(d1)}² = I₂ × {_fmt(d2)}²"},
                               {"type": "text", "content": f"I₂ = {_fmt(kk)} ÷ {_fmt(d2 ** 2)} = {_fmt(ans)} W/m²"}]}], [ans]
    for v, why in wrong:
        if all(abs(v - s) > 0.04 * abs(s) for s in seen) and v > 0:
            seen.append(v); opts.append({"value": v, "mistake": why, "working": []})
        if len(opts) == 4:
            break
    return make_question(text, ans, opts, "W/m²",
                         scaffold=[{"question": f"Work out the constant k = I × d² (W)", "answer": kk, "unit": "W"}],
                         notes=NOTES, topic="Skills", question_type="Inverse Square Laws: Calculation", level=level)


def gen_isl_gravity(level="AH"):
    """g at a multiple of the planet's radius from its centre: g₁r₁² = g₂r₂²."""
    g1 = random.choice([3.7, 9.8, 24.8, 1.6])
    f = random.choice([2, 3, 4, 5])
    text = (f"The gravitational field strength at the surface of a planet, a distance R from its centre, is {_fmt(g1)} N/kg.\n\n"
            f"**Calculate the gravitational field strength at a distance of {f}R from the centre of the planet.**")
    ans = g1 / f ** 2
    wrong = [(g1 / f, "That uses inverse proportion. Gravity follows an inverse **square** law: g × r² = constant."),
             (g1 / (f - 1) ** 2, f"The distance from the centre is {f}R, not {f - 1}R: the surface is already R from the centre."),
             (g1 * f ** 2, "Gravitational field strength falls with distance, so divide by the square of the factor."),
             (g1 * f, "Gravitational field strength falls with distance, so divide.")]
    opts, seen = [{"value": ans, "mistake": None,
                   "working": [{"type": "text", "content": "g₁r₁² = g₂r₂²  (g = GM ÷ r², so g × r² = GM is constant)"},
                               {"type": "text", "content": f"{_fmt(g1)} × R² = g₂ × ({f}R)²"},
                               {"type": "text", "content": f"g₂ = {_fmt(g1)} ÷ {f ** 2} = {_fmt(ans)} N/kg"}]}], [ans]
    for v, why in wrong:
        if all(abs(v - s_) > 0.04 * abs(s_) for s_ in seen) and v > 0:
            seen.append(v); opts.append({"value": v, "mistake": why, "working": []})
        if len(opts) == 4:
            break
    return make_question(text, ans, opts, "N/kg",
                         scaffold=[{"question": "By what factor does 1/r² change when r is multiplied by " + str(f) + "? (give it as a decimal)", "answer": 1 / f ** 2, "unit": ""}],
                         notes=NOTES, topic="Skills", question_type="Inverse Square Laws: Calculation", level=level)


def gen_isl_calc_ah(level="AH"):
    return random.choice([gen_isl_calc, gen_isl_gravity])(level=level)


GENERATORS = {
    "Choose the Axes": gen_choose_axes,
    "Name the Relationship": gen_name_relationship,
    "What the Gradient Equals": gen_gradient_meaning,
    "Gradient Value": gen_gradient_value,
}
INVERSE_SQUARE_AH = {
    "Changing the Distance": gen_isl_factor,
    "Calculation": gen_isl_calc_ah,
    "Choose the Axes": gen_choose_axes,
}
INVERSE_SQUARE = {
    "Changing the Distance": gen_isl_factor,
    "Calculation": gen_isl_calc,
    "Choose the Axes": gen_choose_axes,
}
