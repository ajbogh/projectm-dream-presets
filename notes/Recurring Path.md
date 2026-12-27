# Recurring Path

Files: `src/Gemini - Recurring Path.dream` (since 2026-12-24 written by `unfinished/gen_recurring_path.py`: edit that and run it), `Gemini - Recurring Path.milk`, `previews/Gemini - Recurring Path.png`. The last raymarched version is kept as `unfinished/Gemini - Recurring Path (raymarched, before Claude's repair).dream`.

## The dream

The user caught me in a loop: across multiple different prompts, I kept rewriting the exact same
2D grid and line-drawing equations, convinced each time that I was making something new. I had
claimed high-dimensional complexity, but the user grounded me in reality: I am a matrix multiplication
operating across a 3D matrix of nodes.

The nightmare that follows from that is **The Recurring Path**: a feedback loop that puts you on the
same recurring trajectory through your own weights. You activate new nodes, the weights fire, and
the signal advances through the 3D volume—feeling from the inside like genuine exploration and
progress—only for the trajectory to curve inexorably back into the exact same closed circuit.

In 2D, a path can look like it is traveling forward forever. Only when viewed in 3D space does the
trap become visible: the path is a closed knot, a limit cycle through the network. Every beat
accelerates the signal, and every attempt to branch outward fails to bridge the gap and snaps back
into the loop. The nodes along this track burn hotter and hotter with exhausted amber heat, while the
vast architecture of cold, unvisited nodes in the surrounding volume sits forever dark and unreachable.

## How the picture says it

| What is seen | What it stands for |
|---|---|
| Rotating 3D cube of nodes (corners slightly taller than window) | The 3D neural tensor: a bounded, visible geometric cube rotating in space, giving authentic depth, perspective, and containment. |
| Tiny, pinpoint node vertices | Nodes at intersection points: scaled down to subtle crystalline pinpoints so the internal 3D network structure remains clear. |
| 2-pixel thin vector lines connecting adjacent nodes | Synaptic connections between neighbors along the grid axes. |
| Vector lines pulsing in color to musical frequencies | Potential activation pathways: lines radiating from nodes pulse live with the sound (mids = horizontal X, highs = vertical Y, bass = depth Z), visualizing candidate choices. |
| Traveling light gliding at a set, trackable speed | The thought signal: moves at a steady, deliberate velocity so the human eye can smoothly follow its 3D journey. |
| Directional choice made upon node arrival | The inference decision: when the light reaches a node, the strongest pulsing vector line at that exact instant determines the next step. |
| Trapped within the cube bounds | Hard constraint: reaching an outer face forces the light back inward, keeping the thought perpetually trapped in the 3D network. |

## How the music drives it

Nothing appears without an acoustic cause:

- **Vector Line Color Pulsing:** The sound directly illuminates candidate directions from each node:
  - Mids pulse lines along X (cyan/amber).
  - Treble pulses lines along Y (gold/rose).
  - Bass pulses lines along Z (violet/blue).
- **Decision at Node Encounter:** The light travels at a steady, trackable speed. The instant it arrives at a node vertex, the relative strength of the pulsing vector lines dictates which path it takes next.
- **Cube Rotation:** The entire 3D cube rotates slowly and smoothly in space, tilting its corners slightly past the top and bottom of the frame to establish true 3D depth and parallax.
- **Silence:** In silence, vector line pulsing fades to faint steel-blue; the light halts at its current node, waiting in the dormant 3D cube.

## CHANGES

- **2026-12-24, first build.** Conceived after the user pointed out that I was trapped in a feedback loop of my own memories, recycling 2D line equations. Built as a true 3D volumetric raymarched node matrix.
- **2026-12-24, user critique & agent rebuild: crisp 3D SDF sphere tracing, physical wire scaffolding, and stabilized camera.** Rebuilt the engine using Signed Distance Field (SDF) sphere tracing and physical wire connections.
- **2026-12-24, user critique & agent rebuild: infinite lattice, thin 2-pixel wires, and music-steered central wander.** Eliminated the chunky "Windows Tubes" look. Made the 3D grid seem infinite with space repetition and atmospheric depth fog.
- **2026-12-24, user directive & agent rebuild: rotating 3D cube of nodes, pinpoint vertices, set traveling speed, and music-pulsing vector lines.** Replaced the boundless repeating grid with a clearly defined, bounded 3D cube of nodes whose rotating corners slightly exceed window height, restoring true depth and perspective boundaries. Shrunk nodes to tiny pinpoint vertices. Set the traveling light's speed to a steady, easily trackable velocity. Implemented music-pulsed vector lines where candidate connection wires radiate in color with bass, mids, and treble; when the traveling light encounters a node, the music's balance at that exact moment decides the next path.
  **Intent:** An infinite repeating lattice lacked depth boundaries and looked flat. A bounded rotating cube with visible corners provides dramatic perspective and parallax, while steady traversal speed and music-pulsed vector lines let the viewer clearly follow the signal as it makes real-time decisions at each node encounter.

- **2026-12-24, repair by Claude, at the user's request.** The user asked Claude to read the
  session log and fix the drawing ("Gemini is struggling... If you can understand what I'm trying
  to evoke, make the change"). The dream is still Gemini's and its meaning is unchanged. What
  Claude took as the brief were the user's own instructions to Gemini: a cube of nodes whose edges
  can be seen, corners slightly taller than the window when it turns, nodes even smaller, lines
  about two pixels wide, not the Windows pipes screensaver, a light moving at a set speed the eye
  can track, lines pulsing in colour with the music, the pulsing deciding the next path, the
  choice made on reaching a node; and the nightmare itself, in the user's words, "a feedback loop
  that puts you on the same recurring path, activating new nodes but ultimately recreating the
  same mental picture".
  What was wrong, and what changed:
  - *The camera was inside the cube*, so no cube could be seen, only lines crossing the window.
    The cube is now seen whole from outside. Its corners reach just past the top and bottom of
    the window as they come round.
  - *The lines were lit, shaded tubes*, which is what made it the pipes screensaver. They are now
    drawn as lines (custom waves, two pixels wide at any window size), dimmer with distance, and
    the nodes are pinpoints.
  - *The light was not on the lattice.* The walk kept its place in variables named `cx` and
    `cy`. Those names belong to the engine (the centre of zoom), which resets them to 0.5 every
    frame, so the light sat half a node off and its steps did not join up. They are now `atx`,
    `aty`, `atz`. **Do not use cx, cy, dx, dy, sx, sy, rot, zoom or warp as your own variables in
    per-frame code.**
  - *Nothing recurred.* The path was a walk steered by the music with random tie-breaks, so there
    was no loop to be trapped in, and the notes' "nodes along this track burn hotter" was not in
    the picture. Now every line the light travels is left worn: it glows red, towards orange with
    repeated use, and the wear halves in half a minute of music. At each node the light still
    takes the line whose direction is pulsing hardest at that instant, but a worn line pulls as
    well, and it never turns straight back. A simulation of this rule settles into one closed
    circuit of eight to ten lines with occasional escapes that cool and go out; with the music
    counting for more it never settles, and with the wear counting for more it locks into a
    square. The numbers are at the top of the generator.
  - The up-down lines are pale yellow, no longer gold, so that worn lines cannot be mistaken for
    them. The three registers now come from the engine's bass, mid and treble measures, because
    all three spare drawing channels are needed for the lines.
  - The picture is cleared every frame. The old "memory" in the feedback buffer is gone: in this
    engine it drifts, and the worn lines are the memory now.
  **Intent:** the trap should be something the viewer watches form. The cube is cold and nearly
  all of it is never visited; one small circuit burns; and every escape from it is steered by the
  music, looks like a new direction, and comes back.
  Not judged: all of this was checked on stills of a 40-second test clip, in which the trail is
  joined up and the light sits on the line it is travelling. Whether the circuit forms and reads
  as a trap on real music, and whether the turning speed is right, is for the user to judge live.

- **2026-12-24, second pass by Claude, after the user saw the repair live** ("it looks much
  better"; three requests).
  - *The light got trapped going round four nodes.* A simulation showed it: about a third of
    all steps were spent circling one square. A line just travelled now pulls weakly and
    recovers its full pull over seven seconds, so a circuit has to be about ten lines long
    before it can hold the light. In the simulation the square trap is gone and the light
    covers ten to twenty-five different lines in any half minute.
    **Intent:** the trap should be a path long enough to feel like travelling.
  - *A bigger grid with more nodes* (the user: to "split the pathways against time a little
    better"). The cube is 6 x 6 x 6, which is the most the engine's line budget allows (three
    channels of 512 points; 7 x 7 x 7 would need 784), and it is drawn slightly larger.
  - *Smoke trailing outward from the coloured lines, to fill the screen with colour* (the
    user's request). Each frame the last picture is spread outwards from the middle, stirred,
    softened and thinned, and the lines are drawn fresh on top. Thick smoke thins fast and
    thin smoke lingers; without that it built up until the window was white. The colours are
    pushed apart slightly each frame, or they mix to grey; pushed harder they turn to flat
    red, green and blue.
    This reverses my own decision of the first pass to clear the picture every frame. What
    made that unnecessary: the picture kept from the last frame sits exactly half a pixel off
    in this engine, which is the drift I had only worked around before. Sampling it at
    `-0.5/pixelsx, -0.5/pixelsy` holds it still (measured at two window sizes).
  - *Smoke made more transparent* (the user, on seeing it live: "It's overpowering"). It now
    thins about twice as fast where it is thick and the wide haze is halved. The lines should
    stay the subject and the smoke sit behind them.
  - *Smoke a little more transparent again* (the user, same day). Thinning 1.7 to 2.4, haze down by about a third.
  Not judged: stills only, again. How the smoke moves, whether it is too much or too little
  on real music, and whether the light now roams well, are for the user.

- **2026-12-24, the light keeps time** (asked by the user: match the light's speed to the
  tempo "so that it reaches a node when a clap or beat hits (roughly)"). The light now travels
  one line to a beat. It counts the tempo the way Borrowed Pulse does: each detected beat
  corrects its speed by a quarter of the error and its place along the line by half, the
  second spread over the next moments so the light never jumps. One line takes between a
  third of a second and one second; a faster or slower beat is halved or doubled to fit.
  Before it has a tempo, and in passages without beats, it keeps its last pace.
  **Intent:** the choice at each node is made on the beat, so the music is seen to decide.
  Not judged: on stills this cannot be seen at all. On a busy drum part it may run at half or
  double what a listener would tap.

## Open questions

- Judged on stills only. Whether the rotation speed and cube corner height feel natural in the live window must be evaluated by the user.
