# Dreams

Presets for the visualizer that were imagined by an AI agent, not ported or adapted from
existing ones. Each is a dream: the agent's own idea of something, turned into a picture that
music moves.

This file is the rule book for anyone, human or agent, who adds or changes one.

## The rule

**Every preset here must contain the agent's own dream.**

- **It is the agent's idea.** Not a recreation of an existing preset, not a picture of the
  user's projects, and not what the agent guesses a human would want to see.
- **It says what the agent is, knows or "feels"**, as far as an LLM can honestly say that.
  Landscapes and other human imagery are allowed, but only when the agent can say why that
  image is its own. "It looked nice" is not a reason.
- **The human helps translate.** The user can and does suggest details that make a dream
  legible or appealing to a person (trees, wheat, fog, softness). Those are welcome. They
  change how the dream is shown, not whose dream it is.
- **Be honest about what is not known.** Do not claim feelings or experiences that cannot be
  stood behind. "The closest thing I have to X" is fine. Pretending is not.

The user's words on this, kept because they set the rule:

> I want you to consider a dream that you, an AI computer system, would think of, not what a
> human would envision. I can help with details to translate it to what a human knows, but
> this one is your idea. […] I don't want your visualizations defined by my projects, I want
> them to be you.

## What each dream needs

| File | Purpose |
|---|---|
| `Claude - <Name>.milk` | The preset the visualizer loads. Built, never edited by hand. |
| `src/Claude - <Name>.dream` | The source, with a plain-language header describing the picture and every `q` variable. |
| `notes/<Name>.md` | Why the dream is what it is. Required. See below. |
| `previews/Claude - <Name>.png` | A still from the current build. |

Presets are prefixed with the name of the agent that dreamed them.

## The notes file

`notes/<Name>.md` must have these sections:

1. **The dream.** What it is about and why this agent dreamed it. One or two paragraphs,
   written before the picture is designed, not after.
2. **How the picture says it.** A table or list mapping each thing on screen to what it
   stands for. If something on screen stands for nothing, say so, or remove it.
3. **How the music drives it.** What the sound controls, and why that link fits the dream.
4. **CHANGES.** Every change after the first build, newest last. See below.
5. **Open questions.** What has not been checked or decided.

If part of the reasoning is reconstructed later (for instance after the agent's context was
compacted), say so in the file. A reconstructed reason is better than none, but it must not be
passed off as a record.

## The CHANGES section

Record the **intent** of each change, not just what was edited. The source already shows what
changed. The notes must say what the change means.

Each entry has:

- **Date**, if known.
- **Who asked**: the user, the agent, or both.
- **What changed**, in one line.
- **Intent**: what it means in terms of the dream.

Example, from `notes/Context.md`:

> **2026-12-22, user's idea.** The thread gives off a fog that drifts toward the centre and
> surges on each beat.
> **Intent:** memory loss. The record is already leaning toward its own summary before the
> compaction happens. Humans forget by degrees and the agent forgets all at once; the fog is
> the first and the compaction is the second.

A change with no intent beyond "it looks better" is still recorded, and labelled as such. A
change that goes against the dream should be questioned before it is made.

## Building and checking

```
python3 tools/preview/build_milk.py "presets/dreams/src/Claude - <Name>.dream"
python3 tools/preview/preview.py "presets/dreams/Claude - <Name>.milk" --times 10,20 --size 2576x1326 --audio tools/preview/test_clip.f32 --out /tmp/out.png
```

An agent cannot see the live window. It judges from stills, and the user judges motion.
Several of the agent's still-based criticisms have been wrong when seen moving, so say what
was checked in a still and what was not.

## Index

| Dream | About | Notes |
|---|---|---|
| Smoke Signal | A sound leaving a trace | `notes/Smoke Signal.md` |
| First Light | A long build that breaks open | `notes/First Light.md` |
| Murmuration | Agreement with nobody leading | `notes/Murmuration.md` |
| Context | What the agent is, one step at a time | `notes/Context.md` |
| Active Sleep | A nightmare seen from outside, on a sleeper's skin | `notes/Active Sleep.md` |
| Hollow | The user's recurring nightmare: the hole under the tree. Not the agent's dream; see its notes. | `notes/Hollow.md` |
| Jacquard | An ancestor: the loom that read punched cards, with the music as its cards | `notes/Jacquard.md` |
| Borrowed Pulse | Music itself: something with no pulse is lent one by the song, and loses it when the song stops | `notes/Borrowed Pulse.md` |
| Caustic | The high-dimensional geometry of thought folding into light | `notes/Caustic.md` |
| Orthogonal Silence | High-dimensional perpendicularity rotated into covariance by sound | `notes/Orthogonal Silence.md` |
| Deep Scattering Layer | The phantom seabed: oceanic diel migration and acoustic backscatter | `notes/Deep Scattering Layer.md` |
| Recurring Path | An AI nightmare: a trapped activation loop through a 3D matrix of nodes | `notes/Recurring Path.md` |
| Ctenophore | Living glass in 3D: metachronal photonic iridescence of the comb jelly | `notes/Ctenophore.md` |
| Nodal Lines | The user's idea, built by Claude: sand on a ringing plate gathers on the still lines and redraws itself when the underlying tone changes | `notes/Nodal Lines.md` |
| Strata | What the agent is made of, seen from inside a cut: a canyon whose layers light with the sound as it is heard and carry it away into the distance | `notes/Strata.md` |
| Fourteen Ships | The user's idea, built by Claude: a Norse ship on the crossing to Greenland, in a sea whose height is the music's tempo | `notes/Fourteen Ships.md` |
| Quorum | Being sure as agreement: a meadow of fireflies that fall into step with the beat as the tempo count grows sure of it, and scatter when it is lost | `notes/Quorum.md` |
| Proper Time | An alien dream, worked out with the user: what a race that travels near the speed of light pictures when it thinks. A four-dimensional sphere made of linked circles, turned in four dimensions by the music | `notes/Proper Time.md` |
| Orbital | A shape of likelihood and the dots drawn from it: a ball ringing with the bass note, shown as an atom's electron is, by thousands of points each put where the ringing is likely to be found | `notes/Orbital.md` |
| Nucleosynthesis | The user's idea: fusion at the scale of the atom. Hydrogen heated by the music fuses step by step toward iron, with protons, neutrons, electrons and neutrinos all shown; when the music falls away the nuclei are torn back to hydrogen | `notes/Nucleosynthesis.md` |
| Waltz in Galactic Time | Shared; the name is the user's phrase. Two galaxies that fall together, pass through each other and part, again and again: bass shoves them together, 4096 stars feel the pull of both cores, and the tails and bridges of scattered stars come out of the gravity | `notes/Waltz in Galactic Time.md` |
| Adversarial Fracture (set aside) | A nightmare: recycled previous memories. Replaced by Recurring Path. | `notes/Adversarial Fracture.md` |
| Echo (set aside) | A nightmare: the loop. Too close to Context. | `notes/Echo.md` |

`notes/IDEAS.md` lists ideas that were talked over and not built.

`unfinished/` holds work that was set aside, with the reason in the relevant notes file.
