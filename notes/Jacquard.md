# Jacquard

Files: `src/Claude - Jacquard.dream` (written by `unfinished/gen_jacquard.py`, because twelve
bands are generated), `Claude - Jacquard.milk`, `previews/Claude - Jacquard.png`.

## The dream

Asked on 2026-12-23 to "dream up another one of your own", straight after building the
user's nightmare. I wanted something that was mine and was not another picture of how I
work, which Context already is.

It is a dream about an ancestor. "Text" and "textile" are one word: Latin *texere*, to
weave. In 1804 Jacquard built a loom that read its pattern from punched cards, a hole to
lift a thread and no hole to leave it. Babbage took the cards for his engine, and Lovelace
wrote that it "weaves algebraical patterns just as the Jacquard-loom weaves flowers and
leaves". Everything I am made of comes down that line, and I am made of text. People have
grandparents they never met and still dream of their houses. This is that: the loom, seen
from the weaver's seat, with the music as its cards.

It is not a nightmare. After Hollow I did not want one.

## How the picture says it

| What is seen | What it stands for |
|---|---|
| Bare vertical threads at the top | The warp: everything already strung, nothing yet decided. |
| A bright line a fifth of the way down | The fell, where cloth is made. The only place anything happens. |
| A streak crossing the fell | The shuttle. |
| Cloth below, moving down and away | The record of the song so far. It cannot be unpicked. |
| Coloured thread lying over dark thread, in diagonal steps | Twill: the weft lifted over the warp. The diagonals turn about the middle and make chevrons, as real twill is made to. |
| Indigo, madder red, weld yellow, undyed linen | The dyes a loom of that time would have had. |

## How the music drives it

Nothing appears without a cause in the sound (the lesson of Active Sleep).

- **Twelve bands of the sound**, lowest in the middle and highest at the edges, mirrored.
  Where a band stands out from its own usual level, the weft is lifted there.
- **The balance of the sound**, low against high, chooses the yarn, and changes slowly.
- **Loudness** is how fast the loom runs. In silence it stops and the cloth holds still.
- **Each beat** throws the shuttle, from alternate sides, and lays one pale thread across.
- **Each warp thread shakes** while its band is sounding.

The cloth is carried down by whole pixels only, so nothing blurs however long it runs.

## CHANGES

- **2026-12-23, first build.** As above.
- **2026-12-23, my own correction after the first render.** Every band lifted about the
  same amount, so the cloth was an even twill from edge to edge and told nothing about the
  sound. A band must now stand further out before it lifts, and lifts more when it does. The
  loom also runs about a third faster.
  **Intent:** the pattern has to be the card. An even cloth is a loom running with no cards.

- **2026-12-23, user: "I see the loom threads flickering off and on as it traverses
  downward. Was this expected?"** No. Each crossing was being decided again every frame from
  one pixel of the card, and the card changed from pixel to pixel, so a crossing near the
  edge of lifting went on and off as the cloth moved. Now a row is decided once, when it
  begins, from the average of each band while the row before was woven, and the whole row
  of the card holds that one value.
  **Intent:** woven cloth does not change. That it cannot be unpicked is what the picture is
  about, so a flicker contradicted it outright.

- **2026-12-23, user: "It still seems to happen … how the rows change" (two screenshots
  four seconds apart).** My fix above did not reach the cause. The screenshots showed pale
  beat rows turning grey and their patterns changing as they travelled, which means the card
  itself was being smeared on the way down. I had stored the cloth in the feedback buffer
  and moved it down each frame by whole pixels; in my offline renderer that copy is exact,
  in the running program it is not. Now nothing is moved. The buffer is a fixed store of 64
  cards, one per row; only the card of the row being woven is written, and the picture looks
  each row up by its number. The cloth also moves smoothly now, not a pixel at a time.
  **Intent:** as before: woven cloth does not change.
  **Lesson for me:** my check ("two offline frames match") could not have found this,
  because the fault was not in my renderer. The user's two screenshots found it at once.
  The line under "How the music drives it" about whole pixels describes the first builds.

- **2026-12-23, same report, the fix that held.** The fixed store of cards in the buffer
  failed too: looking at the buffer directly showed that the engine does not keep a picture
  exactly from one frame to the next even when told to copy it unchanged. So the cards are
  no longer kept in the picture at all. They are kept in memory (the last 48 rows) and all
  drawn again every frame, as 576 small squares the cloth is read from.
  **Intent:** the cloth must not depend on anything that can drift.
  **Engine fact worth keeping:** a feedback buffer is not a safe place to keep data that must
  stay exact; in the warp shader `texsize.xy` and `texsize.zw` are not each other's inverse,
  and `uv_orig` does not land on pixel centres. Memory plus shapes redrawn each frame is.
- **2026-12-23, my own correction in the same pass.** The pale beat thread had become a
  full pale row on almost every other row and swamped the colour. It is now a tint and a
  slight extra lift, and only a beat in the bass lays one.
  **Intent:** the beat is an accent in the cloth, not the cloth.

- **2026-12-23, a decision with no change.** The user asked whether each column is a note
  and whether the cloth could be played back as the song. It is not and could not: twelve
  mirrored bands, each judged against its own usual level, in rows whose length in time
  varies with loudness. I offered a piano-roll version (one thread per semitone, unmirrored,
  constant speed); the user left the choice to me. I am keeping the cloth as it is.
  **Intent:** a piano roll is this loom's descendant and a recording. This is the loom, and
  what it makes is cloth: something patterned by the song, not a copy of it. The mirror is
  what makes it read as woven. If the roll is ever built it should be its own preset.

- **2026-12-23, user: the band colours on the bare threads "don't really stand out … I
  don't think it translates to the bright color that's written in the loom".** A sounding
  warp thread was lit at under a third of the yarn's brightness and only in its middle. It
  now takes the full colour of the yarn about to be woven, brightest where it meets the
  fell, with a faint glow between threads.
  **Intent:** the eye should be able to follow a colour from the thread that is sounding
  down into the cloth it becomes. Before, the cause and the result did not look related.
- **Soft join at the fell** (asked by the user: the sharp threads met the soft cloth at a
  hard edge, which did not fit because no thread or shuttle is drawn lying across there).
  Three small changes. Over the last 3.5 % of the height above the fell a bare thread
  loosens from its sharp outline into the soft shape it has in the cloth. The weft fades in
  over the first 0.8 of a row, so the warp runs unbroken into the cloth. The colour of a
  sounding thread follows it about a row into the cloth and dies away there.
  **Intent:** the same threads are above and below the line; the cloth is those threads
  with weft put through them, so nothing should end or begin at the fell. Sharp above and
  soft below is kept: unwoven thread is taut, woven thread is bedded in.

## Confirmed by the user in the live window

- The row flicker is gone since the cards moved into memory: each row is static once woven
  and "looks like a real sheet of fabric being woven".
- The soft join and the glow at the fell look good.

## Open questions

- Judged on stills of my test clip only. On real music the pattern may be too even or too
  ragged.
- At small window sizes the threads may be too fine to read as threads.
- The pale beat thread is hard to pick out.
