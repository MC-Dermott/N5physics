"""National 5 Properties of Matter and Waves explain, describe and justify questions (real SQA papers).
Same source, format and conventions as explain_questions_n5.py, which merges these in."""
from core.data.explain_questions_common import _q

_KINETIC_P_V = [
    _q("2017 Section 2 Q3(b)",
       "A bicycle pump with a sealed outlet contains air at an initial pressure of 1.0 × 10⁵ Pa. The piston "
       "is pushed slowly inwards so the volume of air in the pump decreases. The temperature of the air stays constant.",
       "Using the kinetic model, explain what happens to the pressure of the air inside the pump as its volume "
       "decreases.",
       ["The (individual) particles collide with the container walls more frequently.",
        "The (overall) force on the walls is greater.",
        "The pressure increases."],
       avoid="The marks are independent."),
    _q("2019 Section 2 Q8(c)(ii)",
       "A water rocket is a plastic bottle partly filled with water. Air is pumped in; when the pressure is great "
       "enough the tube detaches and water is forced out, launching the bottle. As the water leaves, the volume of "
       "the air in the bottle increases (at constant temperature).",
       "Using the kinetic model, explain what happens to the pressure of the air inside the bottle as the volume of "
       "the air increases.",
       ["The (individual) particles collide with the container walls less frequently.",
        "The (overall) force on the walls is less.",
        "The pressure decreases."],
       avoid="If a candidate says individual collisions have less or more force, or that the particles move "
             "slower or faster, the first mark is not awarded."),
    _q("Specimen Section 2 Q8(c)",
       "A student pushes the piston of a syringe containing a fixed mass of gas inwards and records the pressure with "
       "a pressure sensor. The temperature is constant.",
       "Using the kinetic model, explain the increase in the pressure of the gas in the syringe as its volume "
       "decreases.",
       ["The particles of gas strike the piston (walls) more often.",
        "Since p = F/A, this results in an increased pressure."]),
    _q("2023 Section 2 Q9(a)(iii)",
       "A crisp packet is sealed on the ground and carried by an aircraft to high altitude. The packet contains a "
       "fixed mass of gas.",
       "Describe how the kinetic model accounts for the pressure of the gas inside the crisp packet.",
       ["The (gas) particles collide with the walls of the packet."],
       avoid="'Atoms' or 'molecules' are accepted in place of 'particles'."),
    _q("2025 Section 2 Q10(a)",
       "A student investigates how the volume of a fixed mass of air in a syringe is related to its pressure, with "
       "the temperature kept constant, using a pressure meter.",
       "Describe how the kinetic model accounts for the pressure of the air in the syringe.",
       ["The (air) particles collide with the walls of the syringe."],
       avoid="'Atoms' or 'molecules' are accepted in place of 'particles'."),
]

_KINETIC_P_T = [
    _q("2018 Section 2 Q9(a)(ii)",
       "A student investigates the relationship between the pressure and temperature of a fixed mass of gas in a "
       "glass flask heated in a water bath, using a pressure sensor and a temperature sensor.",
       "Using the kinetic model, explain why the pressure of the gas increases as its temperature increases.",
       ["The kinetic energy of the gas particles increases (the particles move faster).",
        "The particles hit the walls of the container more often (more frequently) and with more force.",
        "The pressure increases."],
       avoid="The marks are independent. 'Particles hit the container walls more' alone is not accepted."),
    _q("2020 Section 2 Q9(b)(ii)",
       "A scuba diver uses compressed air from a cylinder. The cylinder is full and its temperature decreases.",
       "Using the kinetic model, explain why the pressure of the gas inside the full cylinder decreases as the "
       "temperature decreases.",
       ["The decrease in temperature decreases the kinetic energy of the gas particles (the particles move slower).",
        "The particles hit the walls of the container less often.",
        "The particles hit the walls of the container with less force."],
       avoid="The marks are independent. 'Particles hit the container walls less' alone is not accepted."),
    _q("2022 Section 2 Q9(d)",
       "The tyre pressure in racing cars is carefully monitored throughout a race. As the cars drive around the "
       "circuit, the temperature of the gas inside the tyres increases.",
       "Explain, using the kinetic model, how this affects the pressure of the gas inside the tyres.",
       ["The increase in temperature increases the kinetic energy of the particles (the particles move faster).",
        "The particles hit the tyre walls more frequently and with more force.",
        "The pressure in the tyre increases."],
       avoid="An incorrect statement about collisions (e.g. 'more frequent and less force') loses the second mark. "
             "'Particles hit the tyre walls more' alone is not accepted."),
    _q("2024 Section 2 Q10(a)(ii)",
       "A cyclist inflates the tyres on their bike before going cycling. The temperature of the gas inside the tyre "
       "then decreases.",
       "Explain, using the kinetic model, how the decrease in temperature affects the pressure of the gas inside the "
       "tyre.",
       ["The kinetic energy of the particles decreases (the particles move slower).",
        "The particles collide with the walls of the container less frequently, or with less force.",
        "The pressure decreases."],
       avoid="The marks are independent. 'Particles hit the walls of the container less' alone is not accepted."),
]

_GAS_EXPERIMENTS = [
    _q("Specimen Section 2 Q8(a)(ii)",
       "A student investigates the relationship between the pressure p and volume V of a fixed mass of gas in a "
       "syringe. A graph of pressure against 1/volume is plotted.",
       "Explain how the graph confirms that pressure is directly proportional to 1/volume.",
       ["The line of best fit is a straight line which passes through the origin."]),
    _q("Specimen Section 2 Q8(d)(i)",
       "A student investigating the pressure and volume of a gas in a syringe clamped the syringe rather than "
       "holding it in their hand.",
       "Explain why this is better experimental practice.",
       ["Using a clamp prevents heat from the student’s hand increasing the temperature of the gas in the syringe.",
        "If the temperature of the gas is not constant the experiment would not be valid."]),
    _q("Specimen Section 2 Q8(d)(ii)",
       "A student investigating the pressure and volume of a gas in a syringe has a short length of tubing between the "
       "syringe and the pressure sensor. A second student suggests that replacing it with a longer tube would improve "
       "the experiment.",
       "Explain why this student’s suggestion is incorrect.",
       ["The volume of air in the tubing is not being read from the scale on the syringe.",
        "A longer length of tubing would increase the (systematic) uncertainty in the experiment."]),
    _q("2018 Section 2 Q9(b)",
       "A student investigates the pressure and temperature of a fixed mass of gas in a glass flask heated in a water "
       "bath. The temperature sensor is in the water and only part of the flask is below the water surface.",
       "State one way in which the set-up of the experiment could be improved to give more reliable results. Justify "
       "your answer.",
       ["Have more of the flask under the water (or place the temperature sensor in the flask, or reduce the length "
        "of the connecting tube).",
        "So that the gas is at the same temperature (heated evenly) (or so that the temperature of the gas is being "
        "measured, or so that all the gas is being heated)."],
       avoid="'Repeat measurements' is not accepted: it must be an improvement to the set-up. The justification "
             "must match the improvement chosen.", gate=True),
    _q("2026 Section 2 Q7(a)",
       "A volume of gas is trapped in a capillary tube by a bead of liquid. A student places the tube in hot water and "
       "plots a graph of the length of gas (volume) against temperature in °C. The line of best fit does not pass "
       "through the origin.",
       "The student wants to show that the volume of the gas is directly proportional to its temperature. Explain why "
       "the student’s graph does not demonstrate this relationship.",
       ["The line of best fit does not go through the origin.",
        "The temperature has not been plotted in kelvin."],
       avoid="The marks are independent. 'Does not pass through 0' alone is not accepted."),
    _q("2026 Section 2 Q7(c)",
       "A student investigating how the volume of a gas in a capillary tube depends on temperature stirs the water in "
       "the beaker at regular intervals.",
       "Explain why stirring the water is good experimental practice.",
       ["So that the gas is heated evenly (the temperature of the water is evenly distributed)."]),
]

_HEAT = [
    _q("2018 Section 2 Q8(a)(ii)",
       "A student determines the specific heat capacity of water using an immersion heater, a joulemeter and a "
       "thermometer. The value obtained is different from the value in the data sheet.",
       "Explain why the value determined from the experiment is different from the value quoted in the data sheet.",
       ["Heat (energy) is lost to the surroundings (not all the heat is transferred into the water)."],
       avoid="'Heat loss' alone is not accepted: it must be clear where the heat is going. 'Heat used to heat up the "
             "heater/beaker' is also accepted."),
    _q("2019 Section 2 Q7(b)(iii)",
       "A hot water dispenser rated 3.5 kW takes 26 s to heat enough water for one cup. The mass of steam produced "
       "from the spare energy was calculated.",
       "Explain why, in practice, the mass of steam produced is less than calculated.",
       ["Heat (energy) is lost to the surroundings (not all the heat is transferred to the water)."],
       avoid="'Heat loss' alone is not accepted: it must be clear where the heat goes."),
    _q("2022 Section 2 Q8(b)(ii)",
       "An electric iron operates at 230 V a.c. and has a power rating of 1750 W. The maximum temperature reached by "
       "the soleplate is calculated using Eh = cmΔT.",
       "Explain why the maximum temperature reached by the soleplate will be less than that calculated.",
       ["Heat (energy) is lost to the surroundings (the rest of the iron, the clothes)."],
       avoid="'Heat loss' alone is not accepted: it must be clear where the heat is going."),
    _q("2023 Section 2 Q8(a)(ii)",
       "A set of hair straighteners contains a pair of titanium plates that are heated. The heat energy gained by a "
       "plate is calculated.",
       "Explain why the energy supplied to the titanium plate is greater than the heat energy gained by the plate.",
       ["Heat (energy) is lost to the surroundings."],
       avoid="'Heat loss' alone is not accepted: it must be clear where the heat goes."),
    _q("2024 Section 2 Q9(b)(ii)",
       "A microwave oven is used to heat 0.020 kg of water in a baby’s feeding bottle to produce steam. The "
       "minimum energy required to produce 0.014 kg of steam was calculated.",
       "Explain why the total energy used by the microwave oven during this time is different to the minimum energy "
       "required to produce the steam.",
       ["Heat is lost to the surroundings (or some energy is used to heat the turntable, or converted to sound)."],
       avoid="'Heat loss' alone is not accepted."),
    _q("2026 Section 2 Q6(c)(ii)(B)",
       "A dishwasher has a power rating of 1.5 kW. The minimum time taken to heat the water from 12 °C to 65 °C "
       "was calculated.",
       "Explain why, in practice, it takes longer to heat the water than the time calculated.",
       ["Heat energy is lost (from the water) to the surroundings (or some energy is used to heat the "
        "dishwasher, dishes or element)."],
       avoid="'Heat loss' alone is not accepted: there must be an indication of where the heat is going."),
    _q("2020 Section 2 Q8(c)",
       "A storage heater heats a material overnight. A manufacturer raises the temperature of 2.5 kg of clay brick "
       "from 22 °C to 250 °C, then repeats the test with oil. The oil has a greater specific heat capacity "
       "than the clay brick.",
       "State whether the time taken to heat the oil is less than, equal to or greater than the time to heat the clay "
       "brick. Justify your answer.",
       ["The time taken is greater.",
        "The specific heat capacity of the oil is greater (than that of clay brick)."],
       gate=True),
    _q("2018 Section 2 Q8(c)",
       "A student has already determined the specific heat capacity of water using an immersion heater. A second "
       "experiment uses water at 100 °C in a beaker on a balance, with an immersion heater and a joulemeter, to "
       "find the specific latent heat of vaporisation of water.",
       "Describe how this apparatus would be used to determine a value for the specific latent heat of vaporisation of "
       "water. Your description must include the measurements made and any necessary calculations.",
       ["Measure the mass of water evaporated (the loss in mass).",
        "Measure the energy supplied (the joulemeter reading).",
        "Use Eh = ml to calculate l."],
       avoid="The marks are independent. 'Reading on the joulemeter' alone is not accepted; do not use extra "
             "apparatus (stopclocks, ammeters, voltmeters) to measure the energy."),
    _q("Specimen Section 2 Q7(c)(ii)",
       "A fridge/freezer makes ice from water. The time taken to make the ice is calculated by dividing the energy "
       "removed by the power of the cooling system.",
       "Explain why the actual time taken to make the ice will be longer than the time calculated.",
       ["Heat will be taken in from the surroundings.",
        "So the system will have additional heat to remove."]),
]

_PRESSURE = [
    _q("2018 Section 2 Q1(b)",
       "A passenger aircraft is flying horizontally. During the flight the aircraft uses fuel.",
       "Explain why the pressure exerted by the tyres of the aircraft on the runway after the flight is less than the "
       "pressure exerted by the tyres on the runway before the flight.",
       ["The mass (weight, downward force) is less.",
        "Pressure is force (weight) per unit area."],
       avoid="The second mark depends on the first. 'Lighter' is accepted for the first mark."),
]

_WAVE_BEHAVIOURS = [
    _q("2015 Section 2 Q3(d)",
       "A technician uses pulses of ultrasound to detect imperfections in a steel sample (speed in steel 5200 m/s). "
       "The steel is replaced with a brass sample of the same thickness. The time between the pulse being transmitted "
       "and received is greater in the brass than in the steel.",
       "State whether the speed of ultrasound in brass is less than, equal to or greater than the speed in steel. You "
       "must justify your answer.",
       ["The speed in brass is less (slower).",
        "The ultrasound takes a greater time to travel the same distance (thickness)."],
       avoid="If the effect is wrong, no marks are awarded. The justification must link the increased time and the "
             "same distance; a formula is accepted.", gate=True),
    _q("2017 Section 2 Q4(d)",
       "A student observes water waves entering a harbour. As the waves pass into the harbour the amplitude of the "
       "waves decreases.",
       "Explain this observation.",
       ["The energy of the waves decreases (is lost, or is spread over a greater area)."]),
    _q("Specimen Section 2 Q9(c)",
       "A mountain climber's mobile phone receives a signal from a transmitter at point X, on one side of a hill, but "
       "not at point Y, which is on the other side of the hill.",
       "Explain why the phone receives a signal at X but not at Y.",
       ["The waves from the transmitter diffract over the hill to reach X.",
        "They do not diffract enough to reach Y."]),
    _q("2019 Section 2 Q9(b)",
       "A pager receives a radio message, beeps loudly and flashes a light at the same time. A crew member holding "
       "the pager sees and hears them together. A second crew member 100 m away observes the beeps and the flashes.",
       "Explain why the second crew member does not observe the beeps and the flashes happening at the same time.",
       ["The speed of light is (much) greater than the speed of sound.",
        "The sound takes more time to travel the 100 m (so the light arrives first)."],
       avoid="'Different speeds' alone is not accepted for the first mark. It must be clear which arrives first."),
    _q("2023 Section 2 Q10(b)(ii)",
       "A car's parking sensor emits an ultrasound wave which reflects from a wall and is detected by the sensors on "
       "the car. The time between emission and detection is 0.015 s. During a second test, the car emits a different "
       "frequency of ultrasound towards the same wall.",
       "Explain why the time taken between this sound wave being emitted and detected is also 0.015 s.",
       ["The speed of sound in air is the same (or the distance is the same)."]),
    _q("2023 Section 2 Q11(b)",
       "The electromagnetic spectrum is shown in order of increasing wavelength: gamma rays, X-rays, ultraviolet, "
       "visible light, infrared, microwaves and radio waves.",
       "State which part of the electromagnetic spectrum experiences the greatest amount of diffraction. Justify your "
       "answer.",
       ["Radio (waves).",
        "They have the longest wavelength (or lowest frequency)."],
       avoid="'Longest' or 'largest' alone is not accepted."),
    _q("2024 Section 2 Q12(c)",
       "At a firework display a student moves near a tall building and now hears two bangs from each explosion: one "
       "directly and one reflected from the building.",
       "State how the amplitude of the second bang compares to the amplitude of the first bang. You must justify your "
       "answer.",
       ["The second bang has a smaller (less) amplitude (is quieter).",
        "The reflected sound has travelled further, so it has less energy (energy is lost on reflection)."],
       gate=True),
]

_REFRACTION = [
    _q("2018 Section 2 Q11(c)(ii)",
       "A rain sensor on a vehicle windscreen emits infrared light from LEDs, which passes through the glass windscreen "
       "and into a raindrop on the surface, before being received by infrared detectors. The raindrop has a lower "
       "optical density than the glass.",
       "State whether the wavelength of the infrared light in the raindrop is less than, equal to or greater than the "
       "wavelength of the infrared light in the glass. You must justify your answer.",
       ["The wavelength in the water is greater (than in the glass).",
        "The infrared light travels faster in water (the frequency stays the same), or it is refracted away from the "
        "normal."],
       avoid="If the effect is wrong, no marks are awarded.", gate=True),
    _q("2019 Section 2 Q11(b)",
       "A student shines a ray of red light through a triangular glass block. The student replaces the triangular "
       "block with a rectangular block made of the same material. The ray refracts in the same way.",
       "State whether the wavelength of the red light in this block is less than, the same as, or greater than the "
       "wavelength of the red light in the triangular glass block. Justify your answer.",
       ["The wavelength is the same.",
        "The blocks are made of the same material (same optical density, same refractive index, light travels at the "
        "same speed in both)."],
       avoid="If the effect is wrong, no marks are awarded.", gate=True),
    _q("2024 Section 2 Q12(b)(i)",
       "A ray of red light passes through a lens. One ray passes through the centre of the lens and does not change "
       "direction.",
       "Explain why the ray of red light passing through the centre of the lens does not change direction.",
       ["The ray of light is incident at 90° (perpendicular) to the lens, or along the normal (the angle of "
        "incidence is 0°)."],
       avoid="Any mention of the ray not refracting scores no marks."),
    _q("2025 Section 2 Q13(b)",
       "A student carries out an experiment to investigate the path of red light through a circular glass block. The "
       "ray of red light changes direction as it enters the block from air.",
       "Explain why the ray of red light changes direction as it enters the circular glass block.",
       ["Refraction takes place (there is a change in speed or wavelength).",
        "The ray is moving from a less optically dense into a more optically dense medium, or the angle of incidence "
        "is greater than 0°."],
       avoid="The marks are independent. The first mark is not awarded for a change in frequency or an increase in "
             "speed."),
    _q("2026 Section 2 Q8(d)(ii)",
       "A colour mixing ray box uses red, green and blue LEDs. A student directs a ray of green light through a glass "
       "block. The greater the frequency of the light, the more the light refracts as it enters the glass block. A "
       "second student repeats the experiment using the same angles of incidence.",
       "State the colour of LED, from the ray box, that will produce angles of refraction less than those obtained by "
       "the first student. Justify your answer.",
       ["Blue.",
        "It has a greater frequency (smaller wavelength) than green."],
       avoid="'Has a high frequency' or 'a small wavelength' alone is not accepted.", gate=True),
]

_EM_SPECTRUM = [
    _q("2022 Section 2 Q5(c)(ii)",
       "A passage describes a star. The light from the star has been split into a line (absorption) spectrum.",
       "Explain how the spectrum can be used to identify the elements present in the star.",
       ["The lines in this spectrum can be matched (compared) with the lines in the spectrum of the element (each "
        "element has a unique pattern of lines)."]),
]

_COSMOLOGY = [
    _q("2016 Section 2 Q13(d)",
       "A passage describes Betelgeuse, a star 640 light-years from Earth, which is at the end of its life.",
       "Betelgeuse may have already exploded in a supernova. Explain this statement.",
       ["The light (radiation) from the explosion has not reached the Earth yet (it takes 640 years to arrive)."],
       avoid="An explanation in terms of distance alone ('it is 640 light-years away') is not accepted; it must be "
             "in terms of time."),
    _q("2022 Section 2 Q5(b)",
       "A passage describes Rigel, a blue supergiant star about 860 light-years from Earth.",
       "Explain why the supernova explosion may already have happened but has not yet been detected.",
       ["Light (EM radiation) will take 860 years to reach Earth (the light from the explosion has not reached Earth "
        "yet)."],
       avoid="An explanation in terms of distance alone is not accepted. No mark if the answer refers to the time "
             "taken for the debris to reach Earth."),
]

N5_POM = {
    ("Properties", "Gas Laws"): _KINETIC_P_V + _KINETIC_P_T + _GAS_EXPERIMENTS,
    ("Properties", "Heat"): _HEAT,
    ("Properties", "Pressure"): _PRESSURE,
}
N5_WAVES = {
    ("Waves", "Wave Parameters and Behaviours"): _WAVE_BEHAVIOURS,
    ("Waves", "Refraction of Light"): _REFRACTION,
    ("Waves", "Electromagnetic Spectrum"): _EM_SPECTRUM,
}
N5_SPACE_COSMOLOGY = {
    ("Space", "Cosmology"): _COSMOLOGY,
}
