"""N5 Electricity — exam-style questions that cut across the unit's topics, like SQA paper questions.

Recognised wrong answers follow the N5 marking instructions and course reports: mA/minutes/kΩ not
converted, series and parallel rules swapped, 1/R_T left uninverted, the supply voltage used across
one component, the wrong form of the power relationship, and a fuse rated below the working current.
"""
import math
import random

from topics.exam_style.base import Exam, T, fmt, graph, ltx, pick, sig
from utils.circuit_diagram import comp, divider, loop_circuit, par

UNIT = "Electricity"
E_CHARGE = 1.6e-19


def _notes(title, body):
    return f"## {title} — exam technique\n\n{body}"


NOTES = {
    "Current": _notes("Current", r"""
$Q = It$ — current is the **rate of flow of charge** (1 A = 1 C per second). Convert mA → A (÷ 1000) and minutes/hours → s.

In a metal wire the charge carriers are **electrons**.
"""),
    "Ohm's Law": _notes("Ohm's law", r"""
$V = IR$ — convert mA → A and kΩ → Ω.

- A V–I graph that is a straight line through the origin → **constant resistance**; $R$ = gradient = $V/I$.
- A filament lamp's resistance **increases** as its temperature increases.
"""),
    "Resistors": _notes("Resistors", r"""
Series: $R_T = R_1 + R_2 + \dots$ &nbsp;&nbsp; Parallel: $\frac{1}{R_T} = \frac{1}{R_1} + \frac{1}{R_2} + \dots$ — remember to **invert** at the end.

- Adding a resistor in **series** increases $R_T$; adding one in **parallel** decreases $R_T$.
- The total resistance of a parallel combination is smaller than the smallest branch.
"""),
    "Electrical Power": _notes("Electrical power", r"""
$P = IV$ &nbsp; $P = I^2R$ &nbsp; $P = \frac{V^2}{R}$ &nbsp; $E = Pt$ — power is energy **per second** (W = J/s).

Choose the form of the power relationship that uses the quantities you know. Time in **seconds**.
"""),
    "Potential Divider": _notes("Potential dividers", r"""
Two resistors in series share the supply voltage, and the **same current** is in both. Use $V = IR$ **twice**:

1. $R_T = R_1 + R_2$, then $V = IR$ with the supply voltage and $R_T$ to find $I$.
2. $V = IR$ again with that current and the resistor you want the voltage across.

- The larger resistor gets the larger share of the supply voltage.
- **LED and series resistor** is a potential divider too: $V_R = V_s - V_{LED}$, then $R = V_R \div I$.
- Thermistor: resistance **decreases** as temperature increases. LDR: resistance **decreases** as light level increases.
"""),
    "Circuits": _notes("Circuits", r"""
**Series:** same current everywhere; supply voltage = sum of the component voltages.
**Parallel:** same voltage across each branch; supply current = sum of the branch currents.

Ammeters go in **series**; voltmeters go in **parallel** across the component.
"""),
    "Charge Carriers": _notes("Charge carriers", r"""
$Q = It$; charge on one electron $= 1.6 \times 10^{-19}$ C, so number of electrons $= Q \div 1.6\times10^{-19}$.

- d.c. — charges flow in **one direction only**; a.c. — the direction of flow **changes regularly**.
- A charged particle in an electric field experiences a **force**.
"""),
    "Potential Difference": _notes("Potential difference", r"""
$E_w = QV$ — the potential difference (voltage) is the **energy transferred per unit charge** (1 V = 1 J per coulomb).

$R$ = gradient of a V–I graph = $\frac{\Delta V}{\Delta I}$.
"""),
    "Circuit Rules": _notes("Circuit rules", r"""
**Series:** $I_1 = I_2 = I_s$, $V_s = V_1 + V_2$. **Parallel:** $V_1 = V_2 = V_s$, $I_s = I_1 + I_2$.

Adding a lamp in series → greater total resistance → smaller current → lamps dimmer. Adding a lamp in parallel → each lamp still has the full supply voltage.
"""),
    "Resistance of a Wire": _notes("Resistance of a wire", r"""
The resistance of a wire depends on its **length**, its **cross-sectional area (thickness)**, the **material** and its **temperature**.

- Longer wire → greater resistance. Thicker wire (larger cross-sectional area) → **smaller** resistance.
- A metal wire's resistance increases as its temperature increases.
"""),
    "LEDs and Transistor Switches": _notes("LEDs and transistor switches", r"""
**LED:** a series resistor limits the current. $V_R = V_s - V_{LED}$, then $R = V_R \div I$.

**Transistor switch:** a potential divider (with an LDR or thermistor) sets the voltage across the transistor's input.
When that voltage reaches the switching value (e.g. 0.7 V for an NPN transistor) the transistor switches **on** and the output device operates.
"""),
    "Transistor Switches": _notes("Transistor switches", r"""
**Transistor switch:** a potential divider (with an LDR or thermistor) sets the voltage across the transistor's input. When that voltage reaches the switching value the transistor switches **on**.

Explain in four steps: sensor resistance changes → voltage across the sensor changes (LURVD / TURVD) → voltage across the transistor reaches the switching voltage → device switches on. The transistor is across the **bottom** component: with the sensor at the bottom it switches on when the sensor's resistance **increases**; with the sensor at the top, when it **decreases**.
"""),
    "Power and Fuses": _notes("Power and fuses", r"""
$P = IV$ &nbsp; $P = I^2R$ &nbsp; $P = \frac{V^2}{R}$ &nbsp; $E = Pt$. Mains voltage = 230 V.

**Fuse:** choose the rating just **above** the normal operating current (3 A or 13 A). The fuse protects the **flex (cable)** from overheating.
"""),
}


def _ex(level):
    return Exam(UNIT, level, NOTES)


def _par(*rs):
    return 1 / sum(1 / r for r in rs)


# ════════════════ Kitchen appliance: current → fuse → resistance → energy → charge ════════════════

def kitchen_appliance(level="N5"):
    ex = _ex(level)
    name, P = random.choice([("toaster", 1100), ("kettle", 2200), ("microwave", 800), ("food mixer", 400), ("iron", 1800)])
    I = P / 230
    ex.on("Electrical Power").num("Calculate the current in the appliance when it is operating.", I, "A",
        wrong=[(P * 230, "I = P ÷ V."), (230 / P, "I = P ÷ V.")],
        working=[r"P = IV \Rightarrow I = \frac{P}{V}", rf"I = \frac{{{P}}}{{230}} = {ltx(I)}\ \text{{A}}"])
    fuse = "3 A" if I < 3 else "13 A"
    ex.on("Power and Fuses").choice("Which fuse should be fitted in the plug?", fuse,
        [("13 A" if fuse == "3 A" else "3 A", "Choose the rating just ABOVE the normal current."),
         ("30 A", "Too high — the flex could overheat without the fuse melting."), ("1 A", "That would melt in normal use.")])
    R = 230 / sig(I)
    ex.on("Ohm's Law").num("Calculate the resistance of the appliance when it is operating.", R, "Ω",
        wrong=[(sig(I) / 230, "R = V ÷ I."), (230 * sig(I), "R = V ÷ I.")],
        working=[rf"R = \frac{{V}}{{I}} = \frac{{230}}{{{ltx(I)}}} = {ltx(R)}\ \Omega"])
    mins = pick(2, 3, 4, 5)
    E = P * mins * 60
    ex.on("Electrical Power").num(f"The {name} is used for {mins} minutes. Calculate the energy it uses.", E, "J",
        wrong=[(P * mins, "Convert minutes to seconds."), (P / (mins * 60), "E = P × t.")],
        working=[rf"E = Pt = {P} \times ({mins} \times 60) = {ltx(E)}\ \text{{J}}"])
    Q = sig(I) * mins * 60
    ex.on("Current").num("Calculate the charge that flows through the appliance in this time.", Q, "C",
        wrong=[(sig(I) * mins, "Convert minutes to seconds."), (sig(I) / (mins * 60), "Q = I × t.")],
        working=[rf"Q = It = {ltx(I)} \times {mins * 60} = {ltx(Q)}\ \text{{C}}"])
    ex.on("Power and Fuses").choice("What is the purpose of the fuse?",
        "To protect the flex — it melts and breaks the circuit if the current becomes too large.",
        [("To protect the user from every electric shock.", "The fuse protects the flex (cable)."),
         ("To reduce the power of the appliance.", "A fuse doesn't change the power."),
         ("To keep the voltage at 230 V.", "It breaks the circuit when the current is too high.")])
    return ex.build(f"A {name} is rated at {P} W and is connected to the 230 V mains.")


# ════════════════ Charging a phone: Q = It → electrons → Ew = QV → P = IV ════════════════

def phone_charger(level="N5"):
    ex = _ex(level)
    I_mA, hrs, V = pick(500, 750, 1000, 1500), pick(1.5, 2, 2.5), 5.0
    I = I_mA / 1000
    Q = I * hrs * 3600
    ex.on("Current").num(f"The charger supplies {I_mA} mA for {hrs:g} hours. Calculate the charge that flows.", Q, "C",
        wrong=[(I_mA * hrs * 3600, "Convert mA to A."), (I * hrs, "Convert hours to seconds."), (I_mA * hrs, "Convert to A and s.")],
        working=[rf"Q = It = {I:g} \times ({hrs:g} \times 3600) = {ltx(Q)}\ \text{{C}}"],
        scaffold=[("Current in A?", I, "A"), ("Time in s?", hrs * 3600, "s")])
    N = sig(Q) / 1.6e-19
    ex.on("Charge Carriers").num("Calculate the number of electrons that flow (charge on an electron = 1.6 × 10⁻¹⁹ C).", N, "",
        wrong=[(sig(Q) * 1.6e-19, "Divide by the charge on one electron.")],
        working=[rf"N = \frac{{Q}}{{e}} = \frac{{{ltx(Q)}}}{{1.6\times10^{{-19}}}} = {ltx(N)}"])
    E = sig(Q) * V
    ex.on("Potential Difference").num(f"The charger's output is {V:g} V. Calculate the energy transferred to the phone.", E, "J",
        wrong=[(sig(Q) / V, "Ew = Q × V."), (I * V, "That's the power — Ew = QV.")],
        working=[rf"E_w = QV = {ltx(Q)} \times {V:g} = {ltx(E)}\ \text{{J}}"])
    ex.on("Electrical Power").num("Calculate the power output of the charger.", I * V, "W",
        wrong=[(I_mA * V, "Convert mA to A."), (V / I, "That's the resistance; P = IV.")],
        working=[rf"P = IV = {I:g} \times {V:g} = {ltx(I * V)}\ \text{{W}}"])
    ex.on("Charge Carriers").choice("The charger changes the a.c. mains into d.c. What is the difference between a.c. and d.c.?",
        "In d.c. charges flow in one direction only; in a.c. the direction of flow changes regularly.",
        [("a.c. is always a bigger current than d.c.", "The difference is the direction of flow."),
         ("In a.c. charges flow one way; in d.c. the direction changes.", "The other way round."),
         ("d.c. can only be produced by batteries.", "It's about the direction of flow.")])
    return ex.build("A mobile phone is charged from a USB charger.")


# ════════════════ Night light: LDR divider → transistor → LED resistor ════════════════

def night_light(level="N5"):
    ex = _ex(level)
    Vs, Rf = pick(5, 6, 9), pick(2200, 4700, 10000)
    Rldr = pick(1000, 1500, 25000, 40000)
    I_nl = Vs / (Rf + Rldr)
    V_ldr = I_nl * Rldr
    ex.on("Potential Divider").num(f"In the current light level the LDR's resistance is {Rldr} Ω. Calculate the voltage across the LDR.", V_ldr, "V",
        wrong=[(I_nl * Rf, "That's the voltage across the fixed resistor."), (Rldr / Rf * Vs, "Find the current with the TOTAL resistance, then V = IR with the LDR's resistance.")],
        working=[rf"R_T = {Rf} + {Rldr} = {Rf + Rldr}\ \Omega", rf"V = IR \Rightarrow {Vs} = I \times {Rf + Rldr} \Rightarrow I = {ltx(I_nl)}\ \text{{A}}",
                 rf"V_{{LDR}} = {ltx(I_nl)} \times {Rldr} = {ltx(V_ldr)}\ \text{{V}}"],
        scaffold=[("Current in the circuit, in A?", I_nl, "A")])
    on = V_ldr >= 0.7
    ex.on("LEDs and Transistor Switches").choice("The transistor switches on when the voltage across the LDR reaches 0.7 V. Is the LED on or off?",
        "On" if on else "Off", [("Off" if on else "On", f"The LDR voltage is {fmt(V_ldr)} V — {'above' if on else 'below'} 0.7 V.")])
    ex.on("LEDs and Transistor Switches").choice("Explain how the circuit switches the LED on as it gets dark.",
        "As it gets darker the LDR's resistance increases, so the voltage across it increases; at 0.7 V the transistor switches on.",
        [("As it gets darker the LDR's resistance decreases, so the transistor switches on.", "An LDR's resistance INCREASES in the dark."),
         ("The LDR produces a voltage in the dark that lights the LED.", "The LDR controls the divider voltage."),
         ("The transistor senses the darkness.", "The LDR senses light; the transistor is the switch.")])
    VL, I_mA = pick(1.8, 2.0, 2.2), pick(10, 15, 20)
    VR = Vs - VL
    ex.on("LEDs and Transistor Switches").num(f"The LED operates at {VL:g} V and {I_mA} mA from the {Vs} V supply. Calculate the resistance of its series resistor.",
        VR / (I_mA / 1000), "Ω",
        wrong=[(Vs / (I_mA / 1000), "Use the voltage across the RESISTOR: V_s − V_LED."), (VR / I_mA, "Convert mA to A.")],
        working=[rf"V_R = {Vs} - {VL:g} = {ltx(VR)}\ \text{{V}}", rf"R = \frac{{V_R}}{{I}} = \frac{{{ltx(VR)}}}{{{I_mA / 1000:g}}} = {ltx(VR / (I_mA / 1000))}\ \Omega"],
        scaffold=[("Voltage across the resistor, in V?", VR, "V")])
    return ex.build(f"A night light uses an LDR and a {Rf} Ω resistor as a potential divider across a {Vs} V supply. A transistor "
                    f"connected across the LDR switches on an LED.",
                    diagram=divider("resistor", f"{Rf} Ω", "ldr", "LDR", f"+{Vs} V", transistor="npn",
                                    output_kind="led", output_label="LED"))


# ════════════════ Car lights: parallel circuit → resistance → power ════════════════

def car_lights(level="N5"):
    ex = _ex(level)
    Vs = 12
    P1, P2 = random.choice([(48, 24), (60, 36), (55, 21), (48, 12)])
    I1, I2 = P1 / Vs, P2 / Vs
    ex.on("Electrical Power").num(f"Calculate the current in the {P1} W headlamp.", I1, "A",
        wrong=[(P1 * Vs, "I = P ÷ V."), (Vs / P1, "I = P ÷ V.")],
        working=[rf"I = \frac{{P}}{{V}} = \frac{{{P1}}}{{12}} = {ltx(I1)}\ \text{{A}}"])
    ex.on("Circuit Rules").num(f"The {P2} W lamp is connected in parallel with the headlamp. Calculate the current from the battery.", I1 + I2, "A",
        wrong=[(I1, "In parallel, the branch currents ADD."), ((P1 + P2) / (2 * Vs), "Each lamp has the full 12 V.")],
        working=[r"P = IV", rf"I_2 = \frac{{{P2}}}{{12}} = {ltx(I2)}\ \text{{A}}", rf"I_s = {ltx(I1)} + {ltx(I2)} = {ltx(I1 + I2)}\ \text{{A}}"])
    R1, R2 = Vs / I1, Vs / I2
    ex.on("Ohm's Law").num("Calculate the resistance of the headlamp.", R1, "Ω",
        wrong=[(I1 / Vs, "R = V ÷ I.")], working=[rf"R = \frac{{V}}{{I}} = \frac{{12}}{{{ltx(I1)}}} = {ltx(R1)}\ \Omega"])
    Rt = _par(R1, R2)
    ex.on("Resistors").num("Calculate the total resistance of the two lamps in parallel.", Rt, "Ω",
        wrong=[(R1 + R2, "In parallel: 1/R_T = 1/R₁ + 1/R₂."), (1 / R1 + 1 / R2, "Invert at the end.")],
        working=[r"\frac{1}{R_T} = \frac{1}{R_1} + \frac{1}{R_2}", rf"\frac{{1}}{{R_T}} = \frac{{1}}{{{ltx(R1)}}} + \frac{{1}}{{{ltx(R2)}}}", rf"R_T = {ltx(Rt)}\ \Omega"])
    ex.on("Circuits").choice("The smaller lamp fails. What happens to the headlamp?",
        "It stays lit at the same brightness — it still has the full 12 V across it.",
        [("It goes out.", "In parallel each lamp has its own path."), ("It gets brighter.", "Its voltage is unchanged."),
         ("It gets dimmer.", "Its voltage is unchanged.")])
    return ex.build(f"A car's {P1} W headlamp and a {P2} W lamp are connected in parallel to the 12 V battery.",
                    diagram=loop_circuit([par([comp("lamp", f"{P1} W")], [comp("lamp", f"{P2} W")])], supply_label="12 V"))


# ════════════════ Thermostat: thermistor divider → current → heater power ════════════════

def thermostat(level="N5"):
    ex = _ex(level)
    Rf, Rt, Vs = pick(1000, 2200, 4700), pick(1500, 2000, 3000, 5600), pick(6, 9, 12)
    Vout = Rf / (Rf + Rt) * Vs  # = I × Rf
    ex.on("Resistors").num(f"At 20 °C the thermistor's resistance is {Rt} Ω. Calculate the total resistance of the divider.", Rf + Rt, "Ω",
        wrong=[(_par(Rf, Rt), "They are in SERIES — add them.")], working=[r"R_T = R_1 + R_2", rf"R_T = {Rf} + {Rt} = {Rf + Rt}\ \Omega"])
    I = Vs / (Rf + Rt)
    ex.on("Ohm's Law").num("Calculate the current in the divider.", I, "A",
        wrong=[(Vs / Rf, "Use the TOTAL resistance."), ((Rf + Rt) / Vs, "I = V ÷ R.")],
        working=[r"V = IR", rf"I = \frac{{{Vs}}}{{{Rf + Rt}}} = {ltx(I)}\ \text{{A}}"])
    ex.on("Potential Divider").num("Calculate the voltage across the fixed resistor.", Vout, "V",
        wrong=[(Rt / (Rf + Rt) * Vs, "That's across the thermistor."), (Vs / 2, "The voltage is shared according to the resistances — use V = IR with the current.")],
        working=[rf"V = IR = {ltx(I)} \times {Rf} = {ltx(Vout)}\ \text{{V}}"])
    ex.on("Potential Divider").choice("The temperature rises. What happens to the voltage across the fixed resistor?",
        "It increases — the thermistor's resistance decreases, so the fixed resistor gets a bigger share of the voltage.",
        [("It decreases — the thermistor's resistance increases.", "A thermistor's resistance DECREASES as temperature rises."),
         ("It stays the same.", "Its share depends on the thermistor's resistance."),
         ("It decreases — the current decreases.", "The current increases.")])
    R, Ih = pick(20, 24, 30), pick(4, 5, 6)
    P = Ih ** 2 * R
    ex.on("Power and Fuses").num(f"The heater switched by the thermostat has a {R} Ω element with a current of {Ih} A. Calculate its power.", P, "W",
        wrong=[(Ih * R, "That's the voltage. P = I²R."), (Ih * R ** 2, "Square the current, not R.")],
        working=[rf"P = I^2R = {Ih}^2 \times {R} = {ltx(P)}\ \text{{W}}"])
    return ex.build(f"A thermostat uses a thermistor in series with a {Rf} Ω resistor across a {Vs} V supply.",
                    diagram=divider("thermistor", "thermistor", "resistor", f"{Rf} Ω", f"+{Vs} V", vout_label="V"))


# ════════════════ Investigating a series circuit ════════════════

def series_investigation(level="N5"):
    ex = _ex(level)
    R1, R2 = random.sample([10, 15, 20, 22, 33, 47], 2)
    Vs = pick(6, 9, 12)
    RT = R1 + R2
    I = Vs / RT
    ex.on("Resistors").num("Calculate the total resistance of the circuit.", RT, "Ω",
        wrong=[(_par(R1, R2), "In SERIES, just add the resistances.")], working=[r"R_T = R_1 + R_2", rf"R_T = {R1} + {R2} = {RT}\ \Omega"])
    ex.on("Ohm's Law").num("Calculate the current in the circuit.", I, "A",
        wrong=[(Vs / R1, "Use the total resistance."), (RT / Vs, "I = V ÷ R.")],
        working=[rf"I = \frac{{V}}{{R_T}} = \frac{{{Vs}}}{{{RT}}} = {ltx(I)}\ \text{{A}}"])
    V2 = sig(I) * R2
    ex.on("Circuit Rules").num(f"Calculate the voltage across the {R2} Ω resistor.", V2, "V",
        wrong=[(Vs, "In series the supply voltage is shared."), (Vs / 2, "It divides in the ratio of the resistances.")],
        working=[rf"V = IR = {ltx(I)} \times {R2} = {ltx(V2)}\ \text{{V}}"])
    ex.on("Circuits").choice("How should a voltmeter be connected to measure this voltage?", f"In parallel with the {R2} Ω resistor.",
        [(f"In series with the {R2} Ω resistor.", "Ammeters go in series; voltmeters in parallel."),
         ("In series with the battery.", "Connect it across the component."),
         ("Anywhere — voltage is the same everywhere in series.", "In series the voltage is shared.")])
    ex.on("Potential Difference").choice(f"What does a supply voltage of {Vs} V mean?", f"{Vs} J of energy is given to each coulomb of charge.",
        [(f"{Vs} C of charge flows each second.", "That would be a current."), (f"{Vs} J of energy is transferred each second.", "That would be a power."),
         (f"The battery has {Vs} Ω of resistance.", "Voltage is energy per unit charge.")])
    return ex.build(f"A pupil connects a {R1} Ω resistor and a {R2} Ω resistor in series with a {Vs} V battery.",
                    diagram=loop_circuit([comp("resistor", f"{R1} Ω"), comp("resistor", f"{R2} Ω", voltmeter="V")],
                                         supply_label=f"{Vs} V"))


# ════════════════ Ohm's law investigation: experiment → mean → resistance → conclusion → series circuit ════════════════

def ohm_investigation(level="N5"):
    """2016 P2 Q2 / 2024 P2 Q8 / 2025 P2 Q6 style: an Ohm's law experiment, then the resistor in a series circuit."""
    ex = _ex(level)
    R = pick(10, 20, 25, 40, 50)
    V = pick(2.0, 4.0, 6.0, 8.0)
    I = V / R
    d = 0.01 if I < 0.5 else 0.02
    reads = [sig(I - d), sig(I), sig(I + d)]
    ex.on("Potential Difference").choice("Describe how the student obtains a range of readings.",
        "Change the voltage of the variable power supply and record the voltmeter and ammeter readings each time.",
        [("Change the variable resistor.", "There is no variable resistor — it is the supply voltage that is changed (and with a variable resistor it is its RESISTANCE: course report 2024)."),
         ("Change the resistance of R.", "R is the resistor being investigated — it stays the same."),
         ("Change the ammeter for a voltmeter.", "The meters stay where they are.")])
    ex.on("Potential Difference").num(f"At {V:g} V the student measures the current three times: {fmt(reads[0])} A, {fmt(reads[1])} A and {fmt(reads[2])} A. Calculate the mean current.", I, "A",
        wrong=[(sum(reads), "Divide the total by the number of readings (3)."), (reads[2], "Use all three readings — the mean, not the largest.")],
        working=[rf"I = \frac{{{fmt(reads[0])} + {fmt(reads[1])} + {fmt(reads[2])}}}{{3}} = {ltx(I)}\ \text{{A}}"])
    ex.on("Ohm's Law").num(f"Use the mean current at {V:g} V to calculate the resistance of R.", R, "Ω",
        wrong=[(I / V, "V = IR, so R = V ÷ I."), (V * I, "Divide the voltage by the current — V × I is power.")],
        working=[r"V = IR", rf"{V:g} = {ltx(I)} \times R", rf"R = {R}\ \Omega"])
    ex.on("Potential Difference").choice("The graph of current against voltage is a straight line through the origin. State the conclusion.",
        "The current in the resistor is directly proportional to the voltage across it.",
        [("The current gets bigger.", "A conclusion must state the relationship between the quantities."),
         ("The current is directly proportional to the voltage because the line is straight.", "The line must also pass through the origin."),
         ("The current is inversely proportional to the voltage.", "The current increases as the voltage increases.")])
    R2 = pick(20, 30, 40, 60, 100)
    while R2 == R:
        R2 = pick(20, 30, 40, 60, 100)
    Vs = pick(6.0, 9.0, 12.0)
    I2 = Vs / (R + R2)
    VR = I2 * R
    ex.on("Circuit Rules").num(f"The student then connects R in series with a {R2} Ω resistor and a {Vs:g} V supply. Calculate the voltage across R.", VR, "V",
        wrong=[(Vs, "The supply voltage is shared between the two resistors."), (I2 * R2, f"That is the voltage across the {R2} Ω resistor."), (Vs / R * R, "Use the total resistance to find the current first.")],
        working=[rf"R_T = {R} + {R2} = {R + R2}\ \Omega", rf"I = \frac{{V}}{{R_T}} = \frac{{{Vs:g}}}{{{R + R2}}} = {ltx(I2)}\ \text{{A}}", rf"V = IR = {ltx(I2)} \times {R} = {ltx(VR)}\ \text{{V}}"],
        scaffold=[("Total resistance, in Ω?", R + R2, "Ω"), ("Current in the circuit, in A?", I2, "A")])
    return ex.build("A student investigates how the current in a resistor R depends on the voltage across it, using a variable power supply, an ammeter and a voltmeter.",
                    diagram=loop_circuit([comp("ammeter"), comp("resistor", "R", voltmeter="V")], supply="varsupply", supply_label="variable power supply"))


def two_switches(level="N5"):
    """2023 Paper 2 Q6 style: S1 closed, then S2 adds an equal parallel branch."""
    ex = _ex(level)
    ra = random.choice([10, 20, 24, 30])
    rb = random.choice([30, 36, 60, 90])
    Vs = pick(6, 10, 12, 18)
    r1, rp = ra + rb, rb / 2
    r2 = ra + rp
    I1 = Vs / r1
    ex.on("Ohm's Law").num("S1 is closed. Determine the reading on the ammeter.", I1, "A",
        wrong=[(Vs / ra, "The resistor in the parallel pair was left out of the total resistance."), (Vs / r2, "S2 is still open, so the lower branch carries no current.")],
        working=[rf"R_T = {ra} + {rb} = {r1}\ \Omega", rf"I = \frac{{V}}{{R_T}} = \frac{{{Vs}}}{{{r1}}} = {ltx(I1)}\ \text{{A}}"])
    ex.on("Resistors").num("S2 is now also closed. Determine the total resistance of the circuit.", r2, "Ω",
        wrong=[(r1, "S2 is closed — the second branch is in parallel with the first."), (ra + 2 * rb, "Parallel resistors do not simply add.")],
        working=[r"\frac{1}{R_T} = \frac{1}{R_1} + \frac{1}{R_2}", rf"\frac{{1}}{{R_P}} = \frac{{1}}{{{rb}}} + \frac{{1}}{{{rb}}} \Rightarrow R_P = {ltx(rp)}\ \Omega", rf"R_T = {ra} + {ltx(rp)} = {ltx(r2)}\ \Omega"])
    ex.on("Circuit Rules").choice("State how the ammeter reading now compares with the value when only S1 was closed.",
        "Greater, because the total resistance of the circuit is less.",
        [("Greater, because the resistance is less.", "Say it is the TOTAL resistance of the circuit that has decreased (course report 2023)."),
         ("Less, because there is now more resistance in the circuit.", "A second parallel branch lowers the total resistance."),
         ("The same, because the supply voltage has not changed.", "The total resistance changes, so the current does.")])
    return ex.build(f"A student sets up the circuit shown. Initially both switches S1 and S2 are open.",
                    diagram=loop_circuit([comp("switch", "S1"), comp("resistor", f"{ra} Ω"),
                                          par([comp("resistor", f"{rb} Ω")], [comp("switch", "S2"), comp("resistor", f"{rb} Ω")]), comp("ammeter")],
                                         supply_label=f"{Vs} V"))


def extension_lead(level="N5"):
    ex = _ex(level)
    V = 230
    P = random.choice([1800, 2000, 2300, 2500, 2760])
    I = P / V
    ex.on("Electrical Power").num(f"Calculate the current in the heater.", I, "A",
        wrong=[(P * V, "I = P ÷ V."), (V / P, "I = P ÷ V.")],
        working=[rf"I = \frac{{P}}{{V}} = \frac{{{P}}}{{230}} = {ltx(I)}\ \text{{A}}"])
    R = V / I
    ex.on("Ohm's Law").num("Calculate the resistance of the heater.", R, "Ω",
        wrong=[(I / V, "R = V ÷ I."), (V * I, "R = V ÷ I.")],
        working=[rf"R = \frac{{V}}{{I}} = \frac{{230}}{{{ltx(I)}}} = {ltx(R)}\ \Omega"])
    ex.on("Resistance of a Wire").choice("The cable of the extension lead is made from very thin wire. Which statement is correct?",
        "The thin wire has a greater resistance, so more energy is transferred as heat in the cable.",
        [("The thin wire has a smaller resistance, so less energy is transferred as heat in the cable.", "A thinner wire has a GREATER resistance."),
         ("The thin wire has a greater resistance, so the heater gets more current.", "A greater resistance in the cable means less current, and more heat in the cable."),
         ("The thickness of the wire has no effect on its resistance.", "Cross-sectional area is one of the factors affecting resistance.")])
    ex.on("Circuit Rules").choice("The heater and a lamp are plugged into a double socket on the same lead, so that they are in parallel. Which statement is correct?",
        "The heater and the lamp each have the full mains voltage across them.",
        [("The voltage is shared between the heater and the lamp.", "That is the series rule."),
         ("The current is the same in the heater and the lamp.", "That is the series rule: the currents in parallel branches add."),
         ("The lamp has a larger voltage across it because it has a smaller current.", "Every branch of a parallel circuit has the same voltage.")])
    return ex.build(f"A {P} W heater is connected to the 230 V mains by an extension lead.",
                    diagram=loop_circuit([comp("heater", f"{P} W")], supply_label="230 V"))


SCENARIOS = {
    "Kitchen Appliance":     kitchen_appliance,
    "Charging a Phone":      phone_charger,
    "Night Light":           night_light,
    "Car Lights":            car_lights,
    "Thermostat":            thermostat,
    "Series Circuit Investigation": series_investigation,
    "Ohm's Law Investigation": ohm_investigation,
    "Two Switches":          two_switches,
    "Extension Lead":        extension_lead,
}
