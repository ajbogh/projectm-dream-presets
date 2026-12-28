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
