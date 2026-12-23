"""Five small tools. Every sound in sounds.py is made with them, and nothing else.

A sound is a list of numbers between -1 and 1, 44,100 of them for each second.
"""
import math
import random
import struct
import wave

RATE = 44100


def times(seconds):
    return [i / RATE for i in range(int(seconds * RATE))]


def tone(pitch, seconds, shape="sine"):
    """A note. `pitch` is a number in hertz, or a function of time to make it slide."""
    out, phase = [], 0.0
    for t in times(seconds):
        phase += (pitch(t) if callable(pitch) else pitch) / RATE  # how far we are in the wave
        turn = phase % 1
        out.append({
            "sine": math.sin(2 * math.pi * turn),       # soft, round
            "square": 1.0 if turn < 0.5 else -1.0,      # old video games
            "triangle": 1 - 4 * abs(turn - 0.5),        # between the two
            "saw": 2 * turn - 1,                        # rough, buzzing
        }[shape])
    return out


def noise(seconds, softness=0.0, seed=1):
    """Wind, explosions, drums. `softness` from 0 (hiss) to 0.99 (rumble)."""
    rng, last, out = random.Random(seed), 0.0, []
    for _ in times(seconds):
        last = softness * last + (1 - softness) * rng.uniform(-1, 1)
        out.append(last)
    return out


def fade(sound, attack=0.005, power=2.0):
    """Starts fast, dies slowly. A big `power` makes it short and dry."""
    n, start = len(sound), max(1, int(attack * RATE))
    return [s * min(1, i / start) * (1 - i / n) ** power for i, s in enumerate(sound)]


def mix(*layers):
    """Plays sounds together. A layer is a sound, or (sound, volume, starts after so many seconds)."""
    layers = [(layer if isinstance(layer, tuple) else (layer, 1, 0)) for layer in layers]
    out = [0.0] * max(len(s) + int(at * RATE) for s, _, at in layers)
    for sound, volume, at in layers:
        first = int(at * RATE)
        for i, s in enumerate(sound):
            out[first + i] += s * volume
    return out


def save(path, sound, loudness=0.8):
    top = max(abs(s) for s in sound)
    data = b"".join(struct.pack("<h", round(s / top * loudness * 32767)) for s in sound)
    with wave.open(str(path), "wb") as file:
        file.setnchannels(1)
        file.setsampwidth(2)
        file.setframerate(RATE)
        file.writeframes(data)
