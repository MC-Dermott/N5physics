from utils.definitions import make_definition_generators

# Definitions for the S3 (BGE) Waves unit. See utils/definitions.py for the entry format.


def _d(group, definition, confusables=(), traps=()):
    return {"group": group, "definition": definition, "confusables": list(confusables), "traps": list(traps)}


DEFINITIONS = {
    "wave": _d("Waves", "A way of transferring energy from one place to another without transferring matter."),
    "transverse wave": _d("Types of wave", "A wave in which the oscillations are perpendicular to the direction of travel of the wave.",
                          ["longitudinal wave"]),
    "longitudinal wave": _d("Types of wave", "A wave in which the oscillations are parallel to the direction of travel of the wave.",
                            ["transverse wave"]),
    "frequency": _d("Describing waves", "The number of waves passing a point per second, measured in hertz (Hz).", ["period"],
                    [("The time taken for one wave to pass a point.", "That is the **period**; frequency is waves per second.")]),
    "period": _d("Describing waves", "The time taken for one complete wave to pass a point.", ["frequency"]),
    "wavelength": _d("Describing waves", "The distance between one crest and the next crest.", ["amplitude"],
                     [("The distance between a crest and a trough.", "That is only **half** a wavelength.")]),
    "amplitude": _d("Describing waves", "The height of a wave from its rest position to a crest (or trough).", ["wavelength"],
                    [("The height from a trough to a crest.", "That is **twice** the amplitude.")]),
    "wave speed": _d("Describing waves", "The distance travelled by a wave per second.", ["frequency"]),
    "oscillation": _d("Waves", "A vibration back and forth around a fixed point."),
    "hertz (Hz)": _d("Describing waves", "The unit of frequency: one wave per second.", ["frequency"]),
    "diffraction": _d("Describing waves", "The spreading out of waves as they pass through a gap or round an obstacle.", ["refraction"],
                      [("The bending of waves as they enter a different material.", "That is **refraction**; diffraction is the spreading out of waves at a gap or obstacle.")]),
    "echo": _d("Describing waves", "A wave that has been reflected from a surface and returns to its source.", ["diffraction"]),
    "reflection": _d("Describing waves", "The bouncing of a wave off a surface.", ["diffraction"],
                     [("The bending of waves as they enter a different material.", "That is **refraction**; reflection is the bouncing of waves off a surface.")]),
    "crest": _d("Parts of a wave", "The highest point of a transverse wave.", ["trough"]),
    "trough": _d("Parts of a wave", "The lowest point of a transverse wave.", ["crest"]),
}
STATEMENTS = [
    ("echo", "The total distance travelled by a sound that makes an echo is twice the distance to the reflecting surface.", True, "The sound goes there and comes back."),
    ("echo", "The total distance travelled by a sound that makes an echo is equal to the distance to the reflecting surface.", False, "The sound goes there **and back**, so the total distance is **double**."),
    ("echo2", "To find the distance to a cliff from an echo, work out v × t and then divide by 2.", True, "v × t is the distance there and back."),
    ("echo2", "To find the distance to a cliff from an echo, work out v × t and then multiply by 2.", False, "v × t is already the total there and back: divide by 2."),
    ("diff", "Diffraction is the spreading out of waves as they pass through a gap or round an obstacle.", True, "Waves spread out into the space behind the gap or obstacle."),
    ("diff", "Diffraction is the bending of waves as they enter a different material.", False, "That is **refraction**."),
    ("diffwl", "A longer wavelength diffracts more than a shorter wavelength.", True, "Radio waves diffract round hills more than microwaves."),
    ("diffwl", "A shorter wavelength diffracts more than a longer wavelength.", False, "A **longer** wavelength diffracts more."),
    ("diffgap", "Waves diffract most when the gap is about the same size as the wavelength.", True, "A much wider gap gives very little diffraction."),
    ("diffsame", "The wavelength of a wave does not change when it diffracts.", True, "Only the shape of the wavefronts changes."),
    ("diffsame", "The wavelength of a wave gets shorter when it diffracts.", False, "The wavelength stays the same."),
    ("energy", "Waves transfer energy without transferring matter.", True, "That is what a wave does."),
    ("sound", "Sound is a longitudinal wave.", True, "The air particles oscillate parallel to the direction of travel of the wave."),
    ("sound", "Sound is a transverse wave.", False, "Sound is **longitudinal**."),
    ("light", "Light is a transverse wave.", True, "All electromagnetic waves are transverse."),
    ("freq", "Frequency is the number of waves per second.", True, "Measured in Hz."),
    ("freq", "Frequency is measured in metres.", False, "Frequency is in hertz; **wavelength** is in metres."),
    ("amp", "The amplitude is measured from the rest position to a crest.", True, "Not crest to trough."),
    ("amp", "The amplitude is the distance from a crest to a trough.", False, "That is twice the amplitude."),
    ("speed", "Wave speed = frequency × wavelength.", True, "v = fλ."),
    ("period", "The period is the time for one wave to pass a point.", True, "T = 1 ÷ f."),
    ("period", "The period of a wave is measured in hertz.", False, "Period is in seconds; **frequency** is in hertz."),
    ("cork", "A cork floating on the sea moves up and down as waves pass but is not carried along, because waves transfer energy, not matter.", True, "The cork oscillates around a fixed point."),
    ("cork", "A cork floating on the sea is carried along by the waves, because waves transfer matter.", False, "Waves transfer **energy**, not matter."),
    ("transverse", "In a transverse wave the oscillations are perpendicular to the direction of travel of the wave.", True, "Light and water waves are transverse."),
    ("transverse", "In a transverse wave the oscillations are parallel to the direction of travel of the wave.", False, "That describes a **longitudinal** wave."),
    ("wavelength", "The wavelength is the distance from a point on one wave to the same point on the next wave.", True, "For example crest to crest."),
    ("freq2", "A wave with a frequency of 2 Hz makes 2 waves every second.", True, "1 Hz = 1 wave per second."),
    ("freq2", "A wave with a frequency of 2 Hz takes 2 seconds to make one wave.", False, "Its period is 0.5 s: T = 1 ÷ f."),
    ("speed2", "If the frequency of a wave increases and its speed stays the same, its wavelength decreases.", True, "v = fλ with v constant."),
    ("speed2", "If the frequency of a wave increases and its speed stays the same, its wavelength increases.", False, "v = fλ with v constant: f up means λ down."),
]
GENERATORS = make_definition_generators("Waves", DEFINITIONS, STATEMENTS, title="S3 Waves Definitions")
