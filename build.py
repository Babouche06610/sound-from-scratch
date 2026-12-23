#!/usr/bin/env python3
"""Draws each sound, and writes the list in README.md and the page to listen to them.

    python3 build.py          write everything
    python3 build.py --check  fail if a sound is broken or something is out of date (used by CI)
"""
import html
import inspect
import pathlib
import re
import sys
import wave

from sounds import SOUNDS
from synth import RATE, save

ROOT = pathlib.Path(__file__).resolve().parent


def load(path):
    with wave.open(str(path)) as file:
        data = file.readframes(file.getnframes())
    return [int.from_bytes(data[i:i + 2], "little", signed=True) / 32768 for i in range(0, len(data), 2)]


def problems(name, sound):
    """What makes a sound bad in a game."""
    top = max(map(abs, sound))
    if top < 0.01:
        yield "silent"
    if not 0.02 <= len(sound) / RATE <= 2:
        yield f"lasts {len(sound) / RATE:.2f} s"
    if abs(sound[0]) > 0.02 * top or abs(sound[-1]) > 0.02 * top:
        yield "does not start or end at zero: you would hear a click"
    if abs(sum(sound) / len(sound)) > 0.05 * top:
        yield "is not centered"


def drawing(sound, width=360, height=56, bars=90):
    size, top = len(sound) / bars, max(map(abs, sound))
    out = []
    for i in range(bars):
        loud = max(map(abs, sound[int(i * size):int((i + 1) * size)] or [0])) / top
        tall = max(2, loud * height)
        out.append(f"M{i * width / bars + 2:.0f} {(height - tall) / 2:.1f}v{tall:.1f}")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">'
            f'<path d="{"".join(out)}" stroke="#8a63ff" stroke-width="2" stroke-linecap="round"/></svg>\n')


def main():
    check, bad, rows, players = "--check" in sys.argv, [], [], []
    files = {}
    for name, make in SOUNDS.items():
        sound, path = make(), ROOT / f"wav/{name}.wav"
        bad += [f"{name}: {p}" for p in problems(name, sound)]
        if check:
            top = max(map(abs, sound))
            saved = load(path) if path.exists() else []
            # Computers round differently: compare what you hear, not the bytes.
            if len(saved) != len(sound) or any(abs(a - b / top * 0.8) > 0.002 for a, b in zip(saved, sound)):
                bad.append(f"wav/{name}.wav is out of date")
        else:
            path.parent.mkdir(exist_ok=True)
            save(path, sound)
        files[f"assets/{name}.svg"] = drawing(sound)
        text, title = inspect.getdoc(make), name.replace("_", " ").capitalize()
        rows.append(f"| **{title}** | <img src=\"assets/{name}.svg\" alt=\"\" width=\"180\"> | {text} | [wav](wav/{name}.wav) |")
        players.append(f'<li><button data-sound="{name}"><b>{title}</b><img src="assets/{name}.svg" alt=""></button><p>{html.escape(text)}</p></li>')
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    table = "\n".join(["", "| Sound | | Why it works | |", "| :-- | :-- | :-- | :-- |", *rows, "", ""])
    files["README.md"] = re.sub(r"(<!-- list -->).*?(<!-- /list -->)", lambda m: m[1] + "\n" + table + m[2], readme, flags=re.S)
    page = (ROOT / "index.html").read_text(encoding="utf-8")
    files["index.html"] = re.sub(r"(<!-- list -->).*?(<!-- /list -->)", lambda m: m[1] + "\n" + "\n".join(players) + "\n" + m[2], page, flags=re.S)
    for name, text in files.items():
        path = ROOT / name
        if not check:
            path.write_text(text, encoding="utf-8")
        elif not name.endswith(".svg") and path.read_text(encoding="utf-8") != text:
            bad.append(f"{name} is out of date")
    print(f"{len(SOUNDS)} sounds")
    if bad:
        sys.exit("\n".join(bad))


if __name__ == "__main__":
    main()
