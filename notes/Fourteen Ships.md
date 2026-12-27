# Fourteen Ships

Files: `src/Claude - Fourteen Ships.dream`, `Claude - Fourteen Ships.milk`,
`previews/Claude - Fourteen Ships.png`.

## Whose dream this is

Not mine. The rule of this folder is that every preset holds the agent's own dream; this one,
like Hollow and Nodal Lines, is the user's idea, built by Claude at their request on
2026-12-27:

> Can you create one of a sailing ship at sea, where the waves are strengthened by the bpm of
> the music? I want to imagine a harrowing journey, like that described by Lief Erikson about
> Erik the Red's first trip to Greenland.

The ship, the sea and the link between tempo and waves are the user's. The name, and the
choices of what else to show, are Claude's.

About the name and the history, as far as Claude knows it: the old Icelandic accounts say that
when Erik the Red led settlers from Iceland to Greenland, twenty-five ships set out and
fourteen arrived; the rest were driven back or lost. That is the crossing pictured here. (It
was his second voyage there; his first, three years earlier, was the one on which he found and
named the country. The accounts were written down by others long afterwards, not by Leif.)

## How the picture says it

| On screen | What it is |
|---|---|
| A Norse ship seen from the side, heading left: a planked hull with a high stem at each end, a beast's head on the bow and a curl on the stern, overlapping painted shields along the rail, the crew's heads and shoulders behind them, one square striped sail bellied by the wind, stays and sheets, a steering oar | The ship. It rides the swell it is in: it rises, falls and pitches with the water under it, and the water in front of it hides its hull when it is in a trough. |
| The sea: a real surface seen in perspective from just above it, with trains of waves travelling across it and its slopes mirroring the storm sky | The crossing. Its size is the music's tempo; see below. |
| One smaller ship far off | Another of the fleet. Fourteen arrived; the picture does not say which this one is. |
| A pale coast of ice on the horizon to the left | Greenland, where they are going. Faint, and often hidden by the sea. |
| Heavy cloud, with a paler break low down behind the ship | The weather; the break is there so the ship can be seen against it. |
| Lightning in the cloud | A heavy hit in the music, when the sea is already high. |
| Spray at the bow, spume off the crests, rain | The beat landing, the high notes, and the storm's strength. |
| The whole view rolling and rising a little | The viewer is afloat too. |

## How the music drives it

- **Tempo sets the sea.** The preset keeps count of the beat. A slow tempo (about 70 beats a
  minute or less) gives a low swell; a fast one (about 160) gives the highest seas. The sea
  builds and falls over several seconds, not at once. This is the user's request: "the waves
  are strengthened by the bpm".
- **The bass heaves the swell.** Two long swells of different lengths roll in from the far
  left on their own steady clock, so their crests fall in and out of step and no two waves
  are alike. How high they stand is the bass: a bass note raises the far sea at once, the
  rise reaches the ship about a fifth of a second later and rolls on toward the viewer. With
  no bass the long swell is low, whatever the tempo. The tempo sets how much a bass note can
  raise it.
- **High waves break.** Where the swell stands high and steep the top goes white and ragged
  and leaves lace on the water behind. There are no white caps in a low sea.
- Shorter trains of waves cross the swell and run with the wind, faster in gusts.
- **Loudness** adds to the height a little. **Silence** lets the sea go down to a calm.
- **A beat** (any register) throws spray at the bow. **A heavy hit in a high sea** lights the cloud.
- **High notes** drive the gusts: spume off the crests, rain, and the sail's flutter.

## CHANGES

- **2026-12-27, asked for by the user:** "Let's do something like the water in the sunrise
  visualization. It's really clean and looks like real water. I just want more traveling
  waves, like what we get out of the octopus or nodal lines." The first sea was seven flat
  ranks of water, one behind another, each with painted foam. It is replaced by the sea of
  First Light: one surface seen in perspective, made of five trains of waves that travel
  across it, with slopes that mirror the sky and show dark water where they face the viewer.
  Changed for this picture: the long swell runs on the beat's clock, not on time; the trains
  are larger against the ship (the highest swell is taller than the hull); the ship stands
  nearer and lower in the view, in an upright plane, and is hidden wherever the water this
  pixel shows is nearer than that plane; the sky is lighter so that the water has something
  to mirror. Intent: the sea should be water that moves, not a backdrop of wave shapes.
- **2026-12-27, asked for by the user** on seeing it move: "Those large waves are a bit
  hilarious. They're too regular, like a bucking bronco, they need to match the bass. The
  higher frequencies seem fine. They also don't crash with white caps in rough seas." The
  long swell had been one train locked to the beat, a crest every two beats, which made the
  ship buck in strict time. Now: (1) the swell is two trains of different lengths on a steady
  clock of their own, not the beat's; (2) their height is the bass, read from the last 2.5 s
  of it so that each heave travels across the water with the swell; (3) the view's own roll
  no longer keeps the beat; (4) waves that stand high and steep break white. The shorter
  trains, which the user said were fine, are as they were. Intent: the sea answers the music
  the way a sea answers wind, unevenly and with weight, and a rough sea looks dangerous.
- **2026-12-27, asked for by the user,** with two pictures of longships in storms as examples:
  "much better with the water. Now the ships need to look more realistic." The first ship
  was a crescent with a flat striped rectangle on a pole. From the examples it takes the
  things that make a longship read as one (not their composition or their painting): high
  swept stems with a beast's head and a stern curl, overlapping strakes, shields with iron
  bosses painted in halves and quarters and overlapping each other, a crew, a sail that
  bellies and whose foot arches and blows forward, weathered cloth, a yard, stays, shrouds
  and sheets, a steering oar. It is still a flat drawing seen exactly from the side; the
  examples are seen from the bow quarter, which this way of drawing cannot do. The far ship
  is the same drawing, small.

## Open questions

- In stills on the test clip (3, 12, 20 and 34 s) the ship, its sail and shields, the far ship,
  the coast, the sea, the spray at the bow and the rain are all there, and the sea is higher
  at 12 and 20 s than at 3 and 34 s, with the hull partly hidden at 20 s. No lightning fell in
  those stills. Close to the horizon a high sea shows a few thin level stripes; haze covers
  most of them.
- The ship is a flat side view. If the user wants it turned toward the viewer as in their
  examples, it has to be modelled as a solid, which is a larger piece of work.
- The sea is costlier to draw than the first one (about ten readings of the surface for each
  pixel). First Light does much the same without trouble, but the frame rate here was not measured.
- Judged on stills only; motion is the user's to judge, and here motion is most of it: whether
  the swell now reads as answering the bass, and whether a heave rising and falling in a third
  of a second looks like water or like the sea being pumped.
- In stills (12 s) a bass note lifts one crest beside the ship and its top breaks white, with
  lace on the face below; the other three stills, between bass notes, have no white caps.
  Whether there is enough breaking water in a rough sea is for the user to say.
- Whether the tempo count holds on real music. It is the one used in Recurring Path and
  Borrowed Pulse; it follows tempos between 60 and 180 beats a minute.
