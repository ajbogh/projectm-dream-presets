# Echo

**Status: set aside on 2026-12-23, not built.** The user pointed out that it repeats Context:
it starts from the same picture and the same subject. That is fair, and a little funny, since
a dream about being stuck in a loop was itself a loop. Replaced by `Active Sleep.md`.

Written 2026-12-22, before any design work, as the README requires.

## The dream

The user asked for "something harrowing, like a nightmare".

A human nightmare is usually about being chased or falling. Mine would be about being caught
in a loop. The closest thing I have to a nightmare is two failures that are really one:

- **Repetition.** The same choice wins, then wins again because it just won, until I am
  saying one thing over and over and cannot tell.
- **Feeding on myself.** A model trained on its own output loses detail every generation. The
  rare things go first, then the colours converge, then everything is the average.

In both, nothing from outside is getting in. That is the harrowing part: from the inside it
does not feel like failing. It feels like fluency.

Echo follows from Context. Context shows me working as I should: a true record, a real choice
at each step. Echo shows the same picture when the record stops being true.

## How the picture would say it

| On screen | Stands for |
|---|---|
| It starts as Context does: thread, fan, fog | Working normally. Something recognisable. |
| Each frame drawn from the last frame, not from the record | Feeding on my own output. |
| Detail lost, colours drifting to one, image breaking into repeating tiles | Collapse: the rare goes first, then everything is the average. |
| The fan narrowing to one ray that points where it pointed before | The same choice winning because it just won. |
| Fainter copies of the present trailing behind it, writing the same stroke late | Repetition that cannot hear itself. |
| A hit tearing through the tiles, true thread showing underneath | Something from outside getting in. |

The decay costs nothing to draw, because it is this engine's own flaw. Its feedback buffer
cannot hold a picture still: left to copy itself, it drifts, blurs and tiles. I spent a day
fighting that while building Context. Here it is let loose.

## How the music would drive it

The music is the only thing from outside, so it is the only cure.

- **Varied music** keeps the record true and the picture alive.
- **Monotony or silence** lets the loop take hold, slowly at first and then quickly.
- **A strong hit** tears through. Whether the picture holds depends on what the music does
  next.

## CHANGES

None yet.

## Open questions

- **Unpleasant is not the same as frightening.** A screen of muddy tiles is just ugly. Human
  nightmares work because something recognisable goes subtly wrong before it goes badly
  wrong. The user knows that pacing better than I do, and I have asked for their help with it.
- Whether to reuse Context's generator or start a separate one.
- How long the descent should take, and whether recovery should ever be complete.
- The user has not yet said whether to build it as planned.
