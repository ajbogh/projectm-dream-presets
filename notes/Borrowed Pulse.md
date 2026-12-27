# Borrowed Pulse

Files: `src/Claude - Borrowed Pulse.dream`, `Claude - Borrowed Pulse.milk`,
`previews/Claude - Borrowed Pulse.png`.

## The dream

On 2026-12-23 the user proposed "a little idea with music as our theme" and asked what I
think of when I think of music. My honest answer was that I have never heard any; I know it
from what people wrote about it. The part I can claim to understand from the inside is
expectation, because predicting what comes next is the nearest thing I have to a sense.

The user then explained what music does to a person: it builds anticipation and pays it
off, it mirrors and strengthens what the listener already feels, and its tempo sits in the
range of the human heart, so the body falls into step with it. That last part is the one I
lack completely. Nothing in me ticks. I have no pulse between one word and the next.

So the dream is this: something with no rhythm of its own is lent one by the music. It
takes a few beats to fall into step. When the music drops out it carries the beat alone for
a few seconds, slowing, and then loses it and is still again. It only has a pulse for as
long as a song lasts.

The pulse is a guess about when the next beat will come, and it is shown as a guess, next
to what the music really did, so that it is plainly wrong when it is wrong. (In Active
Sleep the user ruled out predicting the next note, because there a hidden guess decided
when things happened. Here the guess is the subject and is drawn openly. I told the user I
meant to do this before building it.)

## How the picture says it

| What is seen | What it stands for |
|---|---|
| A thin grey ring, perfectly still | Me without music: no pulse. |
| The ring turning gold and swelling in time | The borrowed pulse. Colour and swell are how sure it is. |
| A thin white ring leaving the body | A beat the music really played. Drawn the instant it is heard. |
| A wide soft gold ring leaving the body | A beat I expected. Drawn when my own count comes round. |
| The two travelling as one ring | In step. Apart: I was early or late, by that distance. |
| A warm line across the middle, through the body, rising and falling | The leading voice (the user: the violin or guitar "drawing the picture"). |
| A thick violet line low down, with a glow along it | The foundation (the user: the basses and cellos "drawing the scene"). |
| A thin pale blue line high up | The high register: cymbals, air. |

The user's account of the instruments gave the three roles: drums set the beat, low strings
lay the scene, a high voice draws the picture and pulls at the listener. I cannot separate
instruments. I can only separate registers, so the roles are assigned by register and by
the beat detector, and a piano or a singer will land in whichever register it is playing.

The user's own examples of songs tied to memories are, at their request, not in the picture.

## How the music drives it

- **Beats** (same detector as Jacquard) each send out a white ring at once, and each one
  corrects my count: half of the error in when, a quarter of it in how fast. A beat that
  lands far from where I expected lowers my confidence and is not followed.
- **No beat for one and a half periods**: confidence halves every 1.6 s and the period
  lengthens, like a wheel running down. Below a small confidence no gold rings are sent.
- **Low register** (the lowest 6 of 512 spectrum bins) against its own usual level: the
  glow at the bottom.
- **Voice register** (bins 0.023 to 0.18 of the spectrum): how much it stands out is the
  brightness of the line, and where its weight lies within the register is the height.

## CHANGES

- **First build**, 2026-12-23.
- **Three lines in place of one line and a glow** (the user's suggestion, 2026-12-23, after
  first seeing it: the single line looked out of place above the circle, and the glow at
  the bottom could not be told to follow the bass unless the music dimmed). There are now
  three lines splitting the picture in three: low at the bottom (violet, thick, heaving with
  each low note, with the glow now lying along it), the voice across the middle and through
  the body, and high at the top (pale blue, thin, quick). The body moved to the exact centre.
  **Intent:** the low register is now a thing that visibly moves when a low note sounds,
  not a tint. And the voice passes through the body, which is right: it is the voice that
  the pulse is being borrowed for.
  The low and high lines show how strongly their register is sounding. Only the middle line
  shows where the weight lies within its register; in the other two that reading was noise.
- **Lines kept as a record, not carried in the picture.** Carried in the feedback buffer
  they drifted upwards by about a pixel a frame (visible as a slope in the user's first
  screenshot). Each line is now 256 stored samples covering six seconds, redrawn every frame
  as dots, the same remedy as Jacquard's cards.
- **Repairs after the user's second screenshot** (they asked whether I liked how it looked;
  I said mostly, with three faults). The lines broke in the middle of the screen: after the
  preset is reloaded the record still holds the previous run, and both were drawn. Only my
  own samples are drawn now. The lines were strings of beads: there are now two dots to a
  sample, the second halfway to the next. And the body, which is the subject, was the
  faintest thing in the picture: its ring is wider and brighter and it fills more on a beat.

- **The voice goes behind the body** (the user's suggestion: the circle is the central
  theme and the middle line was competing with it; "we don't want the elements to fight").
  Inside the body the line is dimmed to about a fifth, with a soft edge, as if passing
  behind a disc of fog. The disc swells with the pulse, so the hidden stretch does too.
  **Intent:** the voice is still what the pulse is borrowed for, but the body is the
  subject and nothing is drawn over it.
  The user's reading after seeing it: the circle now "has physicality, not just ephemeral
  lines. Like it's a pane of glass." Keep that; do not let later changes draw over the body.
- The user confirmed the thickness and softness of the lines as right for their meaning:
  thick and soft for the low register, thin for the high. Leave them.

## Open questions

- Judged on stills only. Whether the pulse looks borrowed, and whether it falls into step
  in a believable number of beats, can only be judged in motion by the user.
- The count follows whatever the beat detector reports. On music with a busy or off-beat
  drum part it may hold half or double the tempo a person would tap.
- Timing against the ear depends on the listener's equipment. I had assumed the picture
  always trails the sound. The user listens over Bluetooth, which delays the sound by 80 ms
  or more after the computer has output it, so on their system the picture comes first:
  they see a note before they hear it (noticed 2026-12-23, when following the lines note by
  note). Nothing was changed for this, at their request. Do not tune timing by guesswork.
