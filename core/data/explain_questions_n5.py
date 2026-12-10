"""Real SQA National 5 Physics explain, describe and justify questions, for pupils to answer in their own words and
then mark themselves against the marking instructions.

Source: the "National 5 Physics Past Papers" compilation (Mr Davie / Mr White), September 2026 update, 2014-2026 and
the specimen paper. Question wording follows the papers; "context" describes in words whatever the paper sets up or
shows in a diagram or graph. Marking points are condensed from the SQA marking instructions, one entry per mark;
"avoid" is the wording the marking instructions reject. Open-ended ("comment") questions and calculations are not
included.

Key: (unit, topic) — the strings used in question_factory.py.
"""
from core.data.explain_questions_common import _q

_BALANCED = "The forces are equal in size and opposite in direction (balanced)."

# ── Dynamics ──────────────────────────────────────────────────────────────────

_VT_GRAPHS = [
    _q("2014 Section 2 Q10(a)(ii)",
       "In a rowing event a boat moves off in a straight line. Its velocity-time graph rises in a straight line from "
       "0 to 4.8 m s⁻¹ in the first 25 s, then is a horizontal line at 4.8 m s⁻¹ from 25 s to 450 s, "
       "then falls to zero at 510 s.",
       "Describe the motion of the boat between 25 s and 450 s.",
       ["Constant speed (constant velocity)."],
       avoid="'Terminal speed', 'steady' on its own or 'constant' on its own are not accepted."),
    _q("2024 Section 2 Q1(a)",
       "The speed-time graph of a bus travelling along a straight, level road between two stops is a straight line "
       "rising from 0 at A to 9.0 m s⁻¹ at B (after 20 s), a horizontal line from B to C, and a straight line "
       "falling to zero at D.",
       "Describe the motion of the bus (i) from A to B and (ii) from B to C.",
       ["(A to B) constant acceleration (uniform acceleration, 0.45 m s⁻²).",
        "(B to C) constant speed (constant velocity, zero acceleration)."],
       avoid="'Acceleration' on its own, or 'increasing speed' on its own, is not enough for A to B."),
]

_DISPLACEMENT = [
    _q("2016 Section 2 Q9(c)(ii)",
       "A student walks around a building from point X to point Y. The route is 75 m, then 14 m, then 54 m (a distance "
       "of 143 m), but point Y is only 85 m from point X in a straight line.",
       "The student states that their average speed between point X and point Y is greater than the magnitude of their "
       "average velocity between point X and point Y. Explain why the student is correct.",
       ["The distance travelled is greater than the magnitude of the displacement.",
        "The time taken is the same for both (speed = distance ÷ time, velocity = displacement ÷ time)."]),
    _q("2023 Section 2 Q1(b)(ii)",
       "A seagull flies above a school playground at constant height. It flies from point A to point E by a route "
       "made up of several legs, taking 31 s. The total distance it flies is greater than its displacement from A "
       "to E.",
       "A student states that the average speed of the seagull between point A and point E is greater than the "
       "magnitude of the average velocity of the seagull between point A and point E. Explain why the student is "
       "correct.",
       ["The distance travelled is greater than the magnitude of the displacement.",
        "The time taken is the same for both (speed = distance ÷ time, velocity = displacement ÷ time)."]),
]

_FORCES = [
    _q("2014 Section 2 Q11(a)",
       "A helicopter is used to take tourists on sightseeing flights. The helicopter has a maximum take-off weight of "
       "24 000 N. The pilot and passengers are weighed before they board the helicopter.",
       "Explain the reason for this.",
       ["To check that the total weight of the helicopter and its passengers does not exceed the maximum take-off "
        "weight."]),
    _q("2014 Section 2 Q12(e)",
       "A student is investigating water rockets. A water rocket is an upturned plastic bottle containing some water; "
       "air is pumped in and when the pressure is great enough the bottle is launched upwards. The student launches "
       "the rocket a second time with a greater volume of water than before. The same initial upward thrust acts on "
       "the rocket but it fails to reach the same height.",
       "Explain why the rocket fails to reach the same height.",
       ["More water means the rocket has a greater weight (mass), so the unbalanced force is smaller "
        "(the thrust is the same).",
        "So the acceleration is less."],
       avoid="'Heavier' on its own is not accepted."),
    _q("2015 Section 2 Q7(b)",
       "Out in the open sea a ship of mass 5.0 × 10⁷ kg comes to rest.",
       "Explain, with the aid of a labelled diagram, why the ship floats.",
       ["The weight (force of gravity) of the ship acts downwards.",
        "The buoyancy force (upthrust, force of the water on the ship) acts upwards.",
        "These forces are balanced (equal and opposite)."],
       avoid="'Gravity' on its own, 'buoyancy' on its own and 'upward force' on its own are not accepted. A clear "
             "description without a diagram can earn full marks."),
    _q("2017 Section 2 Q9(a)",
       "A weightlifter applies an upwards force of 1176 N to a barbell to hold it in a stationary position.",
       "Describe how the upward force exerted by the weightlifter on the barbell compares to the weight of the barbell.",
       [_BALANCED]),
    _q("2019 Section 2 Q1(d)",
       "A quadcopter is a drone with four rotating blades. After passing the finish of a race the quadcopter hovers at "
       "a constant height.",
       "Describe how the overall lift force provided by the four rotating blades compares to the weight of the "
       "quadcopter.",
       [_BALANCED],
       avoid="'Lift equals weight' on its own is not accepted."),
    _q("2026 Section 2 Q10(b)",
       "A bat is hovering at a constant height a short distance from a wall.",
       "Describe how the upward lift force exerted by the bat’s wings compares to the weight of the bat when it "
       "is hovering at a constant height.",
       [_BALANCED],
       avoid="'Lift equals weight' on its own is not accepted."),
    _q("2020 Section 2 Q2(a)(i)",
       "A student sets up an experiment using a linear air track. Air is blown into the track and out through small "
       "holes in its sides, which lifts the vehicle slightly above the track. The vehicle is released from rest and a "
       "card mounted on it passes through a light gate.",
       "Explain the purpose of using air to lift the vehicle slightly above the track.",
       ["To reduce friction (between the vehicle and the track)."]),
    _q("2020 Section 2 Q2(b)",
       "A student uses a linear air track to find how the acceleration of a vehicle depends on the weight of a "
       "hanging mass pulling it. The results are: 0.02 kg (0.20 N): 0.40 m s⁻²; 0.04 kg (0.39 N): "
       "0.79 m s⁻²; 0.06 kg (0.59 N): 1.21 m s⁻²; 0.08 kg (0.78 N): 1.80 m s⁻²; "
       "0.10 kg (0.98 N): 2.01 m s⁻².",
       "The student identifies that one of their values of acceleration needs to be measured again. State which value "
       "of acceleration needs to be measured again. Justify your answer.",
       ["1.80 m s⁻² (the value for the 0.08 kg mass).",
        "It does not follow the pattern of the other values: the acceleration should go up in steps of about "
        "0.4 m s⁻² (acceleration is proportional to the accelerating force)."]),
    _q("2023 Section 2 Q2(c)(ii)",
       "During a cycle race, a cyclist attempts to pass a water bottle to a team-mate.",
       "Explain, in terms of the forces acting on the cyclist, the advantage of cycling behind a team-mate.",
       ["Air resistance (friction) acting on the cyclist is reduced."],
       avoid="'No air resistance', 'slipstreaming' on its own and 'resistance' on its own are not accepted."),
    _q("Specimen Section 2 Q2(c)(i)",
       "The Descent Module of the Soyuz spacecraft has re-entered the atmosphere. Its speed is dramatically reduced "
       "when four parachutes are used to slow its rate of descent.",
       "Explain, in terms of forces, how the parachutes reduce the speed of the Module.",
       ["The parachutes increase the upward force (air resistance, drag) on the Module.",
        "This produces an unbalanced force upwards, so the Module decelerates."]),
    _q("2025 Section 2 Q2(b)(ii)",
       "The Falcon Heavy rocket carries a satellite into space. Its reusable payload fairing sections detach and "
       "re-enter the Earth’s atmosphere. At one point, as a section falls through the atmosphere, a parachute "
       "attached to it is opened, and its speed decreases rapidly.",
       "Explain, in terms of forces, how the parachute reduces the speed of the payload fairing section.",
       ["The parachute increases the air resistance (friction, drag, upward force).",
        "This produces an unbalanced force upwards (the upward force is greater than the weight)."]),
    _q("2025 Section 2 Q2(b)(iii)",
       "A payload fairing section of weight 9300 N falls with its parachute open. Its vertical velocity decreases and "
       "then becomes constant at a point P on the graph.",
       "State the magnitude of the total upward force acting on the payload fairing section at point P. You must "
       "justify your answer.",
       ["9300 N.",
        "The velocity is constant (terminal velocity), so the forces must be balanced (equal and opposite)."],
       avoid="The answer must be justified."),
    _q("Specimen Section 2 Q1(c)(ii)",
       "An airport has runways of different lengths to accommodate different sizes of aircraft.",
       "Explain why larger aircraft require a longer runway to land safely.",
       ["A larger aircraft has a greater mass (so a greater kinetic energy).",
        "So it has a smaller deceleration for the same braking force (more work must be done, Ew = Fd, so the "
        "stopping distance is greater)."]),
]

_ENERGY = [
    _q("2015 Section 2 Q11(a)(ii)",
       "Craters on the Moon are caused by meteors striking its surface. A student investigates how a crater is "
       "formed by dropping a marble into a tray of sand.",
       "Describe the energy change that takes place as the marble hits the sand.",
       ["Kinetic energy to heat (and sound)."],
       avoid="'Kinetic energy of the marble to kinetic energy of the sand' and 'kinetic to sound' on its own are "
             "not accepted."),
    _q("2018 Section 2 Q3(b)(ii)",
       "During a BMX competition, a cyclist freewheels down a slope and up a ‘kicker’ to complete a vertical "
       "jump. The cyclist and bike have a mass of 75 kg and a speed of 8.0 m s⁻¹ at point X. The maximum "
       "height of the jump above X is calculated using the kinetic energy at X.",
       "Explain why the actual height of the jump above point X would be less than the height calculated.",
       ["Energy is lost (as heat and sound) due to friction (air resistance)."]),
    _q("2019 Section 2 Q9(c)(ii)",
       "A lifeboat is launched down a slipway into the water. Its speed as it enters the water is calculated using "
       "the loss in gravitational potential energy.",
       "Explain why, in practice, the speed of the lifeboat as it enters the water is less than calculated.",
       ["Energy is lost (as heat and sound) due to friction (air resistance)."]),
    _q("2020 Section 2 Q3(b)(ii)",
       "An athlete is training on a rowing machine. The display unit shows the average power and the number of "
       "strokes. The energy transferred to the machine by the athlete during a 1200 s session is calculated from "
       "the average power.",
       "Explain why, during this time, the athlete produces more energy than that calculated.",
       ["Energy is also produced as heat (and sound), for example due to friction, so not all the energy is "
        "transferred to the machine."]),
    _q("2023 Section 2 Q1(c)(iii)",
       "A seagull flying above a school playground drops a chip of mass 0.0025 kg from a height of 7.5 m. The "
       "vertical speed of the chip as it reaches the ground is calculated using the loss in gravitational potential "
       "energy.",
       "Explain why, in practice, the vertical speed of the chip as it reaches the ground is less than determined.",
       ["Energy is lost (as heat) due to air resistance."],
       avoid="'Air resistance' on its own, without energy being lost, is not enough."),
]

_PROJECTILE = [
    _q("2017 Section 2 Q11(b)",
       "A tennis player serves a tennis ball horizontally at a velocity of 42 m s⁻¹. The effects of air "
       "resistance are negligible. In a second serve the player hits the ball horizontally with a smaller velocity "
       "from the same height.",
       "State whether the time taken for the ball to reach the ground is less than, equal to, or greater than the "
       "time taken in the first serve. Justify your answer.",
       ["Equal (the same time).",
        "The vertical (downward) acceleration is the same."],
       avoid="If the effect (equal) is wrong, no marks are awarded.", gate=True),
    _q("2026 Section 2 Q2(c)",
       "During a volleyball match, a player hits a volleyball horizontally at a velocity of 13 m s⁻¹ over a "
       "net. The effects of air resistance are negligible. The time the ball is in the air has been calculated. "
       "Later in the match, the player hits the volleyball horizontally from the same height with a greater "
       "velocity.",
       "State whether the time the volleyball is in the air is greater than, the same as, or less than the time "
       "calculated. You must justify your answer.",
       ["The same time.",
        "The vertical (downward) acceleration is the same."],
       avoid="'Falling at the same rate' or 'same vertical velocity' is insufficient; 'falls at the same speed or "
             "velocity' is wrong physics and gets no marks.", gate=True),
]

N5_DYNAMICS = {
    ("Dynamics", "Velocity-Time Graphs"): _VT_GRAPHS,
    ("Dynamics", "Distance and Displacement"): _DISPLACEMENT,
    ("Dynamics", "Forces"): _FORCES,
    ("Dynamics", "Energy"): _ENERGY,
    ("Dynamics", "Projectile Motion"): _PROJECTILE,
}


# ---- every National 5 unit, merged -------------------------------------------------------------------
from core.data.explain_questions_n5_electricity import N5_ELECTRICITY            # noqa: E402
from core.data.explain_questions_n5_pom_waves import N5_POM, N5_WAVES, N5_SPACE_COSMOLOGY  # noqa: E402
from core.data.explain_questions_n5_space_radiation import N5_SPACE_RADIATION    # noqa: E402

EXPLAIN_QUESTIONS_N5 = {}
for _bank in (N5_DYNAMICS, N5_ELECTRICITY, N5_POM, N5_WAVES, N5_SPACE_COSMOLOGY, N5_SPACE_RADIATION):
    for _key, _qs in _bank.items():
        EXPLAIN_QUESTIONS_N5.setdefault(_key, []).extend(_qs)
