"""National 5 Electricity explain, describe and justify questions. Same source, format and conventions as
explain_questions_n5.py, which merges these in."""
from core.data.explain_questions_common import _q

_CHARGE_CARRIERS = [
    _q("2016 Section 2 Q1(c)",
       "During a lightning strike 24 C of charge is transferred to the ground in 0.0012 s. Many tall buildings have a "
       "thick strip of metal attached to the side of the building.",
       "Explain how this strip protects the building from damage.",
       ["The metal strip is a conductor (it has less resistance than the building).",
        "More current passes through the strip than through the building."],
       avoid="'Lightning' or 'electricity' passing through the strip is not accepted."),
    _q("2017 Section 2 Q1(b)",
       "A food blender is connected to an alternating current (a.c.) supply.",
       "Explain in terms of electron flow what is meant by alternating current.",
       ["The electrons (charges) continually change direction, back and forth."],
       avoid="Must be in terms of electrons or charges, not 'current changes direction' alone."),
    _q("2026 Section 2 Q6(a)",
       "A dishwasher has a power rating of 1.5 kW and is connected to a 230 V alternating current (a.c.) supply.",
       "Explain, in terms of electron flow, what is meant by alternating current (a.c.).",
       ["The electrons (charges) continually change direction, back and forth."],
       avoid="Must be in terms of electrons or charges, not 'current changes direction' alone."),
    _q("2024 Section 2 Q7(a)",
       "A wireless charger uses radio waves to charge the battery of a mobile phone. The charger is connected to a "
       "direct current (d.c.) supply via a flex.",
       "Explain in terms of electron flow what is meant by direct current.",
       ["The electrons (charges) move in one direction only."],
       avoid="'Current' in place of 'electrons' is not accepted."),
    _q("2025 Section 2 Q5(a)",
       "A Van de Graaff generator generates an electric charge on a hollow metal dome. A teacher places some small "
       "aluminium foil dishes on top of the dome. When the generator is switched on, the dome becomes positively "
       "charged and the foil dishes ‘fly away’ from the dome.",
       "Explain why the foil dishes are repelled from the metal dome.",
       ["The dishes become positively charged (the same charge as the dome), and like charges repel."],
       avoid="Either 'the dishes have the same charge as the dome' or 'like charges repel' earns the mark."),
]

_POWER_FUSES = [
    _q("2026 Section 2 Q6(b)(i)",
       "A dishwasher has a power rating of 1.5 kW and is connected to a 230 V a.c. supply. The plugs on all electrical "
       "appliances in the UK are fitted with a fuse rated at either 3 A or 13 A.",
       "Explain how the fuse fitted in the plug prevents the flex of the dishwasher from overheating.",
       ["The current in the flex becomes too high (too great).",
        "The fuse melts (breaks the circuit)."],
       avoid="The two marks are independent. The first needs the current to be too high; the second needs the fuse to "
             "break or melt."),
]

_OHMS_LAW = [
    _q("2015 Section 2 Q2(a)",
       "A student investigates the electrical properties of three different components: a lamp, an LED and a fixed "
       "resistor. Current-voltage graphs are drawn for each. Graph X shows current only when the voltage is applied in "
       "one direction; graphs Y and Z show current in both directions.",
       "Explain which graph X, Y or Z is obtained from the student’s results for the LED.",
       ["Graph X.",
        "An LED (diode) only conducts in one direction."],
       avoid="The second mark can only be given if graph X is chosen.", gate=True),
    _q("2016 Section 2 Q2(b)",
       "A student investigates the resistance of a resistor R using a circuit that contains a variable resistor, an "
       "ammeter and the resistor R, with a voltmeter connected across R.",
       "Describe how the student obtains a range of values of voltage and current.",
       ["By varying (changing) the resistance of the variable resistor (or by changing the number of cells or the "
        "supply voltage)."],
       avoid="'Change the voltage of the battery' on its own is not accepted."),
    _q("2024 Section 2 Q8(a)(iii)",
       "A student investigates the relationship between the current in and the voltage across a lamp. The circuit "
       "contains a variable resistor in series with the lamp, an ammeter, and a voltmeter across the lamp.",
       "Describe how the student obtained a range of values of current and voltage using this circuit.",
       ["The student varied (changed the setting of) the variable resistor."],
       avoid="'Change the value of the variable resistor' on its own is not accepted; altering the power supply "
             "earns no mark."),
    _q("2022 Section 2 Q6(a)",
       "A ceramic power resistor is a common type of resistor used in circuits to dissipate large amounts of energy as "
       "heat. Two examples, both rated 10 W, have resistances of 4.0 Ω (resistor 1) and 16.0 Ω (resistor 2).",
       "State which of the two resistors will allow the greater current to pass. You must justify your answer.",
       ["Resistor 1 (4.0 Ω).",
        "It has the lower resistance, therefore a greater current."],
       avoid="Resistor 1 must be chosen; a justification is needed. A calculation for both resistors is also accepted.",
       gate=True),
]

_RESISTANCE_OF_A_WIRE = [
    _q("2019 Section 2 Q5(a)(ii)",
       "A student connects different lengths of wire to a power supply of fixed voltage and measures the current in "
       "each. The current falls as the length rises: 0.94 A for 0.20 m, 0.66 A for 0.40 m, 0.47 A for 0.60 m, "
       "0.37 A for 0.80 m and 0.32 A for 1.00 m.",
       "State whether the resistance of the wire increases, decreases or stays the same, as the length of wire "
       "increases. Justify your answer.",
       ["The resistance increases.",
        "The current decreases as the length of wire increases (for the same voltage)."],
       avoid="If the effect is wrong, no marks are awarded.", gate=True),
    _q("2019 Section 2 Q5(b)",
       "A length of wire with a resistance of 5.2 Ω is folded into a rectangular shape and the ends are joined "
       "together. An ohmmeter is connected across the wire between point X and point Y.",
       "State whether the reading on the ohmmeter would be less than, equal to or greater than 5.2 Ω. You must "
       "justify your answer.",
       ["Less than 5.2 Ω.",
        "The wire between X and Y is shorter (the two sections of wire are connected in parallel)."],
       avoid="If the effect is wrong, no marks are awarded. A calculation is accepted only if both parts have the "
             "correct resistance (2.6 Ω).", gate=True),
]

_CIRCUIT_RULES = [
    _q("2014 Section 2 Q1(b)(ii)",
       "A toy car contains a 12.0 V battery, an electric motor (100 Ω) and two lamps (50 Ω each), all "
       "connected in parallel with the battery.",
       "One of the lamps now develops a fault and stops working. State the effect this has on the other lamp. You must "
       "justify your answer.",
       ["The other lamp stays lit (its brightness is the same).",
        "The current still has a path through the other lamp (it still has 12 V across it, as the lamps are in "
        "parallel)."],
       avoid="'Gets brighter' and 'gets dimmer' are wrong effects. If the effect is wrong, no marks are awarded.",
       gate=True),
    _q("2015 Section 2 Q1(c)",
       "A student sets up a circuit using a battery, two lamps L and M, a switch and a resistor. Each lamp is rated "
       "2.5 V, 0.50 A. When the switch is closed, lamp M is in parallel with the resistor, and lamp L is in series "
       "with this combination.",
       "When the switch is closed, will lamp L be brighter, dimmer or the same brightness as lamp M? You must justify "
       "your answer.",
       ["Lamp L is brighter.",
        "Lamp M is in parallel with the resistor, so the current in lamp L is greater than the current in M (the "
        "current splits between M and the resistor)."],
       avoid="If the effect is wrong, no marks are awarded.", gate=True),
    _q("2017 Section 2 Q2(b)(ii)",
       "A student sets up a circuit with a 12.0 V supply, a switch S1, a motor of resistance 25.0 Ω, a 15.0 Ω "
       "resistor and a 35.0 Ω resistor. Closing switch S2 connects the 35.0 Ω resistor in parallel with the "
       "15.0 Ω resistor; the motor is in series with them.",
       "State the effect that closing switch S2 has on the power dissipated in the motor. Justify your answer.",
       ["The power dissipated in the motor increases (is greater).",
        "The combined (parallel) resistance of the resistors decreases, so the total resistance is less.",
        "The voltage across the motor (or the current in the motor) is greater."],
       avoid="If the effect is wrong, no marks are awarded. 'The motor resistance is less' is not accepted.",
       gate=True),
    _q("Specimen Section 2 Q5(b)",
       "A student sets up a circuit with a 15 V supply, a 15 Ω resistor and two 30 Ω resistors in series. "
       "The circuit is then rearranged so that the two 30 Ω resistors are in parallel with each other, still "
       "in series with the 15 Ω resistor.",
       "State how the power dissipated in the 15 Ω resistor compares to its power in the first circuit. You must "
       "justify your answer.",
       ["The power dissipated is greater.",
        "The total resistance of the circuit is now less.",
        "The current in the circuit is now greater."],
       gate=True),
    _q("2019 Section 2 Q6(b)(ii)",
       "A student sets up two circuits on a 12 V supply. In the first, a 180 Ω, a 180 Ω and a 120 Ω "
       "resistor are in series. In the second, two 720 Ω resistors in parallel are in series with a 120 Ω "
       "resistor. The total resistance of both circuits is 480 Ω.",
       "State how the power dissipated in the 120 Ω resistor in the second circuit compares to the power "
       "dissipated in the 120 Ω resistor in the first circuit. Justify your answer.",
       ["The power is the same.",
        "The current in (voltage across) the 120 Ω resistor is the same."],
       gate=True),
    _q("2022 Section 2 Q6(c)(ii)",
       "A 6.0 V supply is connected to an ammeter and to a 4.0 Ω and a 16.0 Ω resistor in parallel. Another "
       "ceramic power resistor is now connected in parallel with the two resistors in the circuit.",
       "State the effect this change has on the reading on the ammeter. Justify your answer.",
       ["The reading on the ammeter (the current) increases.",
        "The total resistance of the circuit decreases."],
       avoid="If the effect is wrong, no marks are awarded. It must be clear that the resistance of the whole "
             "circuit decreases.", gate=True),
    _q("2023 Section 2 Q6(b)(ii)",
       "A student sets up a circuit with a 12 V supply, switch S1, an ammeter and a 24 Ω resistor in series with "
       "a 36 Ω resistor. Closing switch S2 connects a second 36 Ω resistor in parallel with the first. The "
       "ammeter reading with only S1 closed has been found.",
       "State whether the reading on the ammeter will now be less than, equal to or greater than the value found with "
       "only S1 closed. You must justify your answer.",
       ["The reading will be greater.",
        "The total resistance of the circuit will be less."],
       avoid="If the effect is wrong, no marks are awarded. It must be clear that it is the resistance of the "
             "whole circuit that is less.", gate=True),
    _q("2026 Section 2 Q5(b)(ii)",
       "A circuit has a 6.0 V supply, a 24 Ω resistor in series with a 36 Ω resistor, and a switch S that "
       "connects a second 36 Ω resistor in parallel with the first when it is closed.",
       "State the effect that closing switch S has on the voltage across the 24 Ω resistor. Justify your answer.",
       ["The voltage across the 24 Ω resistor increases.",
        "The total resistance of the circuit decreases (the resistance of the parallel section decreases).",
        "The current in the 24 Ω resistor increases (the parallel section’s share of the supply voltage "
        "decreases)."],
       avoid="If the effect is wrong, no marks are awarded.", gate=True),
    _q("2020 Section 2 Q6(b)",
       "An LED strip has red, green and blue LEDs. On a 12 V supply there are three branches in parallel: a switch S1 "
       "with resistor R1 and the red LEDs, a switch S2 with R2 and the green LEDs, and a switch S3 with R3 and the "
       "blue LEDs. Initially only S1 is closed.",
       "All three switches are now closed. State whether the red LEDs will be brighter, dimmer or the same brightness "
       "compared to when only S1 is closed. You must justify your answer.",
       ["The same brightness.",
        "The voltage across the red LEDs is the same (the three branches are connected in parallel)."],
       avoid="If the effect is wrong, no marks are awarded. 'The supply voltage is the same' alone is not enough.",
       gate=True),
    _q("2025 Section 2 Q7(a)",
       "At night a path is illuminated by a set of four LED spotlights. Each spotlight consists of an LED and a "
       "resistor connected in series. The four spotlights are connected in parallel across a 12 V supply.",
       "Describe one advantage of connecting the spotlights as shown in the circuit diagram.",
       ["If one spotlight develops a fault the others stay on (or: each branch has the correct voltage, 12 V, "
        "across it)."],
       avoid="'Independent switching', 'same voltage' alone, 'same brightness' alone and 'same current' are not "
             "accepted."),
]

_TRANSISTOR_SWITCHES = [
    _q("Specimen Section 2 Q6(b)(iii)",
       "An automatic window blind closes when the light level outside gets too high. A 12 V supply is connected across "
       "a light dependent resistor (LDR) in series with a variable resistor R; the MOSFET switches on the motor when "
       "the voltage across R reaches 2.4 V. The graph shows how the resistance of the LDR varies with light level. "
       "R is set at 600 \u03a9.",
       "State whether or not the blinds will close when the light level is 70 units. Justify your answer.",
       ["The blinds will not close.",
        "The voltage across R is insufficient to switch the MOSFET on (at 70 units the LDR is about 3000 \u03a9, "
        "so R has 600/3600 \u00d7 12 = 2.0 V, which is less than 2.4 V)."],
       avoid="A calculation of the voltage across R is accepted as the justification.",
       gate=True, image="n5/spec_q6b_ldr_graph.png"),
    _q("2014 Section 2 Q2(b)(i)",
       "A thermistor is used as a temperature sensor in a circuit that controls the temperature of water in a tank. "
       "A 5.0 V supply is connected across a variable resistor R in series with the thermistor; the voltage across "
       "the thermistor is the input to a MOSFET which switches on a relay and the heater.",
       "Explain how the circuit operates to switch on the heater when the temperature falls below a certain value.",
       ["As the temperature falls the resistance of the thermistor increases, so the voltage across the thermistor "
        "increases.",
        "When this voltage reaches the switching voltage the MOSFET (transistor) turns on.",
        "The relay switches on (and so the heater)."],
       avoid="The three marks are independent."),
    _q("2014 Section 2 Q2(b)(ii)",
       "A thermistor is used as a temperature sensor in a circuit that controls the temperature of water in a tank. "
       "A 5.0 V supply is connected across a variable resistor R in series with the thermistor; the voltage across "
       "the thermistor is the input to a MOSFET which switches on a relay and the heater.",
       "The resistance of the variable resistor R is now increased. What effect does this have on the temperature at "
       "which the heater is switched on? You must justify your answer.",
       ["The heater switches on at a lower temperature (the temperature decreases).",
        "The resistance of the thermistor must be greater (than before)",
        "to switch on the MOSFET (transistor)."],
       avoid="If the effect is wrong, no marks are awarded.", gate=True),
    _q("2016 Section 2 Q3(c)",
       "The temperature of the water in a washing machine is monitored by a circuit containing a thermistor in "
       "series with a resistor R across a 5.0 V supply, which switches a MOSFET and a relay for the heating element. "
       "As the temperature of the water increases, the resistance of the thermistor decreases. The heating element is "
       "switched off when the temperature of the water reaches 40 °C.",
       "Explain how the circuit operates to switch off the heating element.",
       ["The voltage across the thermistor decreases.",
        "The MOSFET (transistor) switches off.",
        "The relay switches off (the relay switch opens)."],
       avoid="'Voltage through the thermistor' is not accepted. The three marks are independent."),
    _q("2026 Section 2 Q6(d)",
       "Part of the circuit used to control the temperature of the water in a dishwasher has a 5.0 V supply across a "
       "resistor R in series with a thermistor, which switches a MOSFET and a relay for the heating element. As the "
       "temperature of the water increases, the resistance of the thermistor decreases. The heating element is "
       "switched off when the temperature of the water reaches 65 °C.",
       "Explain how the circuit operates to switch off the heating element.",
       ["The voltage across the thermistor decreases.",
        "The MOSFET (transistor) switches off.",
        "The relay switches off (opens)."],
       avoid="'Voltage through' or 'voltage in' the thermistor is not accepted."),
    _q("2024 Section 2 Q7(c)",
       "A wireless charger contains a fan that switches on automatically when the temperature of the charger rises "
       "above a certain level. The circuit has a 5.0 V supply across a thermistor in series with a resistor, and a "
       "MOSFET that switches on the fan. As the temperature of the charger increases, the resistance of the "
       "thermistor decreases.",
       "Explain how the circuit operates to switch on the fan when the temperature of the charger increases above a "
       "certain level.",
       ["The voltage across the thermistor decreases.",
        "The voltage across the resistor increases.",
        "The MOSFET turns on (conducts)."],
       avoid="'npn transistor' or 'pnp transistor' in place of MOSFET is not accepted. The marks are independent."),
    _q("2025 Section 2 Q7(c)(ii)",
       "A relay in a circuit is activated when it gets dark. The circuit has a supply across a light dependent "
       "resistor (LDR) in series with a resistor, and a MOSFET that switches on the relay.",
       "Explain how the circuit operates to activate the relay when it gets dark.",
       ["As the light level decreases, the resistance of the LDR increases.",
        "The voltage across the LDR increases.",
        "When the voltage across the LDR reaches a certain value the MOSFET switches on (conducts)."],
       avoid="The marks are independent."),
    _q("Specimen Section 2 Q6(a)(i)",
       "An office has an automatic window blind that closes when the light level outside gets too high. A 12 V "
       "supply is connected across a light dependent resistor (LDR) in series with a resistor R; the voltage across R "
       "is the input to a MOSFET that switches on the motor which closes the blind.",
       "Explain how this circuit works to close the blind.",
       ["The light level increases and the resistance of the LDR decreases.",
        "The voltage across R increases.",
        "The MOSFET switches the motor on."],
       image="n5/spec_q6a_blind_circuit.png"),
    _q("2022 Section 2 Q7(c)(ii)",
       "A dehumidifier extracts water from the air around it. A control circuit has a moisture sensor in series with "
       "a variable resistor, with the voltage across the variable resistor controlling a transistor that switches on "
       "an LED. The voltage across the moisture sensor decreases as the moisture in the air increases.",
       "Explain how the circuit operates to turn on the LED when the moisture in the air increases above a certain "
       "level.",
       ["The voltage across the variable resistor increases.",
        "The transistor switches on."],
       avoid="'Voltage through the variable resistor' is not accepted."),
    _q("2022 Section 2 Q7(c)(iii)",
       "A dehumidifier control circuit has a moisture sensor in series with a variable resistor, with the voltage "
       "across the variable resistor controlling a transistor that switches on an LED.",
       "Explain the purpose of the variable resistor in this circuit.",
       ["To adjust (control) the moisture level at which the dehumidifier (transistor, LED, fan) switches on."]),
    _q("2020 Section 2 Q7(b)(i)",
       "A security floodlight is automatically switched on when it gets dark. A 5.0 V control circuit containing a "
       "light dependent resistor, a variable resistor and a transistor operates a relay, which switches the 230 V "
       "floodlight circuit.",
       "Explain why a relay is used in the circuit.",
       ["The control circuit operates at 5 V but the floodlight at 230 V (the two parts operate at different "
        "voltages), or the floodlight needs a larger current than the transistor circuit can supply."]),
]

N5_ELECTRICITY = {
    ("Electricity", "Charge Carriers"): _CHARGE_CARRIERS,
    ("Electricity", "Power and Fuses"): _POWER_FUSES,
    ("Electricity", "Ohm's Law"): _OHMS_LAW,
    ("Electricity", "Resistance of a Wire"): _RESISTANCE_OF_A_WIRE,
    ("Electricity", "Circuit Rules"): _CIRCUIT_RULES,
    ("Electricity", "Transistor Switches"): _TRANSISTOR_SWITCHES,
}
