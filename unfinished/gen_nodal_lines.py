#!/usr/bin/env python3
"""Writes src/Claude - Nodal Lines.dream. Run it, then build the .milk from the .dream.

The plate rings in a mix of modes taken from two tables, a square plate's and a round plate's.
See notes/Nodal Lines.md. Edit this file, not the .dream.
"""
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "src", "Claude - Nodal Lines.dream")

SQ_T, CI_T, SLOT = 1000, 2000, 5000      # gmegabuf addresses: the two tables, the six voices
BIN0, PER_S = 1.3, 0.45                  # spectrum sample of the lowest mode; samples per unit of s
KB_MAX = 44.0


def kb_of(s):
    return min(max(BIN0 + (s - 3.4)*PER_S, 1.0), KB_MAX)


def pitch_of(kb):
    return math.log(kb/1.0)/math.log(KB_MAX/1.0)


# Square plate. Mode (m, n, sign) is cos(m pi X) cos(n pi Y) + sign * cos(n pi X) cos(m pi Y), with X
# and Y running 0 to 1 across the square. This is the usual first approximation to a free square
# plate's modes (the leading term of Ritz's solution); its pitch goes as m*m + n*n. The two signs of
# a pair are split in pitch, as they are on a real plate. A pair's two signs sit next to each other
# in the table so the preset can keep both from sounding at once.
square = []
for n in range(1, 8):
    for m in range(0, n):
        if m + n < 2:
            continue
        s = m*m + n*n
        for sign, split in ((-1, 0.86), (1, 1.14)):
            kb = kb_of(s*split)
            square.append((m*math.pi, n*math.pi, sign, kb, pitch_of(kb)))
square_pairs = sorted(range(0, len(square), 2), key=lambda j: square[j][3])
square = [square[j + d] for j in square_pairs for d in (0, 1)]

# Round plate. Mode (n spokes, p rings) is J_n(k r) cos(n theta), with the Bessel function replaced
# by its far-field form and held down near the middle. t = 2p + n counts its half-waves; pitch goes
# as t*t. (A real plate's modes also carry a second, non-oscillating term near the rim; it is left
# out.)
circle = []
for t in range(2, 10):
    for n in range(0, 7):
        p2 = t - n
        if p2 < 2 or p2 % 2:
            continue
        kb = kb_of(t*t*1.07)
        circle.append((n, math.pi*(t + 0.5), n*math.pi/2 + math.pi/4, kb, pitch_of(kb)))
circle.sort(key=lambda c: c[3])


def table_init(base, modes):
    out = []
    for j, mode in enumerate(modes):
        a = base + j*8
        vals = list(mode) + [0, 0, 0]
        out.append(" ".join("gmegabuf(%d) = %.6f;" % (a + i, v) for i, v in enumerate(vals)))
    return "\n".join(out)


def family(base, count, first, twin):
    """Per-frame code for one table: how strongly each mode is excited, and which three sound."""
    slots = [SLOT + (first + i)*8 for i in range(3)]
    L = []
    L.append("j = 0;")
    L.append("loop(%d," % count)
    L.append("  ta = %d + j*8; kb = gmegabuf(ta + 3); k0 = int(kb); fr = kb - k0;" % base)
    L.append("  v = gmegabuf(300 + k0)*(1 - fr) + gmegabuf(301 + k0)*fr;")
    L.append("  dd = (kb - cen)/0.4; v = v*(1 + 2*sounding*exp(-dd*dd));")
    L.append("  fa = max(gmegabuf(ta + 5)*fall, v); gmegabuf(ta + 5) = fa;")
    L.append("  av = gmegabuf(ta + 6); av = av + (v - av)*min(dt/12, 1); gmegabuf(ta + 6) = av;")
    L.append("  gmegabuf(ta + 7) = min(max(fa/(av + 0.12*gmark) - 1.15, 0), 2);")
    L.append("  j = j + 1);")
    # The strongest mode that is not already sounding.
    used = " + ".join("equal(int(j/%d), int(gmegabuf(%d)/%d))" % (twin, s, twin) for s in slots)
    L.append("cand = -10; ce = 0; j = 0;")
    L.append("loop(%d," % count)
    L.append("  e = gmegabuf(%d + j*8 + 7);" % base)
    L.append("  ok = above(e, ce)*below(%s, 0.5);" % used)
    L.append("  cand = if(ok, j, cand); ce = if(ok, e, ce);")
    L.append("  j = j + 1);")
    # How excited each sounding mode is now; the weakest of the three.
    for i, s in enumerate(slots):
        L.append("sm = gmegabuf(%d); e%d = if(above(sm, -0.5), gmegabuf(%d + max(sm, 0)*8 + 7), -1);"
                 % (s, i, base))
    L.append("ws = if(below(e1, e0), 1, 0); ew = min(e0, e1);")
    L.append("ws = if(below(e2, ew), 2, ws); ew = min(ew, e2);")
    L.append("evict = above(ce, ew*1.3 + 0.12)*above(cand, -0.5);")
    for i, s in enumerate(slots):
        L.append("go = equal(ws, %d)*evict;" % i)
        L.append("tg = if(go, 0, max(e%d, 0)); rv = gmegabuf(%d);" % (i, s + 1))
        L.append("rv = rv + (tg - rv)*min(dt*if(above(tg, rv), 7, 2.5), 1);")
        L.append("swap = go*below(gmegabuf(%d), 0.03);" % (s + 2))
        L.append("gmegabuf(%d) = if(swap, cand, gmegabuf(%d)); gmegabuf(%d) = if(swap, 0, rv);"
                 % (s, s, s + 1))
        L.append("ta = %d + max(gmegabuf(%d), 0)*8;" % (base, s))
        L.append("gmegabuf(%d) = gmegabuf(ta); gmegabuf(%d) = gmegabuf(ta + 1); "
                 "gmegabuf(%d) = gmegabuf(ta + 2); gmegabuf(%d) = gmegabuf(ta + 4);"
                 % (s + 3, s + 4, s + 5, s + 6))
    return "\n".join(L)


def mix():
    L = []
    terms = []
    for i in range(6):
        s = SLOT + i*8
        share = "(1 - plate)" if i < 3 else "plate"
        L.append("r%d = gmegabuf(%d)*%s;" % (i, s + 1, share))
        terms.append("r%d" % i)
    L.append("total = %s;" % " + ".join(terms))
    L.append("live = above(total, 0.06);")
    for i in range(6):
        s = SLOT + i*8
        L.append("gmegabuf(%d) = gmegabuf(%d) + (r%d/max(total, 0.06) - gmegabuf(%d))*min(dt*6, 1)*live;"
                 % (s + 2, s + 2, i, s + 2))
    return "\n".join(L)


def grain(shape):
    L = []
    L.append("[shape%d]\nsides=8\nadditive=0\nnum_inst=1024\n" % shape)
    L.append("[shape%d_per_frame]" % shape)
    L.append("""// One grain of sand: a real dot with a weight. w runs from 0 (the lightest, about 2 pixels
// across) to 1 (the heaviest, about 8). The plate rings in up to six modes at once. A grain feels
// each of them more or less by its weight: heavy grains mostly the low modes, light grains the
// high ones. It is carried toward the still lines of the mix it feels. Heavy grains are slow to
// start and stop; light ones are quick and are thrown further.""")
    L.append("i = instance + %d;" % (shape*1024))
    L.append("""w = i*0.6180339; w = sqrt(w - int(w));
gx = gmegabuf(10000 + i); gy = gmegabuf(20000 + i);
vx = gmegabuf(30000 + i); vy = gmegabuf(40000 + i);
lw = max(2*w - 1, 0); hw = max(1 - 2*w, 0); mw = 1 - lw - hw;
hpos = 1 - w;
f = 0; fx = 0; fy = 0;
// The square plate's modes.
ux = gx + 0.5; uy = gy + 0.5;""")
    for i in range(3):
        s = SLOT + i*8
        L.append("""am = gmegabuf(%d)*max(1 - 1.4*abs(hpos - gmegabuf(%d)), 0.12);
pa = gmegabuf(%d); pb = gmegabuf(%d); sg = gmegabuf(%d);
cax = cos(pa*ux); sax = sin(pa*ux); cbx = cos(pb*ux); sbx = sin(pb*ux);
cay = cos(pa*uy); say = sin(pa*uy); cby = cos(pb*uy); sby = sin(pb*uy);
f = f + am*(cax*cby + sg*cbx*cay);
fx = fx - am*(pa*sax*cby + sg*pb*sbx*cay);
fy = fy - am*(pb*cax*sby + sg*pa*cbx*say);""" % (s + 2, s + 6, s + 3, s + 4, s + 5))
    L.append("""// The round plate's modes: rings and spokes about the middle.
rr = sqrt(gx*gx + gy*gy) + 0.0005; 
// (atan2 gives nothing in this engine, so the angle is built from atan.)
gxs = if(below(abs(gx), 0.00001), 0.00001, gx);
th = atan(gy/gxs) + 3.14159265*below(gxs, 0);""")
    for i in range(3, 6):
        s = SLOT + i*8
        L.append("""am = gmegabuf(%d)*max(1 - 1.4*abs(hpos - gmegabuf(%d)), 0.12)*1.6;
nn = gmegabuf(%d); kk = gmegabuf(%d); al = gmegabuf(%d);
z = kk*rr; en = z*z/(z*z + 1.5*nn*nn + 0.0001)/sqrt(sqrt(1 + z));
rv = cos(z - al)*en; dr = -kk*sin(z - al)*en;
ca = cos(nn*th); sa = sin(nn*th);
f = f + am*rv*ca;
fx = fx + am*(dr*ca*gx/rr + rv*nn*sa*gy/(rr*rr));
fy = fy + am*(dr*ca*gy/rr - rv*nn*sa*gx/(rr*rr));""" % (s + 2, s + 6, s + 3, s + 4, s + 5))
    L.append("""gq = fx*fx + fy*fy + 1.5;
shake = lw*q8 + mw*q6 + hw*q16;
draw = lw*q14 + mw*q5 + hw*q15;
mob = 1.7 - 1.3*w;
damp = 0.62 + 0.24*w;
kick = shake*(abs(f)*(5 + 14*q9*lw) + 0.5)*0.0000012*mob;
push = (1 - damp)*5*mob*draw;
vx = vx*damp - f*fx/gq*push + (rand(2001) - 1000)*kick;
vy = vy*damp - f*fy/gq*push + (rand(2001) - 1000)*kick;
// A grain lying on a line is jostled along it, so a heap spreads out down the line.
jq = lw*q17 + mw*q19 + hw*q20;
along = (rand(2001) - 1000)*0.001*jq*mob/sqrt(fx*fx + fy*fy + 0.5);
gx = gx + vx - fy*along; gy = gy + vy + fx*along;
// The rim throws sand back.
vx = if(above(abs(gx), q10*0.99), -vx*0.5, vx);
vy = if(above(abs(gy), 0.49), -vy*0.5, vy);
gx = min(max(gx, -q10*0.99), q10*0.99);
gy = min(max(gy, -0.49), 0.49);
gmegabuf(10000 + i) = gx; gmegabuf(20000 + i) = gy;
gmegabuf(30000 + i) = vx; gmegabuf(40000 + i) = vy;
x = 0.5 + gx*q11; y = 0.5 + gy;
rad = (1.5 + 4.5*w)*q18;
ang = i;
lum = 0.72 + 0.28*sin(i*12.9898);
r = lum; g = lum; b = lum; a = 1;
r2 = lum; g2 = lum; b2 = lum; a2 = 1;
border_a = 0;
""")
    return "\n".join(L)


slot_init = " ".join("gmegabuf(%d) = -10; gmegabuf(%d) = 0; gmegabuf(%d) = 0;" % (SLOT + i*8, SLOT + i*8 + 1, SLOT + i*8 + 2)
                     for i in range(6))

doc = """// Claude - Nodal Lines
//
// GENERATED by unfinished/gen_nodal_lines.py. Edit that file, not this one.
//
// The idea is the user's: sand on a plate with a speaker under it (a Chladni plate). The plate
// rings in a shape set by the sound. Sand is thrown off the parts that move and gathers on the
// lines that stay still, so the sand draws the shape of the sound. See notes/Nodal Lines.md.
//
// The plate has two tables of modes, a square plate's (%(nsq)d modes) and a round plate's (%(nci)d).
// Each mode has a pitch of its own, as on a real plate, and is excited when the sound has more at
// that pitch than it has had lately. Up to three modes of each table sound at once and the plate's
// shape is their mix; one fades out before another takes its place, so the shape never jumps. The
// plate itself turns slowly from square to round and back, faster when the music is loud.
// All the sand on screen is 4096 simulated grains, each one real dot between about 2 and 8 pixels
// across, leaving a short fading streak. A grain's weight goes with its size: heavy grains feel
// the low modes most, light grains the high ones.
//
// gmegabuf: 300.. the spectrum; %(sq)d.. and %(ci)d.. the tables (8 numbers a mode: two shape
// numbers, a third, its place in the spectrum, its pitch from 0 to 1, how loud it is, how loud it
// has been, how excited it is); %(slot)d.. the six sounding modes (8 numbers each: which mode, its
// strength, its share of the mix, three shape numbers, its pitch); 10000.. 20000.. where each grain
// is; 30000.. 40000.. how fast it moves.
// q8 bass loudness  q9 a bass hit, fading  q6 middle loudness  q16 high loudness
// q14 q5 q15 how far a heavy, middling, light grain is pulled this frame
// q17 q19 q20 jostling along the lines (heavy, middling, light)
// q10 half the plate's width in plate heights  q11 window height over width
// q12 colour of the bass note  q18 one pixel  q21 how round the plate is (0 square, 1 round)

[settings]
fDecay=1.000
fGammaAdj=1.000
bTexWrap=0
zoom=1.000
rot=0.000
warp=0.000

[per_frame_init]
bmark = 0.02; drive = 0; pulse = 0; pitch = 0.3; was = 0; lo = 3.2; hi = 3.8;
mmark = 0.02; hmark = 0.02; ml = 0; hl = 0; gmark = 0.000001; turn = 0; cen = 3;
// The square plate's modes.
%(sqinit)s
// The round plate's modes.
%(ciinit)s
// Nothing sounding yet.
%(slotinit)s
// Sand scattered evenly and at rest.
i = 0;
loop(4096, gmegabuf(10000 + i) = (rand(20001) - 10000)*0.000097; gmegabuf(20000 + i) = (rand(20001) - 10000)*0.000049; gmegabuf(30000 + i) = 0; gmegabuf(40000 + i) = 0; i = i + 1);

[per_frame]
dt = 1/max(fps, 15);

// The bass, from wave 1: how strong it is, and its note. The note is the strongest single place
// in the low part of the spectrum (to about 690 Hz; above about 340 Hz a place has to be clearly
// stronger to win), found to a fraction of a sample from its two neighbours.
be = sqrt(reg71); me = sqrt(reg73); he = sqrt(reg75);
reg71 = 0; reg73 = 0; reg75 = 0;
best = 1; k = 1; bestv = 0;
loop(16, kv = gmegabuf(300 + k)*(1 - 0.05*max(k - 8, 0)); best = if(above(kv, bestv), k, best); bestv = max(kv, bestv); k = k + 1);
la = log(max(gmegabuf(299 + best), 0.0000001));
lb = log(max(gmegabuf(300 + best), 0.0000001));
lc = log(max(gmegabuf(301 + best), 0.0000001));
bend = la - 2*lb + lc;
bmark = max(max(bmark*pow(0.5, dt/30), be), 0.02);
brel = min(be/bmark, 1);
sounding = min(max((brel - 0.08)*4, 0), 1);
cen = if(sounding, best + if(below(bend, -0.0001), min(max(0.5*(la - lc)/bend, -0.5), 0.5), 0), cen);

// The plate's colour follows the bass note, fitted to the range of notes heard lately.
lo = if(sounding, min(lo + (cen - lo)*min(dt/20, 1), cen), lo);
hi = if(sounding, max(hi + (cen - hi)*min(dt/20, 1), cen), hi);
target = min(max((cen - (lo + hi)*0.5)/max(hi - lo, 0.6) + 0.5, 0), 1);
pitch = pitch + (target - pitch)*min(dt*9, 1)*sounding;

// How hard the bass shakes the plate: up at once, down over a fifth of a second.
drive = max(drive*pow(0.5, dt/0.20), brel*sounding);
rise = max(brel - was, 0); was = was + (brel - was)*min(dt*12, 1);
pulse = max(pulse*pow(0.5, dt/0.10), min(rise*3, 1)*sounding);

// How loud the middle and high registers are, for shaking the lighter grains.
mmark = max(max(mmark*pow(0.5, dt/30), me), 0.02);
hmark = max(max(hmark*pow(0.5, dt/30), he), 0.02);
mr = min(me/mmark, 1); hr = min(he/hmark, 1);
mon = min(max((mr - 0.08)*4, 0), 1); hon = min(max((hr - 0.08)*4, 0), 1);
ml = ml + (mr*mon - ml)*min(dt*8, 1);
hl = hl + (hr*hon - hl)*min(dt*8, 1);

// The loudest place in the part of the spectrum the modes listen to, remembered for a while: the
// measure of what counts as sound and what as nothing.
smax = 0; k = 1;
loop(45, smax = max(smax, gmegabuf(300 + k)); k = k + 1);
gmark = max(max(gmark*pow(0.5, dt/30), smax), 0.000001);
fall = pow(0.5, dt/0.35);

// The plate turns from square to round and back. It only turns while there is sound, and faster
// the louder it is: about a minute for the whole turn at a middling loudness.
lv = max(brel*sounding, max(ml, hl));
turn = turn + dt*(0.03 + 0.16*lv)*above(lv, 0.03);
plate = 0.5 - 0.5*cos(turn);
plate = plate*plate*(3 - 2*plate);

// The square plate: how excited each mode is, and which three sound. A mode is excited by having
// more sound at its pitch than it has had over the last twelve seconds or so, so a steady drone
// stops counting and a new note does. The bass note found above counts three times over for the
// modes nearest it. A mode waiting to sound takes the place of the weakest one sounding only when
// it is clearly stronger, and only after that one has faded out.
%(sqframe)s

// The round plate, the same.
%(ciframe)s

// Each sounding mode's share of the mix. When almost nothing is excited the shares are held, so
// the figure stays as it was through a quiet passage.
%(mix)s

q8 = drive; q9 = pulse; q6 = ml; q16 = hl;
q14 = min(dt*(1.5 + 9*drive)*above(drive, 0.02), 0.5)*0.20;
q5 = min(dt*(1.5 + 9*ml)*above(ml, 0.02), 0.5)*0.20;
q15 = min(dt*(1.5 + 9*hl)*above(hl, 0.02), 0.5)*0.20;
q17 = drive*(0.012 + 0.040*pulse);
q19 = ml*0.014; q20 = hl*0.014;
q11 = min(aspectx, aspecty)/max(aspectx, aspecty);
q10 = 0.5/q11;
q12 = 3.9 + pitch*3.2;
// One pixel, in the units a dot's size is given in.
q18 = 1/if(above(pixelsy, 16), pixelsy, 1326);
q21 = plate;

// Wave 0 is not used.
[wave0]
samples=8
bSpectrum=0
bAdditive=1

[wave0_per_point]
x = -1; y = -1; a = 0;

// Wave 1 draws nothing. It reads the spectrum (one sample is about 43 Hz) into gmegabuf and adds
// up the loudness of the three registers.
[wave1]
samples=512
bSpectrum=1
bAdditive=1
scaling=1.00000
smoothing=0.00000

[wave1_per_point]
k = int(sample*511 + 0.5);
gmegabuf(300 + k) = abs(value1);
reg71 = reg71 + value1*value1*below(k, 17.5);
reg73 = reg73 + value1*value1*above(k, 5.5)*below(k, 46.5);
reg75 = reg75 + value1*value1*above(k, 46.5)*below(k, 186.5);
x = -1; y = -1; a = 0;

%(shapes)s
[warp]
shader_body
{
    // Each grain leaves a fading streak where it has just been. Grains on a line are jostled along
    // it, so their streaks lie along the line and fill it in.
    float3 kept = tex2D(sampler_main, uv - 0.5*texsize.zw).xyz;
    ret = max(kept*0.90 - 0.006, 0.0);
}

[comp]
float hash21(float2 p)
{
    float3 q = frac(float3(p.x, p.y, p.x)*0.1031);
    q += dot(q, q.yzx + 33.33);
    return frac((q.x + q.y)*q.z);
}

float vnoise(float2 p)
{
    float2 i = floor(p);
    float2 f = frac(p);
    f = f*f*(3.0 - 2.0*f);
    return lerp(lerp(hash21(i), hash21(i + float2(1.0, 0.0)), f.x),
                lerp(hash21(i + float2(0.0, 1.0)), hash21(i + float2(1.0, 1.0)), f.x), f.y);
}

shader_body
{
    float2 p = float2((uv.x - 0.5)/q11, 0.5 - uv.y);

    // The plate: dark metal, lit from above the middle, with a faint brushed grain. Its colour is
    // the bass note's, and it glows a little with the bass.
    float3 tint = 0.5 + 0.5*cos(q12 + float3(0.0, 2.094, 4.188));
    float brushed = vnoise(float2(p.x*6.0, p.y*240.0))*0.5 + vnoise(float2(p.x*17.0, p.y*610.0))*0.5;
    float lamp = exp(-dot(p, p)*1.1);
    float3 plate = (float3(0.030, 0.034, 0.042) + tint*0.035)*(0.55 + 0.75*lamp)*(0.80 + 0.40*brushed);
    plate += tint*q8*(0.012 + 0.05*q9)*lamp;

    // The sand. A grain itself is solid. Its streak is shown as fine dust: each small cell shows a
    // speck or does not, by lot, more often where the streak is fresh.
    float heap = saturate(tex2D(sampler_main, uv).x);
    float2 cell = floor(uv*texsize.xy/1.6);
    float dust = step(hash21(cell), heap*0.9)*(0.45 + 0.35*hash21(cell + 3.3));
    float grain = max(smoothstep(0.38, 0.44, heap)*heap, dust);
    float3 sand = float3(0.95, 0.88, 0.72)*(0.55 + 0.60*lamp) + tint*0.06;
    float3 col = plate;
    col = lerp(col, sand, grain);

    // The plate's edge.
    float edge = smoothstep(0.500, 0.488, abs(p.y))*smoothstep(q10, q10 - 0.012, abs(p.x));
    ret = col*(0.35 + 0.65*edge);
}
""" % dict(
    nsq=len(square), nci=len(circle), sq=SQ_T, ci=CI_T, slot=SLOT,
    sqinit=table_init(SQ_T, square), ciinit=table_init(CI_T, circle), slotinit=slot_init,
    sqframe=family(SQ_T, len(square), 0, 2), ciframe=family(CI_T, len(circle), 3, 1),
    mix=mix(), shapes="\n".join(grain(n) for n in range(4)))

with open(OUT, "w") as fh:
    fh.write(doc)
print("wrote", os.path.normpath(OUT), "-", len(square), "square modes,", len(circle), "round modes")
