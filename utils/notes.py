import re

NOTES = {

    "speed_distance_time": """
## Speed, Distance and Time — $d = vt$

**Definition:** Speed is the distance travelled per unit of time.

**Key equation:**
$$d = vt$$

| Symbol | Quantity | Unit |
|---|---|---|
| d | Distance | m (metres) |
| v | Speed (or average speed $\\bar{v}$) | m/s |
| t | Time | s (seconds) |

**Rearrangements:**
$$v = \\frac{d}{t}$$
$$t = \\frac{d}{v}$$

**Unit conversions:**

| To convert | Multiply by |
|---|---|
| km → m | × 1000 |
| minutes → s | × 60 |
| hours → s | × 3600 |

> **Important:** Always convert distance to metres and time to seconds before substituting.
""",

    "resistor_combinations": """
## Resistor Combinations

**Definition:** The total (equivalent) resistance of a combination of resistors is the single
resistance that would draw the same current for the same supply voltage.

**Series** (resistors in a single chain):
$$R_T = R_1 + R_2 + R_3$$

**Parallel** (resistors across the same two points):
$$\\frac{1}{R_T} = \\frac{1}{R_1} + \\frac{1}{R_2} + \\frac{1}{R_3}$$

For two resistors in parallel this simplifies to:
$$R_T = \\frac{R_1 \\times R_2}{R_1 + R_2}$$

| Symbol | Quantity | Unit |
|---|---|---|
| $R_T$ | Total (equivalent) resistance | Ω (Ohms) |
| $R_1, R_2, R_3$ | Individual resistances | Ω (Ohms) |

**Mixed circuits — work step by step:**
1. Identify the pair that is combined first (series or parallel)
2. Replace that pair with its equivalent resistance $R_{ab}$
3. Combine $R_{ab}$ with the remaining resistor using the appropriate formula

| Arrangement | Step 1 | Step 2 |
|---|---|---|
| $(R_1 + R_2) \\parallel R_3$ | $R_{12} = R_1 + R_2$ | $R_T = \\frac{R_{12} \\times R_3}{R_{12} + R_3}$ |
| $(R_1 \\parallel R_2) + R_3$ | $R_{12} = \\frac{R_1 R_2}{R_1 + R_2}$ | $R_T = R_{12} + R_3$ |

> **Important:** In parallel, the total resistance is always **less** than the smallest individual resistor.
""",

    "ohms_law": """
## Ohm's Law — $V = IR$

**Definitions:**
- Current is the rate of flow of electric charge per unit time.
- Voltage (potential difference) is the energy transferred per unit charge.
- Resistance is a measure of how strongly a component opposes the flow of current.

**Key equation:**
$$V = IR$$

| Symbol | Quantity | Unit |
|---|---|---|
| V | Voltage (potential difference) | V (Volts) |
| I | Current | A (Amperes) |
| R | Resistance | Ω (Ohms) |

**Rearrangements:**
$$I = \\frac{V}{R}$$
$$R = \\frac{V}{I}$$

**Prefix conversions:**

| Prefix | Symbol | Factor |
|---|---|---|
| milli | mA, mV | $\\times 10^{-3}$ |
| kilo | kΩ | $\\times 10^{3}$ |

> **Important:** Convert mA to A (÷ 1000) and kΩ to Ω (× 1000) before substituting.
""",

    "radiation_activity": """
## Activity — $A = \\frac{N}{t}$

**Definition:** Activity is the number of nuclear decays per unit time (per second).

**Key equation:**
$$A = \\frac{N}{t}$$

| Symbol | Quantity | Unit |
|---|---|---|
| A | Activity | Bq (Becquerels) |
| N | Number of nuclear decays | (none) |
| t | Time | s (seconds) |

**Rearrangements:**
$$N = At$$
$$t = \\frac{N}{A}$$

**Time conversions:**
$$1\\ \\text{minute} = 60\\ \\text{s}$$
$$1\\ \\text{hour} = 3600\\ \\text{s}$$

> **Important:** One Becquerel = one decay per second. Always convert time to seconds.
""",

    "vt_graph_distance_s3": """
## Distance from Speed-Time Graphs

**Warning:** the speed on these graphs keeps changing, so you **cannot** calculate distance
using distance = speed × time directly. Instead, use the fact that:
$$\\text{distance travelled} = \\text{area between the line and the time-axis}$$

This area is usually a rectangle, a triangle, or a shape made up of several rectangles and
triangles added together.

$$\\text{Area of rectangle} = \\text{length} \\times \\text{width}$$
$$\\text{Area of triangle} = \\tfrac{1}{2} \\times \\text{base} \\times \\text{height}$$

> **Important:** If the graph doesn't start at t = 0, always use the *time interval* between
> the two points (e.g. B's time minus A's time) as the base — not just the end time on its own.
> Split any compound shape into rectangles and triangles first, then add every section together.
""",

    "vt_graph_acceleration_s3": """
## Acceleration from Speed-Time Graphs

**The acceleration of an object is equal to the gradient (slope) of its speed-time graph.**
$$a = \\frac{\\Delta v}{t}$$
$$\\Delta v = \\text{final speed} - \\text{initial speed}$$

The steeper the line, the greater the size of the acceleration. A line sloping **upward**
means the object is speeding up (positive acceleration); a line sloping **downward** means
it's slowing down (negative acceleration). A **flat, horizontal** section means constant
speed — zero acceleration.

> **Important:** Always read the two points straight off the graph — the initial speed is
> the **height at the start** of the section, the final speed is the **height at the
> end** of the section, and *t* is the **time interval** between them (not necessarily
> starting from t = 0). For a multi-section graph, always use the two points at the ends of
> the *one section* you're asked about — don't use the total time for the whole graph.
""",

    "unbalanced_forces_s3": """
## Unbalanced (Resultant) Forces

**Definition:** When forces on an object don't cancel out, there's an **unbalanced
(resultant) force** — this causes the object to accelerate. If the forces are balanced,
the object moves at a constant velocity (or stays at rest) — Newton's First Law.

**Key equations:**
$$F_{\\text{unbalanced}} = F_{\\text{applied}} - F_{\\text{opposing}}$$
$$F = ma$$

For an object launching or lifting **vertically**, the opposing force is its own weight:
$$F_{\\text{unbalanced}} = F_{\\text{applied}} - W$$

where
$$W = mg$$

> **Important:** Always find the weight first (using the object's mass) before you can
> find the unbalanced force — the applied force alone is not the answer. If the applied
> force and weight are equal, the unbalanced force is zero and the object does not
> accelerate.

**Free body diagrams:** draw the object as a box and each force as an arrow starting on the
box, pointing the way the force acts, labelled with its size. Bigger forces get longer arrows.

**Slowing down:** when the resistive forces are bigger than the driving force the unbalanced force (and the acceleration) points backwards, so the object slows down. With no driving force the unbalanced force is just the resistive force.

**Skydivers:** at first the weight is bigger than the air resistance, so the skydiver
accelerates downwards. Air resistance grows with speed until it equals the weight: the forces
are balanced and the skydiver falls at a constant speed (**terminal velocity**). Opening the
parachute makes the air resistance bigger than the weight, so the skydiver slows down until the
air resistance again equals the weight, at a new, lower terminal velocity.
""",

    "weight_calculations_s3": """
## Weight Calculations — $W = mg$

**Definitions:**
- **Mass** is the amount of matter in an object, measured in kg. It does **not** change
  with location.
- **Weight** is the force of gravity on an object, measured in N. It **does** change with
  location, because it depends on $g$ (gravitational field strength), which is different
  on every planet.

**Key equation:**
$$W = mg$$

| Symbol | Quantity | Unit |
|---|---|---|
| W | Weight | N |
| m | Mass | kg |
| g | Gravitational field strength | N/kg |

**Rearrangements:**
$$m = \\frac{W}{g}$$
$$g = \\frac{W}{m}$$

**Identifying an unknown planet:** if you're given a mass and a weight but not told which
planet you're on, calculate $g = \\frac{W}{m}$ and match it against a table of g-values.

| Planet | g (N/kg) |
|---|---|
| Mercury | 3.7 |
| Venus | 8.9 |
| Earth | 9.8 |
| Mars | 3.7 |
| Jupiter | 23 |
| Saturn | 9.0 |
| Neptune | 11 |
| Uranus | 8.7 |

> **Important:** An object's *mass* is the same on every planet — only its *weight*
> changes, because $g$ is different. Never assume mass changes when the location changes.
""",

    "instantaneous_speed_s3": """
## Instantaneous Speed — using a light gate

**Definitions:**
- **Average speed** is the total distance travelled divided by the total time taken — it tells you
  nothing about the speed at any one moment.
- **Instantaneous speed** is the speed of an object at one exact point/moment in time.

**Same equation as average speed, applied over a very short distance:**
$$v = \\frac{d}{t}$$

A light gate measures instantaneous speed by timing how long a small interrupt card (or the object
itself, e.g. a ball bearing) takes to block the beam. Because this width and time are so small, the
speed barely changes while it passes through — so $d \\div t$ over the *gate* width and *gate* time
gives a close approximation to the speed at that exact point.

| Symbol | Quantity | Unit |
|---|---|---|
| d | Card/object width (**convert to metres**) | m |
| t | Light gate blocking time | s |
| v | Instantaneous speed | m/s |

> **Important:** Never use the total release-to-gate distance/time to find the instantaneous speed —
> that only gives the *average* speed over the whole run. If the object is accelerating (e.g. rolling
> down a slope), the instantaneous speed at the gate will be different from the average speed. Always
> convert the card/object width from cm/mm to metres before dividing.
""",

    "acceleration_s3": """
## Acceleration — $a = \\frac{\\Delta v}{t}$

**Definitions:**
- Acceleration is the change in speed of an object per second.
- A **positive** acceleration means the object is speeding up; a **negative** acceleration means
  it is slowing down (decelerating).

**Key equation:**
$$a = \\frac{\\Delta v}{t}$$

| Symbol | Quantity | Unit |
|---|---|---|
| a | Acceleration | m/s² |
| Δv | Change in speed | m/s |
| t | Time | s |

**Change in speed:** find it by taking the final speed minus the initial speed.
$$\\Delta v = \\text{final speed} - \\text{initial speed}$$

**Rearrangements:**
$$\\Delta v = at$$
$$t = \\frac{\\Delta v}{a}$$

> **Important:** If the acceleration is negative, the final speed will be lower than the
> initial speed.
""",
    "acceleration_n5": """
## Acceleration — $a = \\frac{v - u}{t}$

**Definitions:**
- Acceleration is the change in speed of an object per second.
- A **positive** acceleration means the object is speeding up; a **negative** acceleration means
  it is slowing down (decelerating).

**Key equation:**
$$a = \\frac{v - u}{t}$$

| Symbol | Quantity | Unit |
|---|---|---|
| a | Acceleration | m/s² |
| u | Initial speed | m/s |
| v | Final speed | m/s |
| t | Time | s |

**Rearrangements:**
$$v - u = at$$
$$v = u + at$$
$$u = v - at$$

> **Important:** The change in speed is $v - u$. If the acceleration is negative, the final
> speed will be lower than the initial speed.
""",

    "dynamics_newton": """
## Newton's Second Law — F = ma

> **Calculate the unbalanced force first**, before finding anything else.
> - If you have an acceleration, use **F = ma**.
> - If you don't, use **unbalanced force = forwards force − friction**.

**Definitions:**
- Force is a push or pull, measured in Newtons, that can change an object's speed, direction of
  motion, or shape.
- Acceleration is the change in speed (velocity) per second.

**Key equation:**
$$F = ma$$

| Symbol | Quantity | Unit |
|---|---|---|
| F | Force (unbalanced/resultant) | N (Newtons) |
| m | Mass | kg (kilograms) |
| a | Acceleration | m/s² |

**Rearrangements:**
$$a = \\frac{F}{m}$$
$$m = \\frac{F}{a}$$

**Forward force, friction, and the unbalanced force:**
$$F_{\\text{friction}} = F_{\\text{forwards}} - F_{\\text{unbalanced}}$$
$$F_{\\text{forwards}} = F_{\\text{friction}} + F_{\\text{unbalanced}}$$
""",

    "dynamics_weight": """
## Weight — W = mg

**Definition:** Weight is the force of gravity acting on an object's mass.

**Key equation:**
$$W = mg$$

| Symbol | Quantity | Unit |
|---|---|---|
| W | Weight | N (Newtons) |
| m | Mass | kg (kilograms) |
| g | Gravitational field strength | N/kg |

**Rearrangements:**
$$m = \\frac{W}{g}$$
$$g = \\frac{W}{m}$$

> **Important:** On Earth, $g = 9.81$ N/kg. Always check which planet/body you are on. Convert grams to kilograms before substituting ($\\div 1000$).
""",

    "energy_gpe": """
## Gravitational Potential Energy — $E_p = mgh$

**Definition:** Gravitational potential energy is the energy an object has because of its height
above a reference level (e.g. the ground).

**Key equation:**
$$E_p = mgh$$

| Symbol | Quantity | Unit |
|---|---|---|
| $E_p$ | Gravitational potential energy | J (Joules) |
| m | Mass | kg |
| g | Gravitational field strength | N/kg |
| h | Height | m |

**Rearrangements:**
$$m = \\frac{E_p}{gh}$$
$$h = \\frac{E_p}{mg}$$

> **Important:** Mass must be in kg. On Earth use $g = 9.8$ N/kg.
""",

    "energy_ke": """
## Kinetic Energy — $E_k = \\frac{1}{2}mv^2$

**Definition:** Kinetic energy is the energy an object has because of its motion.

**Key equation:**
$$E_k = \\frac{1}{2}mv^2$$

| Symbol | Quantity | Unit |
|---|---|---|
| $E_k$ | Kinetic energy | J (Joules) |
| m | Mass | kg |
| v | Speed/velocity | m/s |

**Rearrangements:**
$$m = \\frac{2E_k}{v^2}$$
$$v = \\sqrt{\\frac{2E_k}{m}}$$

> **Units:** Ek must use **kg**, **m/s** and **J** — convert first:
> grams → kg ($\\div 1000$), tonnes → kg ($\\times 1000$), kJ → J ($\\times 1000$), MJ → J ($\\times 1\\,000\\,000$).
>
> **Important:** Don't forget the $\\frac{1}{2}$ factor. Only $v$ is squared. Square root when finding $v$.
""",

    "energy_work": """
## Work Done — $E_W = Fd$

**Definition:** Work done is a measure of the change in energy caused by a force acting on an
object as it moves through a distance. Whenever a force does work, it changes the energy an
object has in one of three ways:

- **Force increases the energy an object has** — e.g. pushing a stationary trolley forward
  increases its kinetic energy.
- **Force decreases the energy an object has** — e.g. friction acting on a sliding box
  decreases its kinetic energy.
- **Force changes the type of energy an object has** — e.g. lifting a book at constant speed
  does work against gravity, changing chemical energy (in your muscles) into gravitational
  potential energy.

**Key equation:**
$$E_W = Fd$$

| Symbol | Quantity | Unit |
|---|---|---|
| $E_W$ | Work done (energy transferred) | J (Joules) |
| F | Force | N (Newtons) |
| d | Distance moved in direction of force | m |

**Rearrangements:**
$$F = \\frac{E_W}{d}$$
$$d = \\frac{E_W}{F}$$

> **Important:** The distance must be in the same direction as the force, in **m** (and force in **N**).
>
> **Time is not needed.** $E_W = Fd$ has no $t$ in it — if a question gives you a time, ignore it.
""",

    "energy_conservation": """
## Conservation of Energy

**Definition:** Energy cannot be created or destroyed — it can only be changed from one form
into another. The total energy stays the same.

**Falling objects (no air resistance):** all the gravitational potential energy lost becomes
kinetic energy gained.
$$E_p \\text{ lost} = E_k \\text{ gained}$$

**Method:** calculate the **initial energy** first, as a number in J. Then use that value as the
energy at the end and solve for the missing quantity (the mass is always given — use it).

**Objects thrown upwards:** at the maximum height the object is momentarily stopped, so all of
its kinetic energy has become gravitational potential energy.

**When friction acts:** some energy is converted into **heat** (and sound). The energy lost is
equal to the work done against friction.
$$E_{lost} = E_p - E_k \\qquad E_W = Fd$$

**Braking:** the kinetic energy of a vehicle is converted into heat in the brakes. The work done
by the brakes equals the kinetic energy lost.
$$\\frac{1}{2}mv^2 = Fd$$

> **Important:** In real life the speed (or height) is always **less** than calculated, because
> some energy is converted into heat due to friction / air resistance.
""",

    "energy_power": """
## Power — $P = \\frac{E}{t}$

**Definition:** Power is the energy transferred **per second**. 1 watt = 1 joule per second (1 W = 1 J/s).

$$P = \\frac{E}{t} \\qquad E = Pt \\qquad t = \\frac{E}{P}$$

| Symbol | Quantity | Unit |
|---|---|---|
| P | Power | W (watts) |
| E | Energy transferred (or work done) | J (joules) |
| t | Time | s (seconds) |

**Units:** convert before substituting.
- kW × 1000 → W, MW × 1 000 000 → W (and kJ, MJ → J the same way)
- minutes × 60 → s, hours × 3600 → s

**Exam-style questions — find the energy first.** The E in $P = \\frac{E}{t}$ is whatever energy
is transferred:
- lifting something → gravitational potential energy gained, $E_p = mgh$
- speeding up or braking → kinetic energy gained or lost, $E_k = \\frac{1}{2}mv^2$
  (if it does not start from rest: final $E_k$ − initial $E_k$)
- pulling or pushing with a force → work done, $E_W = Fd$

Then divide that energy by the time.

> **Important:** a real motor's power is **greater** than the value calculated (or it takes longer),
> because some energy is converted into heat and sound by friction.
""",

    "waves_s3": """
## Wave Characteristics (S3)

**A wave** transfers **energy** from one place to another through **oscillations** (vibrations back and forth around a fixed point). The particles are not carried along.

| Type | Oscillations are… | Examples |
|---|---|---|
| Transverse | **perpendicular** to the direction the wave travels | light, water waves, waves on a rope |
| Longitudinal | **parallel** to the direction the wave travels | sound |

| Quantity | Symbol | Meaning | Unit |
|---|---|---|---|
| Wavelength | $\\lambda$ | distance from a point on one wave to the same point on the next | m |
| Amplitude | A | **half** the vertical distance from a crest to a trough | m |
| Frequency | f | number of waves each second | Hz |
| Period | T | time for one complete wave | s |
| Wave speed | v | distance travelled each second | m/s |

**Equations (relationships sheet):**
$$f = \\frac{N}{t} \\qquad T = \\frac{1}{f} \\qquad v = \\frac{d}{t} \\qquad v = f\\lambda$$

**Method:** information → formula → substitution → rearrange and answer with units. For two-step questions find the frequency first.

> **Remember:** the speed of a wave in a material stays the same, so if the frequency goes up the wavelength goes down.
""",

    "waves_s3_diffraction": """
## Diffraction (S3)

**Diffraction** is the **spreading out of waves** as they pass through a **gap** or go round an **obstacle**.

- After diffraction the **wavelength, frequency and speed** stay the **same**; only the shape of the wavefronts changes (they curve).
- The waves diffract **most** when the **gap is about the same size as the wavelength**.
- A **longer wavelength** diffracts **more**: radio waves diffract round hills, light (a tiny wavelength) does not.
- Sound (wavelength about 1 m) diffracts through a doorway, so you can hear round a corner; light cannot be seen round it.

**Equation (relationships sheet):** $$v = f\\lambda$$ — use it to find the wavelength, then compare it with the gap.

> **Remember:** when you draw diffraction, keep the **spacing between the wavefronts the same** as before the gap.
""",

    "waves_s3_echoes": """
## Wave Speed and Reflection — echoes (S3)

When a wave is **reflected** (an echo, sonar) it travels **to** the object **and back**. The distance used in $v = \\frac{d}{t}$ is the **total distance** = **2 × the distance to the object**.

| Finding… | Method |
|---|---|
| **distance to the object** | find the total distance with $d = v \\times t$, then **divide by 2** |
| **speed** or **time** | **double** the distance to the object first, then use $v = \\frac{d}{t}$ |

**Speeds:** sound in air 340 m/s, sound in water 1500 m/s.

> **Remember:** the sound goes there **and** back. A calculated 680 m for an echo is the *total* distance: the object is 340 m away.
""",

    "waves_speed": """
## Wave Speed — $v = f\\lambda$

**Definitions:**
- Wave speed is the distance travelled by a wave per unit of time.
- Frequency is the number of complete waves passing a point per second.
- Wavelength is the distance from one point on a wave to the identical point on the next wave
  (e.g. crest to crest).

**Key equation:**
$$v = f\\lambda$$

| Symbol | Quantity | Unit |
|---|---|---|
| v | Wave speed | m/s |
| f | Frequency | Hz |
| $\\lambda$ | Wavelength | m |

**Rearrangements:**
$$f = \\frac{v}{\\lambda}$$
$$\\lambda = \\frac{v}{f}$$

**Key values:**
- Speed of light (all EM waves): $c = 3 \\times 10^8$ m/s
- Speed of sound in air: $v \\approx 340$ m/s

> **Important:** Convert all units to SI before substituting (nm → m, MHz → Hz, etc.).
""",

    "waves_period": """
## Period and Frequency — $T = \\frac{1}{f}$

**Definitions:**
- Period is the time taken for one complete wave (cycle).
- Frequency is the number of complete waves (cycles) per second.

**Key equation:**
$$T = \\frac{1}{f}$$
$$f = \\frac{1}{T}$$

| Symbol | Quantity | Unit |
|---|---|---|
| T | Period (time for one complete wave) | s |
| f | Frequency (waves per second) | Hz |

**Prefix conversions:**
| Prefix | Symbol | Factor |
|---|---|---|
| kilo | kHz | $\\times 10^3$ |
| mega | MHz | $\\times 10^6$ |
| giga | GHz | $\\times 10^9$ |
| milli | ms | $\\times 10^{-3}$ |
| micro | μs | $\\times 10^{-6}$ |

> **Important:** Period and frequency are reciprocals of each other. Convert to base SI units (Hz, s) before calculating.
""",

    "electricity_current": """
## Electric Current — $I = \\frac{Q}{t}$

**Definition:** Current is the rate of flow of electric charge per unit time (charge passing a
point per second).

**Key equation:**
$$I = \\frac{Q}{t}$$

| Symbol | Quantity | Unit |
|---|---|---|
| I | Current | A (Amperes) |
| Q | Charge | C (Coulombs) |
| t | Time | s (seconds) |

**Rearrangements:**
$$Q = It$$
$$t = \\frac{Q}{I}$$

> **Important:** Convert time to seconds before substituting (minutes $\\times 60$).
""",

    "electricity_power": """
## Electrical Power

**Definition:** Power is the rate at which energy is transferred (the energy transferred per unit
time, per second).

**Three forms of the power equation:**

$$P = VI$$
$$P = \\frac{V^2}{R}$$
$$P = I^2 R$$

| Symbol | Quantity | Unit |
|---|---|---|
| P | Power | W (Watts) |
| V | Voltage (potential difference) | V (Volts) |
| I | Current | A (Amperes) |
| R | Resistance | Ω (Ohms) |

**Useful rearrangements:**

From $P = VI$:
$$V = \\frac{P}{I}$$
$$I = \\frac{P}{V}$$

From $P = \\frac{V^2}{R}$:
$$V = \\sqrt{PR}$$
$$R = \\frac{V^2}{P}$$

From $P = I^2 R$:
$$I = \\sqrt{\\frac{P}{R}}$$
$$R = \\frac{P}{I^2}$$

**Prefix conversions:**

| Prefix | Symbol | Factor |
|---|---|---|
| milli | mW, mV, mA | $\\times 10^{-3}$ |
| kilo | kW, kV, kΩ | $\\times 10^{3}$ |
| mega | MW | $\\times 10^{6}$ |

> **Important:** Convert all values to SI units (W, V, A, Ω) before substituting into equations.
""",

    "electricity_power_energy": """
## Power from Energy — $P = \\frac{E}{t}$

**Definition:** Power is the rate at which energy is transferred — the energy transferred per
unit time (per second).

**Key equation:**
$$P = \\frac{E}{t}$$

| Symbol | Quantity | Unit |
|---|---|---|
| P | Power | W (Watts) |
| E | Energy | J (Joules) |
| t | Time | s (seconds) |

**Rearrangements:**
$$E = Pt$$
$$t = \\frac{E}{P}$$

**Prefix conversions:**

| Prefix | Symbol | Factor |
|---|---|---|
| kilo | kJ, kW | $\\times 10^{3}$ |
| mega | MJ, MW | $\\times 10^{6}$ |

**Time conversions:**
$$1\\ \\text{minute} = 60\\ \\text{s}$$
$$1\\ \\text{hour} = 3600\\ \\text{s}$$

> **Important:** Always convert energy to Joules, time to seconds, and power to Watts before substituting.
""",

    "radiation_doses": """
## Radiation Dose Equations

**Definitions:**
- Absorbed dose is the energy absorbed per unit mass of tissue.
- Equivalent dose is the absorbed dose adjusted for how harmful the type of radiation is (using
  the radiation weighting factor).
- Equivalent dose rate is the equivalent dose received per unit time.

**Absorbed dose:**
$$D = \\frac{E}{m} \\quad \\text{(unit: Gray, Gy = J/kg)}$$

**Equivalent dose:**
$$H = D \\times w_R \\quad \\text{(unit: Sievert, Sv)}$$

**Equivalent dose rate:**
$$\\dot{H} = \\frac{H}{t} \\quad \\text{(unit: Sv/h)}$$

| Symbol | Quantity | Unit |
|---|---|---|
| D | Absorbed dose | Gy (Gray) |
| E | Energy absorbed | J |
| m | Mass of tissue | kg |
| H | Equivalent dose | Sv (Sievert) |
| $w_R$ | Radiation weighting factor | (none) |
| $\\dot{H}$ | Equivalent dose rate | Sv/h |

**Radiation weighting factors:**

| Type of radiation | $w_R$ |
|---|---|
| Alpha particles | 20 |
| Beta particles | 1 |
| Gamma rays | 1 |
| Fast neutrons | 20 |
| Slow neutrons | 3 |
| X-rays | 1 |

> **Important:** Absorbed dose uses Gray (Gy); equivalent dose uses Sievert (Sv). Don't mix them up.
""",

    "radiation_half_life": """
## Half-Life

**Definition:** Half-life is the time taken for the activity (or the number of undecayed nuclei)
of a radioactive source to fall to half of its original value.

**Key relationships:**

Number of half-lives:
$$n = \\frac{t}{T_{1/2}}$$

Activity after $n$ half-lives:
$$A = A_0 \\times \\left(\\frac{1}{2}\\right)^n$$

| Symbol | Quantity | Unit |
|---|---|---|
| $T_{1/2}$ | Half-life | s, min, h, days, years |
| t | Total time elapsed | same as $T_{1/2}$ |
| n | Number of half-lives | (none) |
| $A_0$ | Initial activity | Bq (Becquerels) |
| A | Activity after time t | Bq |

**Activity halving rule:**
- Each half-life → divide activity by 2
- Going backwards in time → multiply activity by 2

> **Important:** Activity is measured in Becquerels (Bq). The half-life is the time for activity to halve — not fall to zero.
""",

    "gas_laws": """
## Gas Laws

**Definitions:**
- Pressure is the force exerted per unit area.
- Volume is the amount of space a gas occupies.
- Temperature (in Kelvin) is a measure of the average kinetic energy of the gas particles.

**Boyle's Law** (constant temperature):
$$P_1 V_1 = P_2 V_2$$

**Charles's Law** (constant pressure):
$$\\frac{V_1}{T_1} = \\frac{V_2}{T_2}$$

**Gay-Lussac's Law** (constant volume):
$$\\frac{P_1}{T_1} = \\frac{P_2}{T_2}$$

| Symbol | Quantity | Unit |
|---|---|---|
| P | Pressure | Pa or kPa |
| V | Volume | m³, cm³, mL, L (consistent units) |
| T | Temperature | **K (Kelvin)** |

**Temperature conversion:**
$$T(K) = T(°C) + 273$$

> **Important:** Temperature MUST be in Kelvin for Charles's and Gay-Lussac's laws. Adding 273, not subtracting.
""",

    "pressure": """
## Pressure — $P = \\frac{F}{A}$

**Definition:** Pressure is the force exerted per unit area.

**Key equations:**
$$P = \\frac{F}{A}$$
$$W = mg$$

| Symbol | Quantity | Unit |
|---|---|---|
| P | Pressure | Pa (Pascals) |
| F | Force (weight) | N (Newtons) |
| A | Area | m² |
| W | Weight | N |
| m | Mass | kg |
| g | Gravitational field strength | 9.8 N/kg |

**Rearrangements:**
$$F = PA$$
$$A = \\frac{F}{P}$$

> **Important:** The force exerted by a stationary object on the ground equals its weight ($W = mg$). Total contact area = number of tyres × area per tyre.
""",

    "heat_shc": """
## Specific Heat Capacity & Latent Heat

**Definitions:**
- Specific heat capacity is the energy needed to raise the temperature of 1 kg of a substance by
  1°C.
- Specific latent heat is the energy needed to change the state of 1 kg of a substance without
  changing its temperature.

**Specific heat capacity (temperature change):**
$$E_H = mc\\Delta T$$

**Latent heat (change of state):**
$$E_H = mL$$

| Symbol | Quantity | Unit |
|---|---|---|
| $E_H$ | Energy transferred | J |
| m | Mass | kg |
| c | Specific heat capacity | J/kg°C |
| $\\Delta T$ | Temperature change | °C |
| L | Specific latent heat | J/kg |

**Key values for water:**
- $c = 4200$ J/kg°C (specific heat capacity)
- $L_{fusion} = 334\\,000$ J/kg (melting/freezing)
- $L_{vaporisation} = 2\\,260\\,000$ J/kg (boiling/condensing)

> **Important:** $\\Delta T = T_2 - T_1$ (the change, not the final temperature). Convert grams to kg. During a change of state, temperature stays constant.
""",

    "displacement_1d": """
## Distance and Displacement — 1D

**Definitions:**
- Distance is the total length of the path travelled — a *scalar*, so direction doesn't matter.
- Displacement is how far and in what direction an object ends up from its starting point — a
  *vector*.

**Distance:** just add up the magnitude of every leg of the journey.

**Displacement (along a single straight line):**
- Pick one direction as positive (e.g. north or east) and the opposite direction as negative.
- Add the signed values — legs in opposite directions partly cancel out.
- Give the answer as a size **and** a direction (e.g. 4 km west), not a negative number.

> **Important:** Distance can never be smaller than the size of the displacement. They are only
> equal when the object never changes direction.
""",

    "vectors": """
## Displacement — 2D (Resultant & Bearing)

**Definitions:**
- Distance is the total length of the path travelled — a *scalar*, so direction doesn't matter.
- Displacement is how far and in what direction an object ends up from its starting point — a
  *vector*.

**Draw a vector diagram first (tip to tail):**
1. Draw the **north/south** vector first, starting from the start point.
2. Draw the **east/west** vector starting from the tip of the first one.
3. The **resultant** joins the start point to the tip of the last vector.
4. Label **θ**, the angle between the north/south vector and the resultant.

For more than two legs, first add up all the north/south legs (ΣN) and all the east/west legs
(ΣE), then draw ΣN first and ΣE from its tip.

**Magnitude of resultant** (Pythagoras):
$$R = \\sqrt{(\\text{N/S})^2 + (\\text{E/W})^2}$$

**Angle from the north/south line:**
$$\\theta = \\tan^{-1}\\left(\\frac{\\text{E/W}}{\\text{N/S}}\\right)$$

**Turning θ into a bearing** (bearings are measured clockwise from North, 000° to 360°):

| Resultant points | Bearing |
|---|---|
| North and east | $\\theta$ |
| South and east | $180° - \\theta$ |
| South and west | $180° + \\theta$ |
| North and west | $360° - \\theta$ |

> **Important:** Don't just add or subtract perpendicular vectors — use Pythagoras.
""",

    "vectors_scalars": """
## Vectors and Scalars

**Definitions:**
- A **scalar** quantity has magnitude (size) only.
- A **vector** quantity has both magnitude **and direction**.

| Scalar quantities | Vector quantities |
|---|---|
| Distance | Displacement |
| Speed | Velocity |
| Mass | Force |
| Energy (kinetic, potential, etc.) | Weight |
| Work done | Acceleration |

> **Important:** Similar-sounding quantities can be different types — distance (scalar) vs
> displacement (vector), speed (scalar) vs velocity (vector). Weight is a force, so it is always
> a vector.
""",

    "projectiles": """
## Projectile Motion

**Definition:** A projectile is an object given an initial velocity and then left to move under
gravity alone — it has **independent** horizontal and vertical motion.

**Horizontal** (constant velocity):
$$s_H = v_H \\times t$$

**Vertical** (acceleration due to gravity, $g = 9.8$ m/s²):

Velocity at time $t$: $\\quad v_v = gt$ (initial vertical velocity = 0)

Height fallen: $\\quad s = \\frac{1}{2}gt^2$

| Symbol | Quantity | Unit |
|---|---|---|
| $v_H$ | Horizontal velocity | m/s |
| $t$ | Time of flight | s |
| $s_H$ | Horizontal range | m |
| $v_v$ | Vertical velocity | m/s |
| s | Height fallen | m |
| g | Gravitational acceleration | 9.8 m/s² |

> **Important:** Horizontal speed stays constant throughout. Vertical speed starts at 0 and increases. Use area under v-t graph (triangle) for height: $s = \\frac{1}{2} \\times t \\times v_v$.
""",

    "dynamics_definitions": """
## Dynamics Definitions

**Motion**

| Term | Definition |
|---|---|
| Scalar quantity | A quantity that has magnitude (size) only. |
| Vector quantity | A quantity that has both magnitude (size) and direction. |
| Distance | The total length of the path travelled. |
| Displacement | The straight-line length from the start point to the finish point, in a stated direction. |
| Speed | The distance travelled per unit time. |
| Velocity | The displacement per unit time. |
| Acceleration | The change in velocity per unit time. |
| Average speed | The total distance travelled divided by the total time taken. |
| Instantaneous speed | The speed at a particular moment, measured over a very short time. |

**Forces**

| Term | Definition |
|---|---|
| Mass | The amount of matter in an object. |
| Weight | The force of gravity acting on an object. |
| Gravitational field strength | The weight per unit mass. |
| The newton | The force that gives a mass of 1 kg an acceleration of 1 m/s². |
| Unbalanced (resultant) force | The single force that has the same effect as all the forces acting on an object combined. |
| Balanced forces | Forces that are equal in size and opposite in direction, so the resultant force is zero. |
| Friction | A force that opposes the motion of an object. |
| Newton's first law | An object will remain at rest, or continue to move at a constant velocity, unless acted on by an unbalanced force. |
| Newton's second law | The acceleration of an object is directly proportional to the unbalanced force acting on it and inversely proportional to its mass (F = ma). |
| Terminal velocity | The constant velocity reached by a falling object when the air resistance acting on it is equal in size to its weight. |

**Energy**

| Term | Definition |
|---|---|
| Work done | The energy transferred when a force moves an object through a distance. |
| Kinetic energy | The energy an object has because it is moving. |
| Gravitational potential energy | The energy an object has because of its height above a surface. |
| Conservation of energy | Energy cannot be created or destroyed, only changed from one form to another. |

**Projectiles**

| Term | Definition |
|---|---|
| Projectile | An object that is given a horizontal velocity and then moves under the influence of gravity only. |
""",
}


_DISPLAY_MATH = re.compile(r"\$\$(.+?)\$\$", re.S)

# Separators that join two equations on one line: \qquad, "\Rightarrow" /
# "\implies" chains, and ", \quad". A lone \quad (e.g. before a unit label) is
# left alone.
_EQUATION_SEPARATOR = re.compile(
    r"\s*(?:,\s*)?(?:\\quad|\\;)?\s*\\(?:Rightarrow|implies)\s*(?:\\quad|\\;)?\s*"
    r"|\s*,?\s*(?:\\qquad\s*)+"
    r"|\s*,\s*\\quad\s*"
)


def split_equations(body):
    """Split one display-math body into separate equations at top-level
    separators (never inside {...}, so \text{...} labels stay intact)."""
    parts, last = [], 0
    for m in _EQUATION_SEPARATOR.finditer(body):
        prefix = body[:m.start()]
        if prefix.count("{") - prefix.count("\\{") != prefix.count("}") - prefix.count("\\}"):
            continue
        parts.append(body[last:m.start()])
        last = m.end()
    parts.append(body[last:])
    return [p.strip() for p in parts if p.strip()]


def format_math(md):
    """Put every $$...$$ equation on its own fenced lines — one equation per
    line — so st.markdown renders each as a centred display equation rather
    than inline beside the preceding label or run together with the next.
    Used for notes and worked examples."""
    md = _DISPLAY_MATH.sub(lambda m: "$$" + " ".join(m.group(1).split()) + "$$", md)
    out = []
    for line in md.split("\n"):
        if "$$" not in line:
            out.append(line)
            continue
        prefix = "> " if line.lstrip().startswith(">") else ""
        content = line.lstrip()[1:] if prefix else line
        for seg in re.split(r"(\$\$.+?\$\$)", content):
            if seg.startswith("$$") and seg.endswith("$$") and len(seg) > 4:
                for eq in split_equations(seg[2:-2]):
                    out += [prefix + "$$", prefix + eq, prefix + "$$"]
            elif seg.strip():
                out.append(prefix + seg.strip())
    return "\n".join(out)
