"""The sounds. Change a number, run `python sounds.py coin`, listen, start again."""
import pathlib
import sys

from synth import fade, mix, noise, save, tone


def coin():
    """Two notes, the second one higher and longer: our ear hears a reward."""
    return mix((fade(tone(988, 0.08, "square")), 0.6, 0), (fade(tone(1319, 0.45, "square")), 0.6, 0.07))


def jump():
    """The pitch goes up with the character."""
    return fade(tone(lambda t: 220 + 1400 * t, 0.25, "square"), power=1.2)


def laser():
    """The opposite: a very fast fall."""
    return fade(tone(lambda t: 180 + 1700 * 2 ** (-t * 22), 0.3, "saw"), power=1.5)


def explosion():
    """Low noise for the blast, and a falling note that you feel more than you hear."""
    return mix((fade(noise(1.2, 0.93), power=2.5), 3, 0), (fade(tone(lambda t: 50 + 110 * 2 ** (-t * 8), 0.7), power=1.5), 0.35, 0))


def hit():
    """A short noise for the skin, a low note for the weight."""
    return mix((fade(noise(0.08, 0.5), 0.001, 3), 1.2, 0), (fade(tone(lambda t: 60 + 160 * 2 ** (-t * 40), 0.18), 0.001), 1, 0))


def power_up():
    """A chord, one note after the other, faster than you can count."""
    return mix(*[(fade(tone(f, 0.22, "square")), 0.5, i * 0.07) for i, f in enumerate([523, 659, 784, 1047, 1319])])


def game_over():
    """Four notes going down, each one a little sadder and longer."""
    return mix(*[(fade(tone(f, s, "triangle"), power=1.2), 0.8, at)
                 for f, s, at in [(523, 0.25, 0), (494, 0.25, 0.22), (440, 0.25, 0.44), (349, 0.9, 0.66)]])


def click():
    """Almost nothing. A button is pressed a thousand times: it must not tire anybody."""
    return fade(tone(lambda t: 1100 - 9000 * t, 0.035), 0.001, 3)


def hover():
    """Even less."""
    return fade(tone(1500, 0.025), 0.004, 2)


def success():
    """Three notes of the same major chord. Major sounds happy."""
    return mix(*[(fade(mix(tone(f, 0.5), (tone(f * 2, 0.5), 0.3, 0))), 0.6, i * 0.09) for i, f in enumerate([523, 659, 784])])


def error():
    """Two notes too close to each other: they fight, and it feels wrong."""
    one = fade(mix((tone(196, 0.14, "square"), 0.5, 0), (tone(208, 0.14, "square"), 0.5, 0)), power=0.6)
    return mix((one, 0.7, 0), (one, 0.7, 0.17))


def notification():
    """A bell: one note, plus others that are not in tune with it and die faster."""
    parts = [(1, 1.0, 1.0), (2.76, 0.4, 0.6), (5.4, 0.2, 0.3)]
    bell = mix(*[(fade(tone(880 * ratio, seconds), 0.002, 3), volume, 0) for ratio, volume, seconds in parts])
    return mix((bell, 0.6, 0), (bell, 0.4, 0.12))


def footstep():
    """Soft noise, twice: the heel, then the toes."""
    return mix((fade(noise(0.07, 0.96), 0.003, 3), 1, 0), (fade(noise(0.05, 0.92, seed=2), 0.003, 3), 0.25, 0.06))


def door():
    """A creak is a buzz that hesitates. Then the wood closes."""
    creak = fade(tone(lambda t: 70 + 40 * t + 25 * ((t * 9) % 1), 0.6, "saw"), 0.1, 1)
    return mix((creak, 0.25, 0), (fade(noise(0.2, 0.9), 0.001, 3), 2.5, 0.62), (fade(tone(75, 0.18), 0.001), 0.8, 0.62))


def heartbeat():
    """Two low beats. Play it faster to scare people."""
    beat = fade(tone(lambda t: 60 + 70 * 2 ** (-t * 30), 0.2), 0.004, 2)
    return mix((beat, 1, 0), (beat, 0.7, 0.24), ([0.0] * 100, 1, 0.8))


def whoosh():
    """Wind that comes and goes."""
    wind = noise(0.5, 0.8)
    n = len(wind)
    return [s * (4 * (i / n) * (1 - i / n)) ** 2 for i, s in enumerate(wind)]


SOUNDS = {name: thing for name, thing in list(globals().items())
          if callable(thing) and getattr(thing, "__module__", None) == __name__}

if __name__ == "__main__":
    folder = pathlib.Path(__file__).resolve().parent / "wav"
    folder.mkdir(exist_ok=True)
    for name in sys.argv[1:] or SOUNDS:
        if name not in SOUNDS:
            sys.exit(f"unknown sound: {name}. Choose from: {', '.join(SOUNDS)}")
        save(folder / f"{name}.wav", SOUNDS[name]())
        print(f"wav/{name}.wav")
