#!/usr/bin/env python3
"""Writes src/Claude - Waltz in Galactic Time.dream. The four star shapes share one piece of
code; only the galaxy (which core is home), the tilt of its disc and its colours differ.
Run from presets/dreams:  python3 tools/gen_waltz.py"""
import math

HEAD = r'''// Claude - Waltz in Galactic Time
//
// Two galaxies that fall together, pass through each other and part, again and again, to the
// music. The user's idea, grown from Claude's of a single galaxy. See notes/Waltz in Galactic Time.md.
// THIS FILE IS WRITTEN BY tools/gen_waltz.py. Change that, not this.
//
// Each galaxy is one heavy core. The cores orbit each other; their middle stays at the centre of
// the picture, so one core is at (q1, q2)/2 and the other at minus that. 4096 stars each feel
// both cores. Star i of shape s keeps, at gmegabuf(100000 + s*10240 + field*1024 + i):
//   fields 0-2 its place, 3-5 its speed, 6 a mark that it has been made, 7 how far from its core
//   it began, 8 its brightness.
// Distances are in window heights. The pull of a core at distance d is 0.0625*d/(d*d + 0.0012),
// which makes everything round it circle at about 0.25 a second whatever the distance, as stars
// in real galaxies do.
//
// q1 q2 from one core to the other   q3 q4 how fast that is changing   q5 the time step
// q6 how strongly stars are drawn home   q7 a bass hit, fading   q8 how close the cores are (0 far, 1 touching)
// q15 q16 the change of a core's speed this frame that was not gravity
// q9 window height over width   q11 the mark   q12 a shove just given, fading   q13 liveliness   q14 a clock

[settings]
fDecay=1.000
fGammaAdj=1.000
bTexWrap=0
zoom=1.000
rot=0.000
warp=0.000

[per_frame_init]
mark = 0.004; vols = 0; vsm = 0; pres = 0; since = 1; sinceb = 1; hps = 0; vib = 0; live = 0;
rx = 0.90; ry = 0; rvx = 0; rvy = 0.354;
pulse = 0; shove = 0; clock = 0;

[per_frame]
dt = 1/max(fps, 15);
clock = clock + dt; clock = if(above(clock, 6283.18), clock - 6283.18, clock);

// True volume from the raw waveform (wave 0).
vol = reg44/max(reg45, 1);
reg44 = 0; reg45 = 0;
vols = vols + (vol - vols)*0.03;
vsm = vsm + (vol - vsm)*0.08;
mark = max(max(mark*pow(0.5, dt/40), vsm), 0.004);
lvl = min(vsm/mark, 1.2);
sound = above(lvl, 0.02);
pres = pres + (sound - pres)*min(dt*2.5, 1);

// Beats, and how lively the music is.
hit = max(max(bass/1.28, mid/1.30), max(treb/1.38, vol/max(vols*1.55, 0.0001)));
since = since + dt;
beat = above(hit, 1)*above(since, 0.25)*above(lvl, 0.05);
since = if(beat, 0, since);
hps = hps + (beat/dt - hps)*min(dt/3, 1);
vw = min(max((hps - 0.6)/2.0, 0), 1)*pres;
vib = vib + (vw - vib)*min(dt/if(above(vw, vib), 2, 4), 1);
lw = min(lvl, 1)*pres*(0.30 + 0.70*vib);
live = live + (lw - live)*min(dt/if(above(lw, live), 2.0, 3.5), 1);

// Bass hits.
sinceb = sinceb + dt;
bhit = above(bass, 1.22)*above(sinceb, 0.28)*above(lvl, 0.05);
sinceb = if(bhit, 0, sinceb);
pulse = max(pulse*pow(0.5, dt/0.12), bhit);
shove = shove*pow(0.5, dt/0.20);

// Galactic time runs faster for livelier music.
sdt = min(dt*(0.25 + 1.5*live), 0.04);

// The two cores. Each pulls the other.
r2 = rx*rx + ry*ry;
r = sqrt(r2) + 0.0001;
pull = -0.125/(r2 + 0.0064);
rvx = rvx + rx*pull*sdt; rvy = rvy + ry*pull*sdt;
// Everything from here to the end of this part is not gravity. Whatever it does to a core is
// done to that core's stars as well (q15, q16), so that a galaxy is moved whole.
gvx = rvx; gvy = rvy;
// Lively music takes away their sideways motion, so that they fall at each other; calm music
// gives it back, so that they circle far apart.
turn = rx*rvy - ry*rvx;
want = 0.32 - 0.27*min(live*1.6, 1);
give = (want - turn)*min(sdt*0.45, 1)/max(r2, 0.01);
rvx = rvx - ry*give; rvy = rvy + rx*give;
// A bass hit shoves them together, while they are falling or about to (a shove while they
// were flying apart would only slow the dance). The speed gained carries them farther apart
// after they have passed through.
vr = (rx*rvx + ry*rvy)/r;
push = bhit*above(r, 0.38)*below(vr, 0.06)*above(vr, -0.60)*(0.10 + 0.12*min(max(bass - 1.2, 0), 1));
rvx = rvx - rx/r*push; rvy = rvy - ry/r*push;
// A bass hit while they are in each other's arms flings them apart, so that they do not
// settle into a huddle while the music is still going.
fling = bhit*below(r, 0.38)*above(vr, -0.15)*below(vr, 0.30)*(0.26 + 0.20*min(live*1.6, 1));
rvx = rvx + rx/r*fling; rvy = rvy + ry/r*fling;
shove = max(shove, above(push + fling, 0));
// They are held inside the picture, and slowly lose speed.
// (The window is wide and the dance is seen from one side, so they may go farther apart across
// the picture than up and down it.)
ex = rx; ey = ry*3.2;
el = sqrt(ex*ex + ey*ey) + 0.0001;
vo = (ex*rvx + ey*rvy)/el;
brake = above(sqrt(rx*rx + ry*ry*3.2), 1.10)*above(vo, 0)*min(sdt*6, 1)*vo;
rvx = rvx - ex/el*brake; rvy = rvy - ey/el*brake;
slow = 1 - sdt*0.05;
rvx = rvx*slow; rvy = rvy*slow;
sp = sqrt(rvx*rvx + rvy*rvy);
cap = min(1, 0.95/max(sp, 0.0001));
rvx = rvx*cap; rvy = rvy*cap;
q15 = (rvx - gvx)*0.5; q16 = (rvy - gvy)*0.5;
rx = rx + rvx*sdt; ry = ry + rvy*sdt;

q1 = rx; q2 = ry; q3 = rvx; q4 = rvy; q5 = sdt;
q6 = 0.03 + 0.55*(1 - min(live*1.8, 1));
q7 = pulse; q8 = exp(-r/0.22);
q9 = min(aspectx, aspecty)/max(aspectx, aspecty);
q11 = 1; q12 = shove; q13 = live; q14 = clock;

// Wave 0 draws nothing; it measures the true volume.
[wave0]
samples=128
bSpectrum=0
bAdditive=1

[wave0_per_point]
reg44 = reg44 + abs(value1) + abs(value2);
reg45 = reg45 + 1;
x = -1; y = -1; a = 0;
'''

SHAPE = r'''
[shape{S}]
sides=6
additive=1
num_inst=1024

[shape{S}_per_frame]
// 1024 stars of the {NAME} galaxy. Its disc is tilted: (e1, e2) lie in the disc, n stands out of it.
i = instance; b = {BASE};
sdt = q5;
cx = {SG}*q1*0.5; cy = {SG}*q2*0.5; cvx = {SG}*q3*0.5; cvy = {SG}*q4*0.5;
// A star not yet made is put on a round orbit in the disc, crowded toward the middle.
loop(1 - equal(gmegabuf(b + 6144 + i), q11),
  u = rand(10000)*0.0001;
  aa = min(0.014 - 0.062*log(1 - u*0.985), 0.27);
  fi = rand(6283)*0.001;
  vc = 0.25*aa/sqrt(aa*aa + 0.001225);
  lx = aa*cos(fi); ly = aa*sin(fi); lz = (rand(2001) - 1000)*0.000010;
  lvx = -vc*sin(fi); lvy = vc*cos(fi);
  gmegabuf(b + i) = cx + lx*{E1X} + ly*{E2X} + lz*{NX};
  gmegabuf(b + 1024 + i) = cy + lx*{E1Y} + ly*{E2Y} + lz*{NY};
  gmegabuf(b + 2048 + i) = lx*{E1Z} + ly*{E2Z} + lz*{NZ};
  gmegabuf(b + 3072 + i) = cvx + lvx*{E1X} + lvy*{E2X};
  gmegabuf(b + 4096 + i) = cvy + lvx*{E1Y} + lvy*{E2Y};
  gmegabuf(b + 5120 + i) = lvx*{E1Z} + lvy*{E2Z};
  gmegabuf(b + 6144 + i) = q11;
  gmegabuf(b + 7168 + i) = aa;
  gmegabuf(b + 8192 + i) = 0.35 + rand(1000)*0.00065);
px = gmegabuf(b + i); py = gmegabuf(b + 1024 + i); pz = gmegabuf(b + 2048 + i);
vx = gmegabuf(b + 3072 + i); vy = gmegabuf(b + 4096 + i); vz = gmegabuf(b + 5120 + i);
// The pull of its own core, and of the other.
dx = px - cx; dy = py - cy;
f1 = -0.0625/(dx*dx + dy*dy + pz*pz + 0.001225);
ox = px + cx; oy = py + cy;
f2 = -0.0625/(ox*ox + oy*oy + pz*pz + 0.001225);
vx = vx + (dx*f1 + ox*f2)*sdt + {SG}*q15; vy = vy + (dy*f1 + oy*f2)*sdt + {SG}*q16; vz = vz + (pz*f1 + pz*f2)*sdt;
// Drawn home: toward a round orbit in its own disc, and back from far away.
h = dx*{NX} + dy*{NY} + pz*{NZ};
gx = dx - h*{NX}; gy = dy - h*{NY}; gz = pz - h*{NZ};
rho = sqrt(gx*gx + gy*gy + gz*gz) + 0.0001;
vc = 0.25*rho/sqrt(rho*rho + 0.001225)/rho;
k = min(q6*sdt, 1);
vx = vx + (cvx + ({NY}*gz - {NZ}*gy)*vc - vx)*k;
vy = vy + (cvy + ({NZ}*gx - {NX}*gz)*vc - vy)*k;
vz = vz + (({NX}*gy - {NY}*gx)*vc - vz)*k;
back = (max(rho - 0.28, 0)/rho*2.5 )*k;
vx = vx - gx*back - {NX}*h*k*3; vy = vy - gy*back - {NY}*h*k*3; vz = vz - gz*back - {NZ}*h*k*3;
px = px + vx*sdt; py = py + vy*sdt; pz = pz + vz*sdt;
gmegabuf(b + i) = px; gmegabuf(b + 1024 + i) = py; gmegabuf(b + 2048 + i) = pz;
gmegabuf(b + 3072 + i) = vx; gmegabuf(b + 4096 + i) = vy; gmegabuf(b + 5120 + i) = vz;
// Seen from above and to one side.
sy = py*0.64 - pz*0.77;
sc = 1/(1 + (py*0.77 + pz*0.64)*0.22);
x = 0.5 + px*sc*q9*1.25; y = 0.5 + sy*sc*1.25;
t = min(gmegabuf(b + 7168 + i)/0.20, 1);
br = gmegabuf(b + 8192 + i);
rad = (0.0048 + 0.0050*br*br)*sc;
ang = 0;
lit = min(br*(0.50 + 0.28*q7 + 0.35*q8), 1);
r = min({IR} + ({OR} - {IR})*t + 0.35*q8, 1); g = min({IG} + ({OG} - {IG})*t + 0.30*q8, 1); b = min({IB} + ({OB} - {IB})*t + 0.25*q8, 1);
a = lit;
r2 = r; g2 = g; b2 = b; a2 = 0;
border_a = 0;
'''

TAIL = r'''
[warp]
shader_body
{
    // A short afterglow, so that moving stars leave a trace.
    ret = max(tex2D(sampler_main, uv).xyz*0.60 - 0.003, 0.0);
}

[comp]
float hash21(float2 p)
{
    float3 q = frac(float3(p.x, p.y, p.x)*0.1031);
    q += dot(q, q.yzx + 33.33);
    return frac((q.x + q.y)*q.z);
}

// Where a core is seen in the picture.
float2 seen(float2 p)
{
    float sc = 1.0/(1.0 + p.y*0.77*0.22);
    return float2(p.x, p.y*0.64)*sc*1.25;
}

shader_body
{
    float2 c = float2((uv.x - 0.5)/q9, uv.y - 0.5);
    c.y = -c.y;
    float3 stars = tex2D(sampler_main, uv).xyz;
    float3 col = stars*1.1 + GetBlur1(uv)*0.55 + GetBlur2(uv)*(0.45 + 0.6*q8) + GetBlur3(uv)*0.45;

    // The far sky: a few faint fixed stars.
    float2 cell = floor(uv*float2(260.0, 260.0*q9));
    float far = step(0.9965, hash21(cell));
    col += float3(0.55, 0.60, 0.75)*far*(0.25 + 0.5*hash21(cell + 7.0));

    // The two cores: a warm bulge of old stars each.
    float2 ca = seen(float2(q1, q2)*0.5);
    float2 cb = seen(float2(q1, q2)*-0.5);
    float da = length(c - ca);
    float db = length(c - cb);
    float swell = 1.0 + 0.35*q7 + 0.9*q8;
    col += float3(1.00, 0.80, 0.50)*(exp(-da*da/0.0009)*0.55 + exp(-da/0.06)*0.14)*swell;
    col += float3(1.00, 0.88, 0.66)*(exp(-db*db/0.0009)*0.55 + exp(-db/0.06)*0.14)*swell;
    // The shove of a bass hit: both cores flare.
    col += float3(0.8, 0.85, 1.0)*q12*(exp(-da/0.035) + exp(-db/0.035))*0.5;

    col = col/(1.0 + 0.55*col);
    float2 vg = uv - 0.5;
    col *= 1.0 - 0.6*dot(vg, vg);
    ret = col;
}
'''

def f(v): return "%.5f" % v

def basis(kind, t):
    c, s = math.cos(t), math.sin(t)
    if kind == "x":   # tilted about the x axis
        e1, e2, n = (1, 0, 0), (0, c, s), (0, -s, c)
    else:             # tilted about the y axis
        e1, e2, n = (c, 0, s), (0, 1, 0), (-s, 0, c)
    return e1, e2, n

GAL = [
    dict(NAME="gold and blue", SG="1", kind="x", tilt=0.50, inner=(1.00, 0.80, 0.50), outer=(0.55, 0.72, 1.00)),
    dict(NAME="pale gold and sea-green", SG="-1", kind="y", tilt=-0.75, inner=(1.00, 0.88, 0.66), outer=(0.42, 0.95, 0.80)),
]

out = HEAD
for s in range(4):
    g = GAL[s // 2]
    e1, e2, n = basis(g["kind"], g["tilt"])
    d = dict(S=s, NAME=g["NAME"], SG=g["SG"], BASE=100000 + s*10240,
             E1X=f(e1[0]), E1Y=f(e1[1]), E1Z=f(e1[2]), E2X=f(e2[0]), E2Y=f(e2[1]), E2Z=f(e2[2]),
             NX="(%s)" % f(n[0]), NY="(%s)" % f(n[1]), NZ="(%s)" % f(n[2]),
             IR=f(g["inner"][0]), IG=f(g["inner"][1]), IB=f(g["inner"][2]),
             OR=f(g["outer"][0]), OG=f(g["outer"][1]), OB=f(g["outer"][2]))
    out += SHAPE.format(**d)
out += TAIL
open("src/Claude - Waltz in Galactic Time.dream", "w").write(out)
print("written")
