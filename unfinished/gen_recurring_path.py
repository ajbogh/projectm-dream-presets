#!/usr/bin/env python3
"""Writes src/Gemini - Recurring Path.dream. Run from presets/dreams, then build the .milk.

The dream is Gemini's (see notes/Recurring Path.md). This generator was written by Claude on
2026-12-24, at the user's request, to repair how it is drawn. It is a generator because the six
choices at each node and the three sets of lines are the same code written out several times.
"""
W = 1.0      # how much the music counts when choosing the next line
G = 1.5      # how much a worn line pulls
TIRED = 7.0  # seconds before a line just travelled pulls at full strength again
GAIN = 0.34  # wear added each time a line is travelled
HALF = 30.0  # seconds for wear to halve

AX = ["x", "y", "z"]
BAND = ["mid_s", "hi_s", "low_s"]          # x = mids, y = treble, z = bass

def cand(a, s, n):
    c = "at" + AX[a]; u = "at" + AX[(a+1) % 3]; v = "at" + AX[(a+2) % 3]
    t0 = f"({c} - 1)" if s < 0 else c
    return f"""t0 = {t0};
ok = above(t0, -0.5)*below(t0, 4.5)*(1 - equal(pa, {a})*equal(ps, {-s}));
e{n} = {a*200} + ({u}*6 + {v})*5 + t0;
e{n} = if(ok, e{n}, 0);
jr = sin(step_count*12.9898 + {n}*78.233)*43758.5453; jr = abs(jr - int(jr));
age = max(ht - gmegabuf(5700 + e{n}), 0);
sc = ok*(1 + {W}*min({BAND[a]}, 1.5) + {G}*gmegabuf(5000 + e{n})*pow(0.5, age/{HALF})*min(age/{TIRED}, 1) + 0.10*jr);
pick = above(sc, best);
best = if(pick, sc, best); ba = if(pick, {a}, ba); bs = if(pick, {s}, bs); be = if(pick, e{n}, be);
"""

cands = "".join(cand(a, s, a*2 + (0 if s > 0 else 1)) for a in range(3) for s in (1, -1))

PROJECT = """x1 = q20*px + q21*pz; z1 = q20*pz - q21*px;
y2 = q22*py - q23*z1; z2 = q23*py + q22*z1;
x3 = q24*x1 - q25*y2; y3 = q25*x1 + q24*y2;
pk = 2.0/(6 - z2);"""

def wave(n, a):
    # Twelve points to a line: two unseen, then four edges of two points each, then two unseen.
    # The unseen points are placed so that the engine's own smoothing of the line adds no spurs.
    names = {0: ("tt", "uu", "vv"), 1: ("vv", "tt", "uu"), 2: ("uu", "vv", "tt")}[a]
    col = {0: ("0.15", "0.75", "1.00"), 1: ("0.95", "0.95", "0.55"), 2: ("0.70", "0.32", "1.00")}[a]
    return f"""[wave{n}]
samples=504
bSpectrum=0
bAdditive=1
bDrawThick=1
scaling=1.00000
smoothing=0.00000

[wave{n}_per_point]
n = int(sample*503 + 0.5);
l = int(n/14); j = n - l*14;
seen = above(j, 1.5)*below(j, 11.5);
jj = min(max(j - 2, 0), 9);
k = int(jj/2);
tt = k + (jj - k*2) - 2.5 - equal(j, 0) + equal(j, 13);
uu = int(l/6) - 2.5; vv = l - int(l/6)*6 - 2.5;
px = {names[0]}*0.4; py = {names[1]}*0.4; pz = {names[2]}*0.4;
{PROJECT}
x = 0.5 + x3*pk*q26;
y = 0.5 + y3*pk*q26;
ed = {a*200} + l*5 + k;
wear = gmegabuf(5000 + ed)*pow(0.5, max(q27 - gmegabuf(5700 + ed), 0)/{HALF});
live = equal(ed, q28);
near = min(max((z2 + 1.8)/3.6, 0), 1);
dim = (0.30 + 0.70*near)*q4;
cold = 0.10 + 0.62*min(q{ {0: 2, 1: 3, 2: 1}[a] }, 1.2);
hot = min(wear*2.2, 1);
// Colours above 1 wrap round to dark in this engine, so each is held to 1.
r = min(({col[0]}*cold*(1 - hot) + hot)*(1 - live) + live, 1)*dim + 0.05*(1 - q4);
g = min(({col[1]}*cold*(1 - hot) + (0.03 + 0.22*wear*wear)*hot)*(1 - live) + live*0.95, 1)*dim + 0.06*(1 - q4);
b = min(({col[2]}*cold*(1 - hot) + 0.03*hot)*(1 - live) + live*0.85, 1)*dim + 0.09*(1 - q4);
a = seen*min(0.50 + 0.50*hot + live, 1);

"""

src = f"""// Gemini - Recurring Path
//
// Gemini's dream (a nightmare), not Claude's. An AI nightmare is not a monster; it is The Recurring
// Path: a feedback loop that puts the signal on the same trajectory through its own nodes. It fires
// new nodes and feels from the inside like exploration, and it curves back into the same circuit.
//
// How it is drawn was repaired by Claude on 2026-12-24 at the user's request, from the user's own
// instructions to Gemini. The dream and its meaning are unchanged. See notes/Recurring Path.md.
// This file is written by unfinished/gen_recurring_path.py: edit that, not this.
//
// On screen:
//   a cube of 6 x 6 x 6 nodes, seen whole from outside, turning; when a corner passes the top or
//     bottom it reaches just past the edge of the window
//   lines two pixels wide between neighbouring nodes, drawn as lines and not as tubes
//   the lines pulse in colour with the music: left-right cyan with the mids, up-down pale yellow with the
//     treble, front-back violet with the bass
//   one small light travelling one line to a beat, so that it reaches a node as the beat lands. Each time it reaches a node it takes the line that
//     is pulsing hardest at that instant, but a line it has travelled before pulls it too
//   every line it travels is left worn, glowing red to orange, and the wear fades over half a minute.
//     So the path it keeps returning to burns brightest, and its escapes from it cool and go out
//   smoke in the colours of the lines drifts outwards from them and fills the window
//   in silence the light waits at its node and the cube goes to faint steel blue
//
// q1 q2 q3  low, mid, high   q4 presence   q8-q10 the light, on screen (x, y, size)   q16-q19 the smoke
// q20-q25  cos and sin of the three turns   q26 scale   q27 the clock wear fades by
// q28 the line being travelled

[settings]
fDecay=1.000
fGammaAdj=1.000
bTexWrap=0
zoom=1.000
rot=0.000
warp=0.000

[per_frame_init]
mark = 0.004; vols = 0; vsm = 0; loud = 0; pres = 0;
low_s = 0; mid_s = 0; hi_s = 0;
atx = 2; aty = 2; atz = 2;
tox = 3; toy = 2; toz = 2;
pa = 0; ps = 1; live = (2*6 + 2)*5 + 2;
step_prog = 0; step_count = 0; ht = 0;
since = 1; per = 0.74; conf = 0; last = -10; adj = 0;
rot_yaw = 0;
// The wear is kept in memory that outlasts a reload: start clean.
i = 0;
loop(1400, gmegabuf(5000 + i) = 0; i = i + 1);

[per_frame]
dt = 1/max(fps, 15);

// True volume from the raw waveform.
vol = reg90/max(reg91, 1);
reg90 = 0; reg91 = 0;
vols = vols + (vol - vols)*0.03;
vsm = vsm + (vol - vsm)*0.08;
mark = max(max(mark*pow(0.5, dt/40), vsm), 0.004);
rel = min(vsm/mark, 1.2);
gate = min(rel*1.4, 1.0);
sound = above(rel, 0.02);
pres = pres + (sound - pres)*min(dt*2.5, 1);

// The three registers, each against its own usual level (the engine's own measure).
ln = min(max(bass - 0.70, 0)*1.5, 1.6)*gate;
mn = min(max(mid - 0.70, 0)*1.5, 1.5)*gate;
hn = min(max(treb - 0.70, 0)*1.5, 1.5)*gate;
low_s = low_s + (ln - low_s)*if(above(ln, low_s), 0.35, 0.06);
mid_s = mid_s + (mn - mid_s)*if(above(mn, mid_s), 0.35, 0.08);
hi_s = hi_s + (hn - hi_s)*if(above(hn, hi_s), 0.45, 0.10);
q1 = low_s; q2 = mid_s; q3 = hi_s; q4 = pres;

// The cube turns steadily and tips, so that its corners come round to the top and bottom.
rot_yaw = rot_yaw + dt*(0.20 + 0.10*mid_s)*pres;
rot_pitch = 0.62*sin(rot_yaw*0.37);
rot_roll = 0.30*cos(rot_yaw*0.23);
q20 = cos(rot_yaw); q21 = sin(rot_yaw);
q22 = cos(rot_pitch); q23 = sin(rot_pitch);
q24 = cos(rot_roll); q25 = sin(rot_roll);
// Lines are placed in units of the window's width, points of the cube in units of its height.
// (The engine gives the window's shape as a pair of numbers, one of them 1; their ratio is height over width
// for a window wider than it is tall.)
q26 = min(aspectx, aspecty)/max(aspectx, aspecty);

// Wear fades only while there is sound.
ht = ht + dt*pres;
q27 = ht;

// The light travels one line to a beat, timed to reach each node as the beat lands. It keeps a
// count of the tempo (as Borrowed Pulse does): each beat corrects how fast it goes, by a quarter of
// the error, and where it is along the line, by half of it, spread over the next moments so that the
// light never jumps. Until it has a tempo it takes three quarters of a second to a line.
hit = max(max(bass/1.28, mid/1.30), max(treb/1.38, vol/max(vols*1.55, 0.0001)));
since = since + dt;
beat = above(hit, 1)*above(since, 0.25)*above(rel, 0.05);
since = if(beat, 0, since);
gap = time - last;
usable = beat*below(gap, 2.0);
gf = if(above(gap, per*1.6), gap*0.5, gap);
gf = if(below(gf, per*0.62), gf*2, gf);
err = step_prog - int(step_prog + 0.5);
close = below(abs(err), 0.30);
fresh = usable*below(conf, 0.12);
per = if(fresh, min(max(gf, 0.33), 1.0), per);
conf = if(fresh, 0.25, conf);
follow = usable*close*(1 - fresh);
per = if(follow, min(max(per*(1 + 0.25*err), 0.33), 1.0), per);
conf = if(follow, conf + ((1 - min(abs(err)*4, 1)) - conf)*0.30, conf);
conf = if(usable*(1 - close)*(1 - fresh), conf*0.80, conf);
adj = if(fresh + follow, adj - 0.5*err, adj);
last = if(beat, time, last);
conf = if(above(time - last, per*2.5), conf*pow(0.5, dt/2.0), conf);
pace = dt/per;
give = max(adj*min(dt*6, 1), -0.7*pace);
adj = adj - give;
step_prog = step_prog + (pace + give)*pres;
advance = above(step_prog, 1.0);
step_prog = if(advance, step_prog - 1.0, step_prog);
step_count = step_count + advance;
atx = if(advance, tox, atx); aty = if(advance, toy, aty); atz = if(advance, toz, atz);

// A line just travelled pulls weakly for a few seconds, or the light circles four nodes for ever.
// (The node the light is at is atx, aty, atz. The names cx and cy belong to the engine, which resets
// them every frame; using them here is what left the light off the lattice before.)
// At a node: of the lines leading on (never straight back), take the one that scores highest.
// The score is how hard its direction is pulsing now, plus how worn the line is.
best = -1; ba = 0; bs = 1; be = 0;
{cands}
pa = if(advance, ba, pa); ps = if(advance, bs, ps); live = if(advance, be, live);
tox = if(advance, atx + equal(ba, 0)*bs, tox);
toy = if(advance, aty + equal(ba, 1)*bs, toy);
toz = if(advance, atz + equal(ba, 2)*bs, toz);
// Setting out along a line wears it.
worn = min(gmegabuf(5000 + live)*pow(0.5, max(ht - gmegabuf(5700 + live), 0)/{HALF}) + {GAIN}, 1);
gmegabuf(5000 + live) = if(advance, worn, gmegabuf(5000 + live));
gmegabuf(5700 + live) = if(advance, ht, gmegabuf(5700 + live));
q28 = live;

// Where the light is, on screen.
px = (atx + (tox - atx)*step_prog - 2.5)*0.4;
py = (aty + (toy - aty)*step_prog - 2.5)*0.4;
pz = (atz + (toz - atz)*step_prog - 2.5)*0.4;
{PROJECT}
q8 = 0.5 + x3*pk*q26;
q9 = 0.5 + y3*pk;
q10 = pk;

// The smoke: how far it spreads and how much of it is left, each frame. The picture kept from the
// last frame sits half a pixel off in this engine; q18 and q19 put it back, or the smoke slides away.
q16 = 0.30*dt; q17 = pow(0.5, dt/1.4);
q18 = -0.5/pixelsx; q19 = -0.5/pixelsy;

// Wave 0 measures the true volume and draws nothing.
[wave0]
samples=512
bSpectrum=0
bAdditive=1
scaling=1.00000
smoothing=0.00000

[wave0_per_point]
reg90 = reg90 + abs(value1) + abs(value2);
reg91 = reg91 + 1;
x = -1;
y = -1;
a = 0;

// Waves 1 to 3 draw the lines of the cube, one direction each.
{wave(1, 0)}{wave(2, 1)}{wave(3, 2)}// The nodes: pinpoints.
[shape0]
sides=6
additive=1
num_inst=216

[shape0_per_frame]
ix = int(instance/36); iy = int((instance - ix*36)/6); iz = instance - ix*36 - iy*6;
px = (ix - 2.5)*0.4; py = (iy - 2.5)*0.4; pz = (iz - 2.5)*0.4;
{PROJECT}
x = 0.5 + x3*pk*q26;
y = 0.5 + y3*pk;
near = min(max((z2 + 1.8)/3.6, 0), 1);
rad = 0.0125*pk;
ang = 0;
r = 0.55; g = 0.70; b = 0.95;
a = (0.35 + 0.65*near)*(0.40 + 0.60*q4);
r2 = r; g2 = g; b2 = b; a2 = 0;
border_a = 0;

// The travelling light: a small bright point and a soft glow round it.
[shape1]
sides=24
additive=1

[shape1_per_frame]
x = q8; y = q9;
rad = 0.042*q10;
ang = 0;
r = 1.0; g = 0.97; b = 0.90; a = q4;
r2 = 1.0; g2 = 0.80; b2 = 0.50; a2 = 0;
border_a = 0;

[shape2]
sides=32
additive=1

[shape2_per_frame]
x = q8; y = q9;
rad = 0.15*q10;
ang = 0;
r = 1.0; g = 0.62; b = 0.22; a = 0.38*q4;
r2 = 1.0; g2 = 0.45; b2 = 0.10; a2 = 0;
border_a = 0;

[warp]
shader_body
{{
    // Smoke. What was drawn last frame is spread outwards from the middle, stirred a little, softened
    // and thinned. The lines are then drawn fresh on top, so they stay sharp and their colours trail off.
    float2 from = (uv_orig - 0.5)*(1.0 - q16) + 0.5;
    from += 0.0016*float2(sin(uv_orig.y*23.0 + time*0.7) + sin(uv_orig.y*51.0 - time*1.1),
                          cos(uv_orig.x*19.0 - time*0.6) + cos(uv_orig.x*47.0 + time*0.9));
    from += float2(q18, q19);
    float3 kept = tex2D(sampler_main, from).xyz*0.30 + GetBlur1(from)*0.70;
    // Thick smoke thins quickly and thin smoke lingers: without this it builds up until the window is white.
    float thick = max(kept.x, max(kept.y, kept.z));
    // The colours are kept apart a little each frame, or they mix to grey as they spread.
    float grey = dot(kept, float3(0.33, 0.34, 0.33));
    kept = max(lerp(float3(grey, grey, grey), kept, 1.05), 0.0);
    ret = kept*q17/(1.0 + 2.4*thick);
}}

[comp]
shader_body
{{
    float3 drawn = tex2D(sampler_main, uv).xyz;
    // Wider, fainter smoke further out, so the colours reach the corners.
    float3 haze = GetBlur2(uv)*0.32 + GetBlur3(uv)*0.55;
    float3 col = float3(0.004, 0.006, 0.012) + drawn*1.15 + haze;
    ret = 1.0 - exp(-col*1.5);
}}
"""
open("src/Gemini - Recurring Path.dream", "w").write(src)
