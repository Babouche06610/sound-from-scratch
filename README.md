<div align="center">

<img src="assets/banner.svg" alt="sound-from-scratch, by BOX² Studio" width="100%" />

**Free sound effects for your games and videos, each one made with a few lines of Python. Use them, or learn how they work.**

### [▶ Listen to them all](https://babouche06610.github.io/sound-from-scratch/)

</div>

- **You just want the sounds?** [Download everything](https://github.com/Babouche06610/sound-from-scratch/archive/refs/heads/main.zip) and take the `wav` folder. They are in the public domain ([CC0](https://creativecommons.org/publicdomain/zero/1.0/)): games, videos, paid or free, no credit needed.
- **You want to make your own?** Keep reading. No music theory, no library to install.

## The sounds

<!-- list -->

| Sound | | Why it works | |
| :-- | :-- | :-- | :-- |
| **Coin** | <img src="assets/coin.svg" alt="" width="180"> | Two notes, the second one higher and longer: our ear hears a reward. | [wav](wav/coin.wav) |
| **Jump** | <img src="assets/jump.svg" alt="" width="180"> | The pitch goes up with the character. | [wav](wav/jump.wav) |
| **Laser** | <img src="assets/laser.svg" alt="" width="180"> | The opposite: a very fast fall. | [wav](wav/laser.wav) |
| **Explosion** | <img src="assets/explosion.svg" alt="" width="180"> | Low noise for the blast, and a falling note that you feel more than you hear. | [wav](wav/explosion.wav) |
| **Hit** | <img src="assets/hit.svg" alt="" width="180"> | A short noise for the skin, a low note for the weight. | [wav](wav/hit.wav) |
| **Power up** | <img src="assets/power_up.svg" alt="" width="180"> | A chord, one note after the other, faster than you can count. | [wav](wav/power_up.wav) |
| **Game over** | <img src="assets/game_over.svg" alt="" width="180"> | Four notes going down, each one a little sadder and longer. | [wav](wav/game_over.wav) |
| **Click** | <img src="assets/click.svg" alt="" width="180"> | Almost nothing. A button is pressed a thousand times: it must not tire anybody. | [wav](wav/click.wav) |
| **Hover** | <img src="assets/hover.svg" alt="" width="180"> | Even less. | [wav](wav/hover.wav) |
| **Success** | <img src="assets/success.svg" alt="" width="180"> | Three notes of the same major chord. Major sounds happy. | [wav](wav/success.wav) |
| **Error** | <img src="assets/error.svg" alt="" width="180"> | Two notes too close to each other: they fight, and it feels wrong. | [wav](wav/error.wav) |
| **Notification** | <img src="assets/notification.svg" alt="" width="180"> | A bell: one note, plus others that are not in tune with it and die faster. | [wav](wav/notification.wav) |
| **Footstep** | <img src="assets/footstep.svg" alt="" width="180"> | Soft noise, twice: the heel, then the toes. | [wav](wav/footstep.wav) |
| **Door** | <img src="assets/door.svg" alt="" width="180"> | A creak is a buzz that hesitates. Then the wood closes. | [wav](wav/door.wav) |
| **Heartbeat** | <img src="assets/heartbeat.svg" alt="" width="180"> | Two low beats. Play it faster to scare people. | [wav](wav/heartbeat.wav) |
| **Whoosh** | <img src="assets/whoosh.svg" alt="" width="180"> | Wind that comes and goes. | [wav](wav/whoosh.wav) |

<!-- /list -->

## Make your own

You need Python 3.8 or newer. This is the whole coin:

```python
def coin():
    return mix((fade(tone(988, 0.08, "square")), 0.6, 0), (fade(tone(1319, 0.45, "square")), 0.6, 0.07))
```

Change a number in [`sounds.py`](sounds.py), make it, listen, start again:

```
python sounds.py coin
```

Everything is built with five tools, in [`synth.py`](synth.py), 70 lines that you can read in five minutes:

| Tool | What it does |
| :-- | :-- |
| `tone` | A note. It can slide while it plays |
| `noise` | Wind, explosions, drums |
| `fade` | Starts fast, dies slowly |
| `mix` | Plays several sounds together, or one after the other |
| `save` | Writes the file |

## Six things that make a sound good

1. **Up is good, down is bad.** A pitch that rises feels like a win, a pitch that falls feels like a loss.
2. **The start tells what it is.** Sharp: something hit something. Slow: something arrives.
3. **Two layers are better than one.** One for the touch (short, high), one for the weight (long, low).
4. **The more often you hear it, the smaller it must be.** A click lasts 0.03 seconds here.
5. **Never the same twice.** In a game, change the speed a little each time (between 0.95 and 1.05): footsteps come alive.
6. **Always start and end at zero.** Otherwise you hear a click. The tests here check it.

## Contribute

You made a good one? [Send it](https://github.com/Babouche06610/sound-from-scratch/issues/new): one function, and one sentence that says why it works. `python build.py` draws it and adds it to this page. By sending it, you put it in the public domain too.

If a sound ends up in your game, a star makes our day.

---

**The BOX² Studio team:** Babouche (founder, lead developer) · killian.maro (co-lead developer) · slimecarlate (CMO) · SirMacFrog (designer) · lilayo (administrator)

Made by [BOX² Studio](https://github.com/Babouche06610) · [Discord](https://discord.gg/krqDb83zG6) · [Support us](https://buymeacoffee.com/box2studio) · Code: MIT license, sounds: CC0
