# Nucleosynthesis

Files: `src/Claude - Nucleosynthesis.dream`, `Claude - Nucleosynthesis.milk`,
`previews/Claude - Nucleosynthesis.png`.

## Whose dream this is

The user's, built by Claude on 2026-12-27. The user's words: "I was also thinking of atomic
fusion and fision depicted on the atomic level, where hydrogen atoms smash into eachother to
create more and more complex atoms, then as the music settles they rip apart to become hydrogen
atoms again. Showing the protons, neutrons, electrons, and neutrinos being ripped away, with
energetic explosions (not nuclear bombs, but background radiation depicted as a flash".

Claude's part was to say how the real thing goes and to fit the picture to it. The user then
said "Let's do it."

## What it shows, and how far it is true

A box of hydrogen, heated and cooled by the music. Everything in it is simulated: 224 nuclear
particles, which begin as 224 separate protons, and their electrons.

True to the physics:

- **Heat is what makes fusion happen.** Cold, the protons drift, each with its electron. Hot,
  the electrons are stripped off and fly loose, and nuclei move fast enough to fuse.
- **The ladder.** Hydrogen to deuterium (two particles) to helium-3 and helium-4; helium to
  carbon (three heliums; the two-helium step in between really exists for an instant); then
  on by fours through oxygen, neon, magnesium and silicon toward iron (56). Each rung needs
  more heat than the one before.
- **It stops at iron.** Fusing up to iron gives energy out; past iron it costs energy.
- **Protons become neutrons.** When two protons fuse, one turns into a neutron and a neutrino
  leaves. The neutrino goes straight out through everything.
- **Each fusion gives off a flash** (a gamma ray).
- **The tearing apart.** When a star's fusion stops, nothing holds its core up; it falls in, and
  the fall shreds the nuclei back into separate particles. So "as the music settles they rip
  apart" is the real ending, and it is not fission in the reactor sense (which only splits
  very heavy atoms).

Not true, and why:

- **Scale.** A real nucleus is about a hundred thousand times smaller than its electron's
  cloud. Here the cloud is a few times the nucleus's size so that both can be seen.
- **Flat.** The box is flat and a nucleus is drawn as a round clump of balls, as in a textbook.
- **After the tearing apart everything is a proton again.** Really the debris is protons and
  neutrons, and a loose neutron takes about ten minutes to turn into a proton. Here it is at
  once, so that the cycle can begin again as the user asked.
- **The counts of protons and neutrons are simple**: a nucleus is half and half (odd one out a
  proton). Real iron-56 has 26 protons and 30 neutrons.
- **Which nuclei fuse is chosen, not found.** On a beat, a nucleus is picked and its nearest
  allowed partner is drawn to it. Real nuclei meet by chance and mostly bounce.
- **Electrons are shared out again every frame** by nuclear charge, so when it cools each
  nucleus collects the right number, without any real capture being worked out.

## How the picture says it

| On screen | Is |
|---|---|
| Red balls | Protons |
| Grey-blue balls | Neutrons |
| A clump of both | A nucleus. Count the balls: 2 deuterium, 4 helium, 12 carbon, 16 oxygen, 28 silicon, 56 iron. |
| Small blue points | Electrons: circling a nucleus when it is cold, flying loose when it is hot |
| A short row of pale points flying dead straight out of the window | A neutrino |
| A quick white flash where two nuclei meet | The energy of one fusion |
| One great flash, then every clump bursting | The collapse: fusion has stopped and the nuclei are torn back to protons |
| The glow of the background | The heat |

## How the music drives it

- **Heat** is loudness (against the loudest the music has been lately) times how lively it is
  (separate hits per second). It rises over about two seconds and falls over about three.
- **How far up the ladder** fusion may go is set by the heat: deuterium at a tenth of full heat,
  helium at 0.18, carbon at 0.32, silicon at 0.48, iron at 0.58.
- **Each beat** starts two to eleven fusions, more when hotter. A few more start between beats.
- **The collapse** comes when the heat falls below 45 % of the hottest it has lately been, if
  anything heavier than hydrogen exists. Clumps burst two a frame until none is left.
- With no sound: cold hydrogen, drifting.

## CHANGES

- **2026-12-27, first version** (by Claude, at the user's "Let's do it."). Three things changed
  while building, before the user saw anything: nothing fused at first (a nucleus was being
  paired with itself, because `rand()` does not give whole numbers; it is now rounded down);
  balls and clumps were made a third bigger and fusion about twice as fast, so that silicon is
  reached in some 20 seconds of steady loud music; and the neutrinos, first drawn as lines,
  came out as bent parallel strokes and are now rows of points.

- **2026-12-27, electrons orbit; heavy nuclei keep breaking and rebuilding** (by Claude, after
  the user watched it and said: "Too many free electrons. I was kind of thinking they would
  orbit the atoms in a simulated way, but maybe I'm over-imagining. When the music starts the
  big atoms form and then just get stuck floating around. Nothing really happens until the
  music really slows again. We don't have to strictly adhere to what an atom does in fusion
  and decay, remember that this is a "dream" of sorts which gives us the freedom to work our
  imaginary scenmario into the music.").
  - Electrons now always circle their nucleus, in three shells (2, 8, the rest), each on its
    own tilted oval, faster when hotter. None fly loose. When a nucleus fuses or bursts its
    electrons are handed on; one handed to a far nucleus appears there at once and does not
    fly across the window (in the first try they did, and the middle filled with strays). **This departs from the physics** on the user's
    word: at fusion heat real electrons are stripped off.
  - Every beat, the nuclei swell and are knocked about, and one heavy nucleus (two when very hot) throws
    out a helium, which may fuse again after 1.3 s. So building and breaking go on together
    for as long as the music plays. **Also not physics** (a real nucleus below iron does not
    do this); it is the dream's rule, so that the picture keeps answering the music.
  - The tables above still describe the rest. "Flying loose when it is hot" no longer applies
    to electrons.

  - Measured on the steady test after this change: helium by 8 s, silicon (28) by 30 s, with
    about 26 nuclei of mixed sizes alive at 39 s where before there were 16 that never changed.

- **2026-12-27, every fusion sends out a ripple** (by Claude, after the user said: "Let's have
  each fusion of atoms create a colorful ripple of energy emanating from them. We have a birst
  of light but this doesn't portray how much this affects other things. A ripple of energy can
  push other atoms together or just be a light, like a drop in water broadcast from the
  center."). Each fusion now sends out a ring that widens for a second and a half and fades,
  clear in the middle. Its colour says what was made: blue-green for the lightest, through
  yellow and red to violet for the heaviest. It is not only light: whatever the ring passes
  over is pushed outward, lighter things more, so atoms are driven into one another. Up to 16
  ripples at once. **Intent:** a fusion is felt by everything round it.

- **2026-12-27, ripples like drops in water** (by Claude, after the user said: "slower, make it
  look more like water droplets"). Each ripple is now three rings one inside the other, which
  start fast and slow as they widen, and take a little over three seconds to fade (before: one
  ring at a steady speed for a second and a half). Colours are paler. The push follows the
  outer ring and is gentler, being spread over a longer time. No new intent.

- **2026-12-27, the ripples are water** (by Claude, after the user said: "What's with you using
  discs of light here and not simulating water? Transparent, luminous on the peaks and flowing
  outward like waves emanating from a rock dropped in water."). The user was right: the rings
  were flat shapes laid over the picture. They are gone. Each fusion now raises a train of
  waves on a clear surface over the whole scene: the crests travel outward, the front slowing
  and the train lengthening behind it; where two ripples cross they add or cancel; the atoms
  beneath are seen bent through the slopes; the crests shine in the ripple's colour and the
  slopes facing the light catch a white glint; the troughs are a little darker. The waves are
  worked out exactly for each point of the picture and are not a full simulation of a water
  surface (they do not bounce off the edges or off atoms). **Cost:** only six ripples can be
  on the water at once (before: 16), so in a crowd of small fusions not every one makes a
  ripple; a stronger one may replace a half-spent weaker one. The push on atoms stays.

- **2026-12-27, judged by the user, watching it** with the water ripples: "Good. They look like
  gravity waves being emitted by strong forces combining atoms." The user's reading, and a
  better one than water: the ripples as space itself shaken by each fusion, which is why the
  atoms seen through them bend.

  The user then explained that gravity waves were the idea all along, and water was how to
  say it: "it's harder to visualize a gravity wave than a water droplet though, so in an
  effort to explain the idea to you I had to mix the concept."

## Open questions

- Claude saw stills only, on a test of steady drums, nine seconds of silence, then drums again.
  Measured there: helium everywhere by 8 s, silicon (28) by 22 s, every clump burst 3 s after
  the sound stopped, building again once it returned. Not judged: motion, whether fusions land
  on the beat to the eye, the frame rate (each frame does several searches over 224 slots).
- Iron needs heat above 0.58; the steady test reached 0.54 and stopped at silicon. Whether real
  music reaches iron, or reaches it too easily, is not known.
- The collapse needs the heat to fall below 45 % of its recent peak. A song that only eases
  off a little will not trigger it, and a short gap between sections might.
- Loose electrons are small and may be lost in a large window.
