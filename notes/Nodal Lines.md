# Nodal Lines

Files: `src/Claude - Nodal Lines.dream`, `Claude - Nodal Lines.milk`, `previews/Claude - Nodal Lines.png`.

## Whose idea

The user's, on 2026-12-26: sand on a flat plate with a speaker under it, which "causes
interference patterns in the sand which look really cool and change depending on the tone". They
asked that "the virtual sand picks the underlying tone and aligns to it", and that it react to
"some underlying monotonous thing in order for the user to see the pattern for long enough to
appreciate it", not to the bass or treble of each moment. Claude built it. It is not one of
Claude's own dreams and does not claim to be.

## What is shown

A Chladni plate filling the window. A plate rings in one shape at a time; sand is thrown off the
parts that move and gathers on the lines that stay still (the nodal lines), so the sand draws the
shape of the tone.

| What is seen | What it is |
|---|---|
| Pale lines of fine sand | The still lines of the present figure |
| 4096 separate grains | Each really simulated every frame: kicked at random where the plate moves, harder on a beat, and drawn toward the nearest still line |
| The plate's colour | The tone (it steps round the spectrum as the figure changes) |
| A faint glow between the lines | The parts of the plate that are moving, brighter with loudness, the beat and the lows |
| Stray grains dancing between the lines | Sand lying where the plate moves, shaken to a new place many times a second |

## How the music drives it

- **The tone** is the strongest pitch between about 130 Hz and 2 kHz in a memory of the spectrum
  about 4 s long. Fourteen figures are ordered by pitch, about three to the octave. Another
  pitch must be a third stronger than the present figure's own pitches for 1 s before the plate
  changes.
- **Changing:** the old lines spread and thin, the new ones draw together, and the grains travel.
  How fast depends on loudness.
- **Loudness and beat** shake the sand and light the moving parts. They do not change the figure.
- **Silence:** nothing moves. The figure stays as it was left, as real sand would.

Measured for this: the engine's spectrum is linear, one of its 512 samples to about 43 Hz (tones
of 220, 440, 880 and 1760 Hz landed at samples 5, 10, 20 and 41).

## Liberties taken

The figures are those of an ideal square plate, continued sideways to fill a wide window, so the
picture is mirrored left to right and top to bottom. A real plate of this shape would ring
differently. The mapping from pitch to figure keeps the true order (higher tone, finer figure)
but not the true frequencies.

## CHANGES

- **2026-12-26, first build** (asked by the user, see above). After the first stills: the hold
  times were lengthened from 0.7 s / 2.5 s to 1 s / 4 s, because the test clip changed figure at
  almost every still and the user asked for patterns that last; and a hatching in the dancing
  grains was removed.

- **2026-12-26, the figure holds until the tone really moves** (by Claude, after the user said it
  "looks like it's just randomly changing to a different pattern every few second"). That was
  fair: the strongest pitch in a 1.2 s memory wanders with every phrase of a melody, so the plate
  changed about as often as the 4 s limit allowed, to whatever pitch happened to lead. Now the
  memory is 4 s long, and another pitch must be a third stronger than the present figure's own
  pitches for a full second before the plate changes.
  **Intent:** what the user first asked for, a figure that stands on the underlying tone.
  Not judged: on real music. On the test clip it changed figure far less often.

- **2026-12-26, rebuilt to follow the bass as it is played, with sand as a substance** (by Claude,
  asked by the user: "track the live bass audio (sub and bass guitar frequencies) in real time,
  moving the sand as if it were a real substance instead of an image. The transitions between
  notes should be smooth, not a flash"). This replaces everything above about a tone memory and
  fourteen figures; that version is kept as
  `unfinished/Claude - Nodal Lines (tone memory, fourteen fixed figures).dream`.
  - *The note* is where the weight of the lowest part of the spectrum lies (samples 0 to 12,
    up to about 500 Hz, squared so the strongest part leads), read every frame and followed
    within about a tenth of a second while the bass sounds. It holds when the bass stops.
    Measured with pure tones: 41, 55, 73, 98, 131, 175, 233 Hz put the peak at about samples
    2.0, 2.6, 3.0, 3.6, 3.9, 4.8, 5.8. So it rises steadily with pitch but cannot tell
    neighbouring low notes apart well: 41 and 55 Hz gave almost the same figure.
  - *The plate's shape* slides continuously with the note (wave counts 1 to 4 one way, 4 to 6.2
    the other). There are no separate figures, so nothing is cross-faded.
  - *The sand* is only the 4096 simulated pinches, now each with a place and a speed. The fine
    sand that was painted along the lines by formula is gone. Each pinch is drawn as a soft heap;
    the heaps add up, and grains are shown by lot according to how much sand lies at a place.
    When the lines move, the sand is left behind and has to travel.
  - *Shaking* comes from the bass only: its loudness and its hits. No bass, no movement.
  **Intent:** the user's: a substance answering the bass, not a picture switched by it.
  Not judged: all of the motion. Stills 0.15 s after a change of note show the figure part way
  between two shapes with the sand following. On real music a kick drum and a bass note sound
  together and the weight will lie between them.

- **2026-12-26, small grains for the other registers** (by Claude, asked by the user: "The small
  static grains in the background can track the other tones"). Under the bass sand lie two finer
  dusts, each on a shape of its own: a warm one for the middle register (about 250 Hz to 2 kHz)
  and a cool, finer one for the high register (about 2 to 8 kHz). Each shape slides with the
  pitch of its register, more slowly than the bass (a third of a second). While a register's
  pitch is moving its grains are scattered wide and thin; when it holds they draw together. Each
  dust brightens while its register sounds.
  These two are drawn by formula, not simulated: the engine's 4096 simulated pinches are all in
  the bass sand. Their grains therefore appear and vanish as a line passes instead of travelling.
  **Intent:** the user's: the whole of the music on the plate, with the bass as the heavy sand.
  Not judged: motion. Whether three figures at once read as three, or as clutter.

- **2026-12-26, the two drawn layers removed; the specks themselves follow the other tones** (by
  Claude, corrected by the user: "you added some weird background blue and yellow/orange layers
  below the grains. I was talking about the small specs in the background, not adding new
  layers"). Claude had misread the request above. The two dusts drawn by formula are gone.
  Instead a quarter of the simulated pinches (1024 of the 4096) are drawn as small loose specks:
  half are shaken by the middle register and gather on its shape, half by the high register and
  its shape. They are simulated exactly as the bass sand is, so they travel. The bass sand is
  now 3072 pinches.
  Not judged: motion; whether 512 specks to a register are enough to show a figure, or only
  read as specks that stir with the melody.

- **2026-12-26, the plate no longer keeps returning to one shape** (by Claude, after the user
  observed that "the pattern seems to gravitate toward one set pattern unless forced away by a
  particular bass tone" and "doesn't seem to change that much"). It was not intended. Two causes,
  both in how the note was read: it was the average place of everything low, and the average of a
  kick drum and a bass note barely moves; and the full range of shapes was spread over 41 to
  233 Hz, of which a bass line uses a small part. Now the note is the strongest single place in
  the bass, found to a fraction of a sample from its neighbours, and the range of shapes is
  fitted to the lowest and highest notes heard in about the last twenty seconds.
  **Intent:** the user's first request, that the sand show the note.
  Not judged: real music. The fitting means the same note can give different shapes in
  different songs, and that after a long passage on one note a small change looks large.

- **2026-12-27, a little of the lower middle is heard, and the figures are tighter** (by Claude,
  asked by the user: "what would this look like if we included a little bit more of the lower mid
  range? With the last change I feel like we lost a little bit of the tightness because we're
  focusing on the low-end which creates wider frequencies"). The search for the note now reaches
  about 690 Hz instead of 470 Hz, and the loudness that shakes the plate is measured over the
  same span. Above about 340 Hz a place has to be clearly stronger to win (its strength is
  counted down by 5 % a sample), so the bass still leads. The wave counts run from 1.5 and 4.5
  to 4.8 and 7.2; they ran from 1 and 4 to 4 and 6.2, so the widest figure has more lines in it.
  Not judged: motion and real music. On the test clip, stills four seconds apart showed several
  rings and arcs across the plate where there had been one ring and a few arcs. Whether a
  melody in the lower middle now pulls the figure about too much is for the user to say.

- **2026-12-27, the sand draws the lines instead of piling in heaps** (by Claude, after the user
  sent a screenshot and a photograph of real sand figures and asked "Is this what you expected
  it to look like? How can we make it better?"). It was not what was intended: most of the sand
  sat in a few heaps and the lines between them were nearly bare. The cause: a pinch was pulled
  onto its line but nothing moved it along the line, so whatever a moving line swept together
  stayed together, and sand left where a loop had closed up was hardly pulled at all. Now sand
  on a line is jostled along it (a little all the time the bass sounds, most on a hit), the
  pull is stronger where the plate's slope is shallow, and the moving parts of the plate throw
  sand harder while the lines themselves shake it less.
  **Intent:** the user's photograph: continuous lines of sand.
  Not judged: motion, in particular whether the jostling along the lines reads as sand hopping
  or as flicker. In stills, quiet moments give clean thin lines like the photograph; loud
  moments are looser, with sand gathering at the crossings. The lines are thinner than real
  sand makes them, and the figures are not as intricate as the photograph's: those come from a
  square plate driven at its centre, ours is a wide plate with a simpler rule.

- **2026-12-27, real dots with weight (a trial)** (by Claude, asked by the user: "make them real
  dots with weight so we can test that out"; the idea is the user's: grains of different sizes
  whose weight decides what they react to, "modeling actual sand. Then we wouldn't need a
  frequency filter because the sand weight is that filter"). The state before this is commit
  9eb8d31 in this folder, made at the user's request so it can be rolled back.
  Every grain is now one solid dot, about 1 to 5 pixels across (measured on a still), and the
  pass that broke soft blobs into specks is gone. All 4096 grains run one rule. A grain's
  weight goes with its size: the heaviest are pulled to the bass's figure, middling ones to
  the middle register's, the lightest to the high register's, and grains between two of these
  are pulled by both. Heavy grains keep their speed longer and are thrown less; light ones
  are quick. The three registers are still read from the spectrum: the simulation runs at
  the frame rate and cannot feel the sound's own vibration, so weight replaces the split into
  classes, not the reading.
  Not judged: motion. In stills the plate is much sparser and dimmer than before: 4096 dots of
  this size cover about one pixel in a hundred, and three figures overlap, so the lines read as
  loose dotted traces. Whether that is better is the user's to say.

- **2026-12-27, bigger dots** (by Claude, asked by the user: "make the dots bigger, 2-8px"). The
  grains now run from about 2 to about 8 pixels across; they ran from 1 to 5. Nothing else
  changed. Not judged: motion.

- **2026-12-27, grains leave streaks along their lines, and the lighter grains' figures move
  more** (by Claude; the streaks are the user's idea: "stretching the sand out and aligning it
  to the frequency 'hole' so it looks like there are more particles when there really aren't".
  The user also said the dots version "kind of gets stuck with a diamond or 4-point star with a
  circle in the middle while the last one was a little more reactive"). The state before this is
  commit c316867.
  Streaks: the picture is now kept from frame to frame and fades (a tenth each frame), so each
  grain leaves a short trail where it has just been. Grains on a line are jostled along it, a
  little harder than before, so the trails lie along the line. A grain itself is still a solid
  dot; its trail is shown as fine dust.
  Stuck figure: the cause was that half the grains followed the middle and high registers,
  whose notes were read as an average over a fixed wide range and so hardly moved. Now the
  middle register's note is its strongest single place, and both registers are fitted to the
  range heard in the last twenty seconds and followed twice as fast, as the bass already was.
  More of the grains are heavy (the weights lean toward the bass).
  Not judged: motion. In stills the lines are several times fuller, and stills four seconds
  apart show different figures, though a ring in the middle with crossings beside it recurs
  in most of them.

- **2026-12-27, real mode tables and a plate that turns from square to round** (by Claude, asked
  by the user: "let's build it with the real mode tables and the circle blend". The square-to-
  round turn is the user's idea: "it should almost shift slowly between a circle and a rectangle
  so that the pattern can slowly change and be incredibly dynamic"; the user also asked whether
  the Germain-Kirchhoff plate equation was in use, and it was not). The state before this is
  commit a6cce29. The preset is now GENERATED by `unfinished/gen_nodal_lines.py`; edit that.
  Before, the figure was one formula with two wave counts that slid with the bass note, and it
  always had a ring at the middle and still lines on the diagonals. Now:
  - There are two tables of modes: 54 for a square plate and 19 for a round one. Each mode has
    its own pitch (rising as the square of its wave count, as on a plate) from about 55 Hz to
    1.9 kHz.
  - A mode is excited when the sound has more at its pitch than it has had over about the last
    twelve seconds. So a drone stops counting and a new note counts. The bass note, found to a
    fraction of a spectrum sample, counts three times over for the modes nearest it.
  - Up to three modes of each table sound at once, and the plate's shape is their mix. A new
    mode replaces the weakest sounding one only when clearly stronger, and only after that one
    has faded out, so the shape does not jump. Through a quiet passage the mix is held.
  - The plate turns from square to round and back: about a minute for the whole turn at
    middling loudness, faster when loud, stopped in silence.
  - A grain's weight now decides how much it feels each sounding mode: heavy grains the low
    modes, light grains the high ones.
  What is not real: the square modes are the usual first approximation to a free plate's (the
  leading term of Ritz's solution), not the full solution; the round modes use the far-field
  form of the Bessel function and leave out the term that matters near the rim; and the square
  figure is continued sideways (mirrored) to fill the wide window.
  Found on the way: `atan2` gives nothing in this engine (the round modes had no spokes until
  the angle was built from `atan`).
  Not judged: motion, and whether the changes of mode come too often on real music. In stills
  on the test clip the square plate gives a different figure every four seconds (rings,
  diagonals, lobed loops, arches), no longer left-right symmetric because odd modes are in the
  table. The round plate, forced fully round for a test, gave concentric rings with one line
  through the middle in every still: more alike from one still to the next than the square
  plate's figures, and with fewer spokes than hoped.
  Cost: rendering the test clip took the same time as before.

- **2026-12-27, the mode tables taken out again; the figure turns slowly instead** (by Claude,
  asked by the user: "Not a fan of this one. It looks like we're just transitioning between
  different forms, which we are, but the problem is that I can tell and I don't like it. Let's
  roll back to the previous version and see if we can slowly rotate the canvase"). The preset is
  back to commit a6cce29 (one figure per register, sliding with the note; hand-edited source
  again). The mode-table version is kept as `unfinished/Claude - Nodal Lines (mode tables,
  square to round).dream` with its generator `unfinished/gen_nodal_lines.py`.
  New: the figures turn slowly about the middle of the plate, all three together, about one
  turn in three minutes at middling loudness, and only while there is sound. The plate and the
  sand's limits do not turn; the still lines do, and the sand has to follow them. Claude chose
  to turn the figure and not the whole picture, because turning the picture would swing the
  corners of the wide plate off the screen.
  **Intent:** the user's: to break the diamond and ring that the figure keeps returning to.
  Not judged: motion, which is the whole of this change. Stills show the figure at an angle.

- **2026-12-27, the figure bends between square and round when the music changes** (by Claude,
  asked by the user: "slowly transition between square and round canvas, meaning 'pulling' the
  square edges into a circle and then pushing back to a square, morphing from one style to
  another without it seeming like it's timed - perhaps on some big change in the song, like a
  sudden beat", and, of the two ways offered, "bend only the figure"). The state before this is
  commit fe67000.
  The figure is still the one formula. The space it is drawn in is bent: a place at a given
  distance from the middle is read as if it were on a square of that size, so what were square
  lines come out round and what was round comes out with four lobes. The plate and the sand's
  limits are not bent. The bend is made in the turning figure's own frame, so it turns with it.
  It changes over (square to round or back, taking several seconds) when the music changes a
  lot: the last second or two much louder or quieter than the last twelve, or the balance of
  high against low shifted, or one moment far louder than what came before. After a change the
  new sound becomes the usual one and nothing changes for at least eight seconds.
  Not judged: motion, and the trigger. Claude could not check from stills when it fires on
  real music; the thresholds (a change of about one and a half times in loudness) are a first
  guess and are the numbers to change if it fires too often or never. Forced fully round for
  a test, the middle ring became a four-lobed loop, the diagonals bowed into arcs and the
  outer rings became rounded squares: a clear change, though it does not read plainly as
  "a round plate", because the figure's lines were not plain squares to begin with.

- **2026-12-27, the lightest grains listen lower** (by Claude, asked by the user: "I've played a
  couple of violin pieces with really high pitches and they don't move at all. Could we bump
  their pitch range down to the high-mids to low-highs?"). The lightest grains followed 2 to
  8 kHz, which is above almost all of a violin's notes (its highest are near 3.5 kHz) and
  holds only their overtones. They now follow about 1 to 5 kHz, and their note is the
  strongest single place in that range, as for the other registers, not the average. The
  middle register is narrowed to about 250 Hz to 1.3 kHz so the two overlap less. The quietest
  high sound that still counts is lower than it was (the floor went from 0.02 to 0.008).
  Not judged: real violin music; whether hiss in a quiet passage now stirs the light grains.

- **2026-12-27, the fixed specks removed: they were a fault** (by Claude, after the user showed
  specks inside the middle ring and said "I swear these dots never move"; the user had pointed
  at them before, as "the small static grains in the background", and Claude had answered that
  there was no backdrop). The user was right. The step that turns a streak into dust lit a
  cell when a number drawn for that cell was no greater than the sand there; for some cells
  the number comes out as exactly nothing, so those cells were lit with no sand on them at
  all, always the same ones. The same line was in the earlier snowflake versions.
  Checked: with every grain made invisible, the old source still lit 1788 pixels of a
  2576 by 1326 picture and the corrected one lights none.
  So what Claude said earlier about these specks was wrong: they were never the light grains,
  and the light grains "barely moving" was not the explanation.

- **2026-12-27, the light grains back on their old range** (by Claude, asked by the user: "put
  the light grains back to the old pitch range"). The change two entries above is undone in
  full: the lightest grains follow about 2 to 8 kHz again, read as the average place of the
  sound there; the middle register is 250 Hz to 2 kHz again; the floor is 0.02 again. The
  lower range had been asked for to explain specks that never moved, and those turned out to
  be the fault described in the entry above this one.

- **2026-12-27, sand migrates** (by Claude, asked by the user: "we need to add a little sand
  migration so that sand doesn't get suck on the edge and always moves along the lines... the
  corners can be a bit barren after a while of playing. Normally sand would be kicked up by the
  platform being pushed by the bass, but in this case we don't have that happening"). The state
  before this is commit 03525ce. Three things:
  - Kicked up: on each bass hit a few grains in a hundred are thrown a tenth to a third of the
    plate's height in a random direction, and fly there over a fraction of a second; a trickle
    are thrown the rest of the time while there is sound. Where they land they are pulled to
    the nearest line, so sand spreads back into places that had emptied.
  - Off the rim: a grain lying against the edge is thrown about fifteen times as often, and
    back toward the middle.
  - Along the lines: each grain drifts steadily along its line while there is sound (about
    a fiftieth of the plate's height a second at middling loudness), half the grains one way
    and half the other.
  Not judged: motion, which is all of this; and whether the corners fill again over minutes,
  which a forty-second test clip cannot show. Stills still show clear lines, so the kicking
  does not scatter the figure.

- **2026-12-27, back to the snowflake sand, with the turn and the bend** (by Claude, asked by the
  user: "I liked the snowflake version better that we stashed earlier. The changes that I would
  make to it are slow rotation from this version and the circular pattern implementation. This
  version is true to the audio, but it's not as dynamic as the last version, thus not as cool").
  The source is commit 9eb8d31 again (3072 soft pinches of bass sand broken into grains, 1024
  small specks for the middle and high registers, no streaks, no weights, no migration), with
  three things carried over from the dots version: the figure turns slowly while there is
  sound; it bends between square and round when the music changes a lot; and the fault that
  lit some cells with no sand on them is corrected here too. The dots version as it last stood
  is commit 1da87e7 and is also kept as `unfinished/Claude - Nodal Lines (real dots with
  weight, streaks, migration).dream`.
  Commit 9eb8d31 already has the sand jostled along its line and the stronger pull on stranded
  sand. Not carried over from the dots version, because the user did not ask for them: the
  streaks, the weights, and sand kicked up by the bass.
  Not judged: motion. Stills show the figure at changing angles and, later in the clip, with
  rounded-square loops where the bend has come on.

- **2026-12-27, the specks move more, and the snowflakes are a little smaller** (by Claude, asked
  by the user: "Let's get those smaller circles moving a little more by changing their pitch
  once again. Then they'll settle into the pitch ranges. Also, let's make the snowflakes a tiny
  bit smaller"). The specks' registers are lowered as was tried on the dots version: the middle
  one is about 250 Hz to 1.3 kHz and the high one about 1 to 5 kHz (they were 250 Hz to 2 kHz
  and 2 to 8 kHz). Each register's note is now its strongest single place, fitted to the range
  heard in the last twenty seconds and followed twice as fast, so the specks' figures move
  about as much as the bass's and rest when the note holds. The specks are also pulled harder
  where the plate's slope is shallow, as the bass sand already was, and quieter high sound
  counts (floor 0.008, was 0.02). The bass pinches are about a seventh smaller.
  Not judged: motion; whether hiss in a quiet passage now stirs the specks.

- **2026-12-27, the sand keeps moving further into a fade-out** (by Claude, after the user asked
  "Is there a minimum volume that the dots are allowed to move with? I noticed that they stop
  early as the song is fading out"). There was: each register counted as silent below 8 % of the
  loudest it had been lately, and "lately" was forgotten by half every thirty seconds, so a
  fade passed under the line while plenty could still be heard. Now the line is 2.5 % and the
  loudest-lately is forgotten by half every twelve seconds. The fixed floors under those
  measures are unchanged, so true silence still stops the sand.
  Not judged: real fade-outs; whether very quiet noise between tracks now moves the sand.

- **2026-12-27, the line for silence lowered to 1 % (a trial)** (by Claude, after the user asked
  "What happens if we lower it down to 1%?"). Was 2.5 %; the state before is commit 51bc4da.
  Not judged: anything; this is for the user to try on real music.

- **2026-12-27, the line for silence lowered to 0.1 %** (by Claude, asked by the user: "1% is
  nice, but the fadeout of Walking on Sunshine goes to the very end. What if we set it to
  something super small like 0.1%?"). Found while doing it: a second gate stopped the pull on
  the sand whenever a register's strength was under 2 %, and since strength is loudness times
  how far above the line it is, that gate, not the line, was what stopped the sand at about
  6 % of the recent loudest. That gate is now at 0.002 %, so the line is the real limit.
  Not judged: anything; whether noise in pauses and between tracks now keeps the sand moving
  is for the user to say.
  Judged by the user, watching it: "this works fine. At the end as the sound fades it almost
  breathes, like it's alive. It finally settles when the music all but fades, and stops
  completely at digital silence", and it is "super responsive to sound starting, it doesn't
  lag or not move on quieter notes".

## Open questions

- Judged on stills only. The grains travelling, the change from one figure to the next, and
  whether 4 s is long enough to appreciate a figure on real music are for the user to say.
- On music with a strong steady bass note and little else, the tone may sit on one figure for a
  long time; on busy music it may still change more often than wanted.
