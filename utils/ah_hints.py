"""Hints for Advanced Higher practice questions.

Every drill question and exam-style part gets one hint, shown above any step-by-step checks. A hint points
to the relationship or principle to use and the usual trap, without giving the answer. Rules are per topic
and matched against the question text, first match wins; the last rule in each list is the topic's fallback.
"""
import functools
import re

_KIN, _ANG, _CEN = "Kinematic Relationships", "Angular Motion", "Centripetal Force"
_ROT, _GRAV, _GR, _STAR = "Rotational Dynamics", "Gravitation", "General Relativity", "Stellar Physics"
_QU, _SP, _SHM = "Introduction to Quantum Theory", "Particles from Space", "Simple Harmonic Motion"
_WAVE, _INT, _POL = "Waves", "Interference", "Polarisation"

# ── Calculations ─────────────────────────────────────────────────────────────
_CALC = {
    _KIN: [
        (r"calculate the velocity of the object", r"$v = \dfrac{ds}{dt}$. Differentiate the displacement, then substitute the time."),
        (r"calculate the velocity of the vehicle", r"Integrate $a$ with respect to $t$. The constant of integration is the velocity at $t = 0$."),
        (r"area under|between t =", r"Integrate $v$ between the two times, then subtract the value at the lower limit from the value at the upper limit."),
        (r"acceleration a, .*displacement", r"$a$ changes with time, so integrate twice. Find each constant of integration from the values at $t = 0$."),
        (r"acceleration a, .*velocity|a = [\d.]+t.*velocity", r"Integrate $a$ with respect to $t$. The constant of integration is the velocity at $t = 0$."),
        (r"gradient|acceleration", r"$a = \dfrac{dv}{dt} = \dfrac{d^2s}{dt^2}$. Differentiate first, then substitute the time."),
        (r"distance|displacement", r"Is the acceleration constant? If not, use calculus: $s = \int v\,dt$."),
        (r"uniformly from rest", r"The acceleration is constant, so the average speed is half the final speed."),
        (r"velocity|speed", r"$v = \dfrac{ds}{dt}$ from a displacement, or $v = \int a\,dt$ from an acceleration (remember the constant)."),
        (r".", r"$v = \dfrac{ds}{dt}$ and $a = \dfrac{dv}{dt}$. The equations of motion need constant acceleration."),
    ],
    _ANG: [
        (r"period of the orbit", r"One orbit is a circumference $2\pi r$ at speed $v$."),
        (r"revolutions per minute|in rad s", r"$\omega = 2\pi f$, where $f$ is the number of revolutions each second."),
        (r"one complete rotation", r"$\omega = \dfrac{2\pi}{T}$."),
        (r"through an angle of", r"$s = r\theta$, with $\theta$ in radians ($360^\circ = 2\pi$ rad)."),
        (r"revolutions", r"Find the angular displacement in radians first, then divide by $2\pi$."),
        (r"tangential acceleration", r"$a_t = r\alpha$. You may need $\alpha$ from $\omega = \omega_o + \alpha t$."),
        (r"tangential speed", r"$v = r\omega$."),
        (r"angular acceleration", r"$\omega = \omega_o + \alpha t$. Use the change in angular velocity."),
        (r"angular displacement|angle turned", r"$\theta = \omega_o t + \frac{1}{2}\alpha t^2$. What is $\omega_o$?"),
        (r"final angular velocity|turns through", r"No time is given, so use $\omega^2 = \omega_o^2 + 2\alpha\theta$."),
        (r"angular velocity", r"Link it to what you know: $\omega = \omega_o + \alpha t$ or $v = r\omega$."),
        (r".", r"List $\omega_o$, $\omega$, $\alpha$, $\theta$ and $t$, then choose the relationship containing the one you want."),
    ],
    _CEN: [
        (r"stays in the bucket|string to stay taut|stays in contact", r"At the minimum (or maximum) speed at the top, the weight alone is the central force."),
        (r"tension in the string there", r"Draw the forces. Weight and tension together give $\dfrac{mv^2}{r}$ towards the centre: which way does each act here?"),
        (r"tension in the string", r"The vertical component of the tension balances the weight."),
        (r"horizontal circle.*central force|calculate the central force on the object", r"Resolve the tension: one component balances the weight, the other is the central force."),
        (r"radial acceleration", r"$a_r = \dfrac{v^2}{r} = r\omega^2$."),
        (r"angular velocity", r"$F = mr\omega^2$. Remember the square root."),
        (r"speed of the mass", r"$F = \dfrac{mv^2}{r}$, rearranged for $v$. Remember the square root."),
        (r".", r"$F = \dfrac{mv^2}{r} = mr\omega^2$: use whichever matches the data given."),
    ],
    _ROT: [
        (r"total moment of inertia", r"Add the parts: the disc ($\frac{1}{2}mr^2$) plus $mr^2$ for every small object."),
        (r"moment of inertia of a (solid disc|solid sphere|uniform rod)|uniform disc|rod rotating", r"Pick the shape and axis from the moment of inertia table on the relationships sheet."),
        (r"use conservation of energy|moment of inertia of the flywheel", r"Potential energy lost = translational $E_k$ of the mass + rotational $E_k$ of the flywheel."),
        (r"moment of inertia of the ring", r"Angular momentum is conserved. Find the total moment of inertia afterwards, then subtract the turntable's."),
        (r"moment of inertia of the turntable|unbalanced torque of", r"$\tau = I\alpha$."),
        (r"rolls without slipping", r"$mgh = \frac{1}{2}mv^2 + \frac{1}{2}I\omega^2$, with $\omega = \dfrac{v}{r}$."),
        (r"falls .*pulley|angular velocity of the pulley", r"$mgh = \frac{1}{2}mv^2 + \frac{1}{2}I\omega^2$, with $v = r\omega$."),
        (r"loss of rotational kinetic energy", r"Work out $\frac{1}{2}I\omega^2$ before and after, then subtract."),
        (r"rotational kinetic energy", r"$E_k = \frac{1}{2}I\omega^2$."),
        (r"frictional torque\.$|calculate the frictional torque", r"Unbalanced torque $= I\alpha$ = applied torque − frictional torque."),
        (r"time taken", r"Find the unbalanced torque, then $\alpha$ from $\tau = I\alpha$, then use $\omega = \omega_o + \alpha t$."),
        (r"angular acceleration", r"$\tau = Fr$, take away any frictional torque, then $\tau = I\alpha$."),
        (r"about the pivot", r"$L = mvr$, where $r$ is the perpendicular distance from the pivot."),
        (r"angular momentum of|calculate the angular momentum\.", r"$L = I\omega$."),
        (r"clay|child|steps|skater|disc|pike|together|afterwards|new angular velocity", r"No external torque acts: total $I\omega$ before = total $I\omega$ after. A point mass adds $mr^2$."),
        (r".", r"$\tau = Fr$, $\tau = I\alpha$, $L = I\omega$ and $E_k = \frac{1}{2}I\omega^2$: which links your data?"),
    ],
    _GRAV: [
        (r"change in .*potential energy|increase in its gravitational potential energy", r"Find $E_P = -\dfrac{GMm}{r}$ at each distance, then final − initial. $mgh$ will not do."),
        (r"gravitational potential energy", r"$E_P = -\dfrac{GMm}{r}$. Keep the minus sign."),
        (r"gravitational potential", r"$V = -\dfrac{GM}{r}$. Keep the minus sign; $r$ is from the centre."),
        (r"field strength", r"Field strength is force per unit mass: $\dfrac{F}{m}$ with $F = \dfrac{GMm}{r^2}$."),
        (r"escape velocity.*mass of the planet", r"Rearrange $v_{esc} = \sqrt{\dfrac{2GM}{r}}$: square both sides first."),
        (r"escape velocity", r"$v_{esc} = \sqrt{\dfrac{2GM}{r}}$."),
        (r"period", r"Gravity provides the central force: $\dfrac{GMm}{r^2} = mr\left(\dfrac{2\pi}{T}\right)^2$. $r$ is from the centre."),
        (r"mass of the planet", r"$\dfrac{GMm}{r^2} = mr\left(\dfrac{2\pi}{T}\right)^2$, with the period in seconds."),
        (r"radius of the orbit", r"$\dfrac{GMm}{r^2} = mr\left(\dfrac{2\pi}{T}\right)^2$, with $T$ in seconds. You will need a cube root."),
        (r"speed", r"$\dfrac{GMm}{r^2} = \dfrac{mv^2}{r}$. $r$ is from the centre: $r = R + h$."),
        (r".", r"$F = \dfrac{GMm}{r^2}$, with $r$ measured between centres."),
    ],
    _GR: [
        (r"calculate its mass", r"Rearrange $r_{Schwarzschild} = \dfrac{2GM}{c^2}$ for $M$."),
        (r".", r"$r_{Schwarzschild} = \dfrac{2GM}{c^2}$, with $M$ in kilograms (one solar mass is on the data sheet)."),
    ],
    _STAR: [
        (r"power radiated|power per unit area", r"$\dfrac{P}{A} = \sigma T^4$."),
        (r"astronomical units", r"$1\ \text{AU} = 1.5 \times 10^{11}$ m."),
        (r"surface temperature\.?$|calculate its surface temperature", r"Rearrange $L = 4\pi r^2\sigma T^4$ for $T^4$, then take the fourth root."),
        (r"distance to the star", r"$b = \dfrac{L}{4\pi d^2}$ gives $d$ in metres. One light-year is $c \times$ one year in seconds."),
        (r"apparent brightness", r"$b = \dfrac{L}{4\pi d^2}$, with $d$ in metres."),
        (r"calculate its radius|radius of the star", r"$L = 4\pi r^2\sigma T^4$ (or $L = 4\pi r^2 \times \dfrac{P}{A}$). Remember the square root."),
        (r"calculate its luminosity.*|luminosity", r"Which data do you have? $L = 4\pi r^2\sigma T^4$, or $b = \dfrac{L}{4\pi d^2}$."),
        (r".", r"$b = \dfrac{L}{4\pi d^2}$ and $L = 4\pi r^2\sigma T^4$: $d$ is the distance to the star, $r$ its radius."),
    ],
    _QU: [
        (r"uncertainty in its momentum|uncertainty in .*momentum", r"$\Delta x\,\Delta p_x \geq \dfrac{h}{4\pi}$."),
        (r"uncertainty in its velocity", r"Find $\Delta p$ from $\Delta x\,\Delta p_x \geq \dfrac{h}{4\pi}$, then $\Delta p = m\Delta v$."),
        (r"uncertainty in its energy", r"$\Delta E\,\Delta t \geq \dfrac{h}{4\pi}$, taking the lifetime as $\Delta t$."),
        (r"lifetime of the state", r"$\Delta E\,\Delta t \geq \dfrac{h}{4\pi}$, rearranged for $\Delta t$."),
        (r"momentum of (a|one) photon", r"$\lambda = \dfrac{h}{p}$, with $\lambda$ in metres."),
        (r"de broglie wavelength of|wavelength of the electron$|de broglie wavelength of the electron", r"$\lambda = \dfrac{h}{p}$ with $p = mv$."),
        (r"de broglie wavelength .*calculate its speed", r"Find $p$ from $\lambda = \dfrac{h}{p}$, then divide by the mass."),
        (r"angular momentum", r"$mvr = \dfrac{nh}{2\pi}$: the right-hand side is the angular momentum."),
        (r"energy of the photon", r"$E = hf$, with $f$ from $v = f\lambda$. Convert nm to m."),
        (r"orbit", r"Bohr model: $mvr = \dfrac{nh}{2\pi}$."),
        (r"energy of .*photon|energy of one photon", r"$E = hf$, with $f$ from $v = f\lambda$. Convert nm to m."),
        (r"calculate its frequency", r"$E = hf$."),
        (r"calculate its wavelength", r"$E = hf$ gives the frequency, then $v = f\lambda$."),
        (r".", r"$E = hf$, $\lambda = \dfrac{h}{p}$, $mvr = \dfrac{nh}{2\pi}$: which matches your data?"),
    ],
    _SP: [
        (r"pitch|along the field in one revolution", r"Time for one revolution comes from the perpendicular motion; distance along the field uses $v\cos\theta$ for that time."),
        (r"perpendicular to the field", r"Resolve the velocity: which component uses $\sin\theta$?"),
        (r"radius of the helix|radius of the helical", r"Only $v\sin\theta$ causes the circle: $qvB = \dfrac{mv^2}{r}$ with that component."),
        (r"force on (it|the)", r"$F = qvB$, using the component of $v$ perpendicular to the field."),
        (r"radius of its path|radius of the circle", r"The magnetic force is the central force: $qvB = \dfrac{mv^2}{r}$."),
        (r"calculate the magnetic induction", r"$qvB = \dfrac{mv^2}{r}$. Check the particle's charge on the data sheet."),
        (r".", r"The magnetic force is the central force: $qvB = \dfrac{mv^2}{r}$."),
    ],
    _SHM: [
        (r"displacement is zero at t = 0", r"$y = A\sin\omega t$ with $\omega = 2\pi f$. Put your calculator in radians."),
        (r"calculate the frequency", r"$a_{max} = \omega^2 A$ gives $\omega$, then $\omega = 2\pi f$."),
        (r"calculate the period of", r"$\omega = \dfrac{2\pi}{T}$. For a spring, $\omega^2 = \dfrac{k}{m}$."),
        (r"calculate the period\.", r"Find $\omega$ from $\omega^2 = \dfrac{k}{m}$, then use $\omega = \dfrac{2\pi}{T}$."),
        (r"maximum acceleration|its acceleration when", r"$a = -\omega^2 y$. At the maximum, $y = A$."),
        (r"calculate the frequency", r"$a_{max} = \omega^2 A$ gives $\omega$, then $\omega = 2\pi f$."),
        (r"maximum speed", r"$v = \pm\omega\sqrt{A^2 - y^2}$ is greatest when $y = 0$."),
        (r"speed", r"$v = \pm\omega\sqrt{A^2 - y^2}$. Square each term before subtracting."),
        (r"maximum kinetic|maximum potential", r"The maximum energy is $\frac{1}{2}m\omega^2A^2$."),
        (r"kinetic energy", r"$E_k = \frac{1}{2}m\omega^2(A^2 - y^2)$."),
        (r"potential energy", r"$E_P = \frac{1}{2}m\omega^2y^2$."),
        (r"restoring force", r"$F = -ky$."),
        (r"calculate the spring constant", r"$ma = -ky$ and $a = -\omega^2y$ give $k = m\omega^2$."),
        (r"period", r"$\omega = \dfrac{2\pi}{T}$. For a spring, $\omega^2 = \dfrac{k}{m}$."),
        (r"angular frequency", r"For a spring $\omega^2 = \dfrac{k}{m}$; otherwise $\omega = 2\pi f = \dfrac{2\pi}{T}$."),
        (r".", r"Find $\omega$ first: most SHM relationships need it."),
    ],
    _WAVE: [
        (r"node spacings|neighbouring nodes|melted spots", r"Neighbouring nodes (or antinodes) are half a wavelength apart."),
        (r"loops", r"Each loop is half a wavelength. More loops at the same speed means a higher frequency."),
        (r"phase difference of .*smallest distance", r"Rearrange $\phi = \dfrac{2\pi x}{\lambda}$ for $x$."),
        (r"phase difference", r"$\phi = \dfrac{2\pi x}{\lambda}$, in radians. You may need $v = f\lambda$ first."),
        (r"frequency of the wave", r"Compare with $y = A\sin 2\pi\left(ft - \dfrac{x}{\lambda}\right)$. Is the $2\pi$ inside or outside the bracket?"),
        (r"wavelength of the wave", r"Compare the term with $x$ in $y = A\sin 2\pi\left(ft - \dfrac{x}{\lambda}\right)$."),
        (r"speed of the wave", r"Read $f$ and $\lambda$ from the equation, then $v = f\lambda$."),
        (r"maximum speed", r"Each particle moves with SHM: $v_{max} = \omega A$ with $\omega = 2\pi f$."),
        (r"energy|amplitude", r"$E = kA^2$, so $\dfrac{E_1}{A_1^2} = \dfrac{E_2}{A_2^2}$."),
        (r".", r"$v = f\lambda$ links the speed, frequency and wavelength."),
    ],
    _INT: [
        (r"introduces", r"Compare the optical path through the sheet with the same distance in air."),
        (r"between the ray reflected", r"The second ray crosses the coating twice, and $opd = n \times gpd$."),
        (r"optical path", r"$opd = n \times gpd$."),
        (r"soap film", r"Check the phase change at each surface before choosing $m\lambda$ or $(m+\frac{1}{2})\lambda$. $opd = 2nt$."),
        (r"refractive index of the coating|thickness of (the )?coating|wavelength for which|coating that makes", r"$d = \dfrac{\lambda}{4n}$, using the refractive index of the coating."),
        (r"wedge|slides|hair|wire|foil", r"$\Delta x = \dfrac{\lambda l}{2d}$. Find one fringe separation first if several were measured."),
        (r"slit|maxima|bright fringes|fringes", r"$\Delta x = \dfrac{\lambda D}{d}$: $D$ is slits to screen, $d$ is slit separation."),
        (r".", r"Decide whether this is division of amplitude or of wavefront, then pick the relationship."),
    ],
    _POL: [
        (r"angle of refraction", r"At Brewster's angle the reflected and refracted rays are at $90^\circ$."),
        (r"between the incident .*calculate the refractive index", r"The angle of incidence equals the angle of reflection, so halve the angle given."),
        (r"between the incident ray and the reflected", r"Both rays make the same angle with the normal."),
        (r".", r"$n = \tan i_P$. Check your calculator is in degrees."),
    ],
}

# ── State / explain (multiple choice) ────────────────────────────────────────
_CHOICE = {
    _KIN: [(r".", "Ask whether the acceleration is constant, and what a gradient or an area represents on this graph.")],
    _ANG: [(r".", "Say which angular quantity stays the same, then give the relationship linking it to the one asked about.")],
    _CEN: [
        (r"breaks|water|leave", "Is there still a force towards the centre? Think about the velocity at that instant."),
        (r"why is the car accelerating", "Velocity has a direction as well as a size."),
        (r"forces act", "Name only real forces from named objects. The central force is not an extra one."),
        (r".", "Identify which real force provides the central force, and compare it with the force needed ($mr\\omega^2$)."),
    ],
    _ROT: [
        (r"principle of conservation", "A full statement compares before with after and includes a condition."),
        (r".", "Think about $\\tau = I\\alpha$ or $L = I\\omega$: what is constant, and what happens to the distribution of mass about the axis?"),
    ],
    _GRAV: [
        (r"meant by", "A definition of potential needs three things: work done, how much mass, and from where to where."),
        (r"escape", "Where does an object end up if it only just has escape velocity?"),
        (r".", "Think about $-\\dfrac{GMm}{r}$ and $\\sqrt{\\dfrac{GM}{r}}$ and which quantities actually appear in them."),
    ],
    _GR: [
        (r"clock", "Use the equivalence principle: which clock is effectively lower, or in a stronger gravitational field?"),
        (r"world line", "On a spacetime diagram the gradient of a world line is linked to velocity."),
        (r".", "Think about the equivalence principle, curved spacetime and what happens at the event horizon."),
    ],
    _STAR: [
        (r"hertzsprung|diagram", "Luminosity increases upwards; surface temperature decreases to the right."),
        (r"proton–proton", "The chain starts with the simplest nuclei and builds up towards helium in stages."),
        (r"assumption", "What must be true of the star for $L = 4\\pi r^2\\sigma T^4$ to apply?"),
        (r".", "Think about the balance between thermal pressure and gravity, and how mass affects what happens."),
    ],
    _QU: [
        (r"evidence", "Wave behaviour shows as diffraction or interference; particle behaviour as energy arriving in packets."),
        (r".", "Ask what classical physics would predict, and what quantum theory says instead."),
    ],
    _SP: [
        (r"weaker", "Which relationship links the radius with the magnetic induction? Say what stays constant."),
        (r"helical|path", "Treat the velocity as two components, defined relative to the field."),
        (r".", "Think about where the particles come from, what they are made of and what a magnetic field does to a moving charge."),
    ],
    _SHM: [
        (r"stiffer", "For a mass on a spring, which relationship links $\\omega$ with $k$ and $m$?"),
        (r"damping", "Does it oscillate? How quickly does it return to rest compared with the quickest possible?"),
        (r".", "Go back to the definition: how are the force and acceleration related to the displacement, in size and direction?"),
    ],
    _WAVE: [(r".", "Think about superposition, nodes and antinodes, and what each term in the wave equation means.")],
    _INT: [
        (r"phase change", "Compare the densities of the media on each side of the boundary."),
        (r"uncertainty|ten fringes|advantage", "Which uncertainty changes when the measured length is bigger?"),
        (r".", "Use the ideas of coherence, phase and path difference; for 'what happens' questions, use the relationship and say what stays constant."),
    ],
    _POL: [
        (r"meant by", "What oscillates, and in what is it confined?"),
        (r"sound", "Which kind of wave, transverse or longitudinal, can be polarised?"),
        (r"glare|sunglasses", "How is light reflected from a surface affected, and what can a polaroid do with it?"),
        (r".", "What would an analyser show as it is rotated? Is the change sudden or gradual?"),
    ],
}


def _hint_text(question):
    table = _CHOICE if question.metadata.get("type") == "classification" else _CALC
    text = question.question_text.lower()
    if table is _CALC:
        # exam-style parts are often short, so the scenario's opening gives them context
        context = question.metadata.get("scenario_context", "").lower()
    else:
        context = ""
    rules = table.get(question.question_type)
    if not rules:
        return None
    for pattern, hint in rules[:-1]:
        if re.search(pattern, text):
            return hint
    for pattern, hint in rules[:-1]:
        if context and re.search(pattern, text + " " + context):
            return hint
    return rules[-1][1]


def add_hint(question):
    """Puts a hint at the top of the question's scaffold (once)."""
    if any(step.get("hint") for step in question.scaffold):
        return
    hint = _hint_text(question)
    if hint:
        question.scaffold = [{"prompt": hint, "answer": None, "unit": "", "instruction": True,
                              "hint": True, "svg": ""}] + list(question.scaffold)


def with_hints(fn):
    @functools.wraps(fn)
    def generate(*args, **kwargs):
        q = fn(*args, **kwargs)
        for part in (q.parts if q.is_scenario else [q]):
            add_hint(part)
        return q
    return generate
