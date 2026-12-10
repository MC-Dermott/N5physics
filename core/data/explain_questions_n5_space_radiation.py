"""National 5 Space and Radiation explain, describe and justify questions (real SQA papers).
Same source, format and conventions as explain_questions_n5.py, which merges these in."""
from core.data.explain_questions_common import _q

_SPACE = [
    _q("Specimen Section 2 Q2(b)",
       "The Soyuz spacecraft returns astronauts from the International Space Station. During the flight, the Orbital "
       "Module and the Instrumentation/Propulsion Module are jettisoned and burn up in the atmosphere at a very high "
       "temperature instead of returning to Earth.",
       "Explain why these modules burn up on re-entry into the atmosphere.",
       ["A force of friction is created on the surface of the modules (with the atmosphere).",
        "This causes heat to be produced."]),
    _q("Specimen Section 2 Q2(d)(iii)",
       "The International Space Station (ISS) orbits the Earth at a constant altitude.",
       "Explain why the ISS stays in orbit at this altitude.",
       ["The horizontal velocity of the ISS is large enough to ensure it does not get closer to the Earth’s "
        "surface.",
        "The weight of the ISS (the pull of gravity) is large enough to ensure it does not move further away from the "
        "Earth’s surface."]),
    _q("2020 Section 2 Q4(b)",
       "The table gives the masses, orbital periods and diameters of the moons of the dwarf planet Pluto: Charon "
       "6.39 days, Nix 24.9 days, Hydra 38.2 days, Kerberos 32.2 days and Styx 20.2 days.",
       "State which of these moons orbits at the greatest distance from Pluto. Justify your answer.",
       ["Hydra.",
        "It has the longest orbital period."],
       gate=True),
    _q("2020 Section 2 Q4(c)",
       "The space probe New Horizons passed close by the planet Jupiter on its journey to Pluto.",
       "Explain how passing close to Jupiter reduced the journey time to Pluto.",
       ["It received a gravitational boost (slingshot, catapult) from Jupiter.",
        "This caused an increase in its speed (kinetic energy)."],
       avoid="The marks are independent."),
    _q("2025 Section 2 Q4(a)",
       "A spacecraft launched in 2023 is travelling to the asteroid Psyche, in the asteroid belt between Mars and "
       "Jupiter. On its journey it will pass close by the planet Mars.",
       "Explain how passing close to Mars will reduce the journey time to Psyche.",
       ["It experiences a (gravitational) slingshot (catapult) from Mars.",
        "This causes an increase in its speed (velocity, kinetic energy)."],
       avoid="The marks are independent. 'Accelerate' is accepted for the second mark."),
    _q("2025 Section 2 Q4(b)(i)",
       "The spacecraft travelling to Psyche has an ion drive engine, which produces a very small unbalanced force. The "
       "spacecraft has a large mass.",
       "Explain how this small unbalanced force can still result in a large increase in speed, even though the "
       "spacecraft has a large mass.",
       ["The unbalanced force is applied over an extended (long) period of time."]),
    _q("2020 Section 2 Q4(d)(ii)",
       "The space probe New Horizons maintained a constant speed as it travelled on towards Pluto.",
       "Explain, in terms of forces, why New Horizons did not have to use any fuel in order to maintain this speed.",
       ["There is no friction (air resistance, opposing force) in space.",
        "There are no forces acting against it, therefore there is no unbalanced force."],
       avoid="The marks are independent. There is no requirement for any engine force."),
    _q("2022 Section 2 Q3(b)",
       "A spaceship on Mars is being prepared for the return journey to Earth. The rocket engines exert a constant "
       "upward force.",
       "State what happens to the acceleration of the spaceship as its altitude increases. Justify your answer.",
       ["The acceleration increases.",
        "The mass (weight) decreases as fuel is used (or the gravitational field strength decreases with altitude)."],
       avoid="Look for the effect first, otherwise no marks. Reference to air resistance is accepted on Mars.",
       gate=True),
    _q("2024 Section 2 Q4(c)",
       "NASA is planning a crewed mission to the Moon. During the first part of the return journey from the Moon, the "
       "rockets on the transportation module exert a constant upward force.",
       "State what will happen to the acceleration of the transportation module during this part of the journey. You "
       "must justify your answer.",
       ["The acceleration increases.",
        "The mass decreases as fuel is used (or the weight decreases, or the gravitational field strength decreases "
        "with altitude).",
        "The unbalanced force increases."],
       avoid="Ignore any reference to air resistance or friction. Any one of the justifications earns the second "
             "mark; the third is for the unbalanced force increasing.", gate=True),
    _q("2024 Section 2 Q4(b)",
       "NASA is planning a crewed mission to the Moon. Astronauts will travel to the surface of the Moon in a "
       "transportation module and remain there for approximately one week.",
       "Describe one physics-related challenge these astronauts will face while on the surface of the Moon.",
       ["Exposure to radiation (or a pressure differential, extreme temperatures, or a different gravitational "
        "field strength)."],
       avoid="Non-physics challenges (lack of air or oxygen, food, water) are ignored. 'Gravity' in place of "
             "'gravitational field strength' is not accepted."),
    _q("2024 Section 2 Q15(a)",
       "A passage explains that spacecraft travelling to distant parts of the Solar System need a source of power. "
       "Many use solar cells, but some, such as Voyager 2, use radioisotope thermoelectric generators (RTGs).",
       "Explain why solar cells may not be a suitable source of power when exploring distant parts of the Solar "
       "System.",
       ["Less energy (power, light) from the Sun is available at greater distance from the Sun (or the spacecraft "
        "may be in the shade of planets or moons)."],
       avoid="'It is too far away' alone is not accepted. Responses in terms of light from stars are not accepted."),
    _q("2025 Section 2 Q4(b)(ii)",
       "The ion drive engine of a spacecraft is powered by solar cells. Near the Earth the solar cells provide 20 kW "
       "of electrical power. As the spacecraft approaches Psyche they will only produce 2.3 kW.",
       "Explain why the solar cells produce less power as the spacecraft approaches Psyche.",
       ["The solar cells receive less light (energy) from the Sun."],
       avoid="A response in terms of 'greater distance from the Sun' alone is not accepted, and neither is an "
             "indication that there is no light."),
    _q("2023 Section 2 Q3(a)",
       "A table gives the orbital periods and altitudes of some satellites, including Astra 1KR (altitude 36 000 km, "
       "period 24 hours), UKube-1 (825 km, 101 minutes) and Vela 4B (111 000 km, 111 hours). Television signals are "
       "transmitted from satellites that remain above the same point on the Earth’s surface at all times.",
       "State which of the satellites in the table is used to transmit these television signals. You must justify "
       "your answer.",
       ["Astra 1KR.",
        "It is a geostationary satellite (it has an orbital period of 24 hours, or an orbital altitude of "
        "36 000 km)."],
       gate=True),
    _q("2025 Section 2 Q12(a)(ii)",
       "A golfer’s GPS device uses signals from satellites in orbit around the Earth. A GPS satellite orbits at an "
       "altitude of about 20 200 km.",
       "State whether the GPS satellites are geostationary satellites. You must justify your answer.",
       ["They are not geostationary.",
        "They do not have an orbital period of 24 hours (or they are not at an orbital altitude of 36 000 km)."],
       avoid="The converse justification (geostationary satellites have a period of 24 hours) is accepted.",
       gate=True),
    _q("2026 Section 2 Q4(d)",
       "A satellite is transported into space using a rocket. At the end of its working life the satellite re-enters "
       "the Earth’s atmosphere.",
       "Explain why the satellite appears as a bright light moving across the sky as it re-enters the atmosphere.",
       ["It experiences friction (air resistance, drag) with the Earth’s atmosphere.",
        "Kinetic energy is converted into heat and light."],
       avoid="The marks are independent."),
]

_COSMOLOGY_2 = []  # Cosmology lives in explain_questions_n5_pom_waves.py

_NUCLEAR_RADIATION = [
    _q("2023 Section 2 Q13(a)",
       "An experiment investigates the radiation emitted from different radioactive sources. Different absorbing "
       "materials are placed in turn between the source and a Geiger-M\u00fcller tube and the count rate is found, as "
       "in the table. One of the sources emits beta radiation only, one emits gamma radiation only, and one emits "
       "both alpha and gamma radiation.",
       "State which source, X, Y or Z, emits both alpha and gamma radiation. Justify your answer.",
       ["Source Y.",
        "A sheet of paper absorbs alpha radiation (the count rate for Y drops from 823 to 350).",
        "Lead (8 mm) reduces the count rate further because it absorbs some gamma radiation, which penetrates the "
        "paper and aluminium."],
       avoid="Must have the correct source or no marks. The justification can also be given by explaining why it "
             "cannot be X or Z (one mark for each source explained correctly). The absorber must be linked with the "
             "type of radiation; '8 mm of lead absorbs all gamma' is not accepted.",
       gate=True, image="n5/2023_q13a_absorbers.png"),
    _q("2014 Section 2 Q8(b)",
       "An airport worker passes suitcases through an X-ray machine. X-rays can cause ionisation.",
       "Explain what is meant by ionisation.",
       ["An atom gains or loses electrons."],
       avoid="Ignore additional information."),
    _q("2016 Section 2 Q7(c)",
       "A spacecraft uses a radioisotope thermoelectric generator (RTG) powered by plutonium-238, which emits alpha "
       "radiation.",
       "Explain why a source that emits alpha radiation requires less shielding than a source that emits gamma "
       "radiation.",
       ["Alpha is more easily absorbed (less penetrating) than gamma, or gamma is absorbed by thicker or more dense "
        "materials."],
       avoid="It must be a comparison. 'Alpha is absorbed by paper' alone and 'gamma is absorbed by lead' alone are "
             "not accepted, and neither is a comparison of range in air alone."),
    _q("Specimen Section 2 Q12(c)",
       "A worker in the radiation industry uses a radioactive source that emits gamma rays. The source must be stored "
       "in a lead-lined container.",
       "Explain why a lead-lined container should be used.",
       ["Lead can absorb (some of) the gamma rays."]),
    _q("2018 Section 2 Q13(a)(i)",
       "A technician determines the half-life of a gamma radiation source using a Geiger-Müller tube and counter. "
       "Before the source is placed in position the technician measures the count with no source present.",
       "Explain why this measurement is made.",
       ["The counter reading will include the source and the background count (the background will need to be "
        "subtracted, or to determine the count rate due to the source)."]),
    _q("2026 Section 2 Q11(b)(i)",
       "A technician investigates the penetration of ionising radiation from a radioactive source, using absorbing "
       "materials, a Geiger-Müller tube and a stopclock. Before carrying out the experiment the technician "
       "measures the background count rate.",
       "Explain why the technician measures the background count rate.",
       ["The count rate will include the source and the background (the background count rate needs to be "
        "subtracted, to correct the count rate)."],
       avoid="Responses in terms of measuring or subtracting the activity, rather than count rate, are not "
             "accepted."),
    _q("2018 Section 2 Q13(c)(i)",
       "A technician determines the half-life of a gamma source with a Geiger-Müller tube placed about 30 cm from "
       "the source. The technician must now determine the half-life of an alpha radiation source.",
       "Suggest a change the technician must make to the experimental set-up to determine the half-life of the alpha "
       "radiation source. Justify your answer.",
       ["Reduce the distance between the detector and the source.",
        "Alpha is absorbed by a few cm of air (alpha has a shorter range than gamma)."],
       avoid="The suggestion must be correct, otherwise no marks. 'Alpha is weaker' or 'gamma is stronger' is not "
             "accepted.", gate=True),
    _q("2023 Section 2 Q13(b)(ii)",
       "A radioactive source that emits alpha and gamma radiation is placed at different distances above a metal "
       "grid, and the sparks produced as air ionises are observed: continuous sparking at 10 mm, few sparks at 30 mm "
       "and no sparks at 60 mm.",
       "Using information from the table, state which type of radiation emitted from the source is causing the air "
       "between the wire and metal grid to be ionised. You must justify your answer.",
       ["Alpha (radiation).",
        "Alpha only has a short range in air (fewer alpha particles would reach the spark counter at increased "
        "distance)."],
       gate=True),
    _q("2019 Section 2 Q12(d)",
       "A technician wears a film badge to monitor exposure to radiation. The badge contains photographic film behind "
       "windows of different materials: an open window, plastic, aluminium and lead.",
       "Explain how this badge is used to determine the type of radiation the technician has been exposed to.",
       ["The (photographic) film is blackened (darkened, fogged).",
        "The film behind the different windows is affected by different types of radiation (the windows absorb "
        "different radiations)."],
       avoid="The marks are independent. An incorrect statement about the absorption of a type of radiation loses "
             "the second mark."),
    _q("2025 Section 2 Q14(a)",
       "A radioactive tracer is added to the water entering an underground pipe so a leak can be found by monitoring "
       "the radiation with a detector above the road surface, over the earth and stone layers.",
       "Explain why a tracer that emits gamma radiation is used for this investigation, rather than one that only "
       "emits alpha or beta radiation.",
       ["Alpha and beta are unable to reach the detector (they would be absorbed by the ground layers); only gamma "
        "will reach the detector."]),
    _q("2014 Section 2 Q6(b)(i)",
       "A technician determines the half-life of a radioactive source using a Geiger-Müller counter, a tube, "
       "the source and a stopclock.",
       "Describe how the apparatus could be used to obtain the experimental data required to produce a graph of count "
       "against time.",
       ["Measure the count in a set time interval.",
        "Repeat at (regular) intervals.",
        "Measure the background count and then subtract it."],
       avoid="The marks are independent. The description must refer to the apparatus shown; using a rate meter "
             "gives a maximum of 2 marks."),
    _q("2019 Section 2 Q12(a)",
       "A technician determines the half-life of a radioactive source using a clock, a counter, a Geiger-Müller "
       "tube and the source.",
       "Describe how the apparatus can be used to determine the half-life of the radioactive source.",
       ["Measure the count in a set time.",
        "Repeat at (regular) intervals.",
        "Measure and subtract the background count."],
       avoid="'Activity' is not accepted as an alternative to counts in a set time. The description must refer to "
             "the apparatus shown. Using a ratemeter gives a maximum of 2 marks."),
]

_HALF_LIFE = [
    _q("2015 Section 2 Q6(b)(i)",
       "A paper mill uses a radioactive source to monitor the thickness of paper. Paper passes between rollers, with "
       "the source above it and a Geiger-M\u00fcller tube and counter below it. Radiation passing through the paper "
       "is detected by the Geiger-M\u00fcller tube. The source must have a half-life that allows the system to run "
       "continuously. The sources available are: W (600 years, alpha), X (50 years, beta), Y (4 hours, beta) and "
       "Z (350 years, gamma).",
       "State which radioactive source should be used. You must explain your answer.",
       ["Source X.",
        "A beta source is required (alpha would be absorbed by the paper; gamma would pass straight through).",
        "It has a long half-life (Y\u2019s half-life is too short, so the count rate would not stay steady)."],
       avoid="The first mark can only be awarded if an explanation is attempted. If X is not chosen, no marks. "
             "Explaining why each of the other three sources should not be used is also accepted.",
       gate=True, image="n5/2015_q6b_paper_mill.png"),
    _q("2018 Section 2 Q12(b)",
       "A tritium torch contains a sealed glass capsule of radioactive tritium gas. Beta particles emitted by the "
       "gas are absorbed by a coating on the inside of the capsule, which then emits visible light. The half-life "
       "of tritium is 12.3 years. The manufacturer states that the torch will work effectively for 15 years.",
       "Explain why the torch will be less effective after this time.",
       ["The activity of the tritium source is less (fewer beta particles emitted per second).",
        "Less light is produced."],
       avoid="The marks are independent. 'Radioactivity' in place of 'activity' is not accepted."),
    _q("2026 Section 2 Q12(a)",
       "Gold-198 is used as a radioactive source in the treatment of cancer. A sample with an initial activity of "
       "74 MBq has a half-life of 2.7 days. The sample must be used within 48 hours.",
       "Explain why the sample will be less effective after this time.",
       ["The activity of the source decreases (with time), so fewer radioactive particles are emitted per second."],
       avoid="'The source will be weaker', 'the radiation decreases' and 'the radioactivity decreases' are not "
             "accepted."),
    _q("2024 Section 2 Q15(d)",
       "Voyager 2 is powered by radioisotope thermoelectric generators (RTGs) containing plutonium, and has been "
       "travelling through space for nearly 50 years.",
       "Explain why the power output of the RTGs on Voyager 2 has decreased over this time.",
       ["The activity of the plutonium decreases (with time)."],
       avoid="'Radioactivity' in place of 'activity' is not accepted."),
    _q("2022 Section 2 Q13(b)(ii)",
       "Smoke detectors contain a radioactive source that causes ionisation of the air between two charged plates. "
       "It is recommended that smoke detectors are replaced every ten years. Some other radioactive sources with "
       "very short half-lives are considered for use.",
       "Explain why these sources would not be suitable for use in a smoke detector.",
       ["The half-lives of the sources are too short.",
        "The smoke detectors would only work for a short time (would need to be replaced frequently, would not last "
        "10 years)."]),
    _q("2025 Section 2 Q14(b)(ii)",
       "A radioactive tracer is needed to find a leak in an underground pipe, monitored over a few hours by a "
       "detector above the ground. The sources available are sodium-24 (half-life 15 hours, beta and gamma), "
       "bismuth-204 (11.2 hours, beta), barium-133 (10.5 years, gamma) and barium-137m (2.6 minutes, gamma).",
       "State which of these radioactive sources should be used for this investigation. You must justify your "
       "answer.",
       ["Sodium-24.",
        "It is a gamma emitter and has a suitable half-life (bismuth-204 is a beta emitter only, barium-133’s "
        "half-life is too long, barium-137m’s half-life is too short)."],
       avoid="The justification must deal with all three of the other sources.", gate=True),
    _q("Specimen Section 2 Q11(b)",
       "Trees continually absorb carbon-14 while they are alive. When a tree dies the carbon-14 is not replaced. "
       "Carbon-14 is radioactive and decays by beta emission; its half-life is about 5800 years. The age of a tree "
       "can be estimated by measuring the activity of a wood sample.",
       "Explain why this method could not be used to estimate the age of a tree that died 100 years ago.",
       ["The activity of a sample from the tree would not have reduced significantly (measurably) in 100 years."]),
]

_FISSION_FUSION = [
    _q("2017 Section 2 Q7(b)(i)",
       "Nuclear reactions are used to generate electrical energy in a nuclear power station.",
       "Explain how a single reaction can lead to the continuous generation of energy.",
       ["The neutrons produced can go on to cause further (fission) reactions (split more uranium nuclei).",
        "This causes a chain reaction (the process repeats)."],
       avoid="The marks are independent. If it is suggested that a single nucleus repeatedly splits, no marks are "
             "awarded."),
    _q("2020 Section 2 Q13(a)(ii)",
       "In a nuclear power station, nuclear reactions are used to generate electrical energy.",
       "Explain how a single reaction can lead to the continuous generation of energy.",
       ["The neutrons produced in the first reaction can go on to cause further reactions (split more nuclei).",
        "This process repeats (a chain reaction occurs)."],
       avoid="The marks are independent. If it is suggested that a single nucleus repeatedly splits, no marks are "
             "awarded."),
    _q("2024 Section 2 Q15(b)",
       "Voyager 2 is powered by RTGs in which plutonium decays to uranium.",
       "Explain why the decay of plutonium to uranium is described as a nuclear fission reaction.",
       ["The (plutonium, large) nucleus splits (into smaller nuclei)."],
       avoid="'Atom', 'molecule' or 'particle' in place of 'nucleus' is not accepted."),
    _q("2024 Section 2 Q15(c)",
       "A passage describes how the plutonium in a spacecraft RTG undergoes nuclear fission.",
       "Describe the role of neutrons in a nuclear fission chain reaction.",
       ["The neutrons released from one reaction",
        "go on to split other nuclei (cause further fissions)."],
       avoid="'Atoms', 'molecules' or 'particles' in place of 'nuclei' is not accepted."),
]

N5_SPACE_RADIATION = {
    ("Space", "Space Exploration"): _SPACE,
    ("Radiation", "Nuclear Radiation and Dosimetry"): _NUCLEAR_RADIATION,
    ("Radiation", "Half-Life"): _HALF_LIFE,
    ("Radiation", "Half-Life, Fission and Fusion"): _FISSION_FUSION,
}
