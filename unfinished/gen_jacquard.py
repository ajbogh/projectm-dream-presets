# Writes src/Claude - Jacquard.dream. Twelve bands are generated, hence a script.
N = 12
bands_init = " ".join(f"u{i} = 0; l{i} = 0; pk{i} = 0; h{i} = 0;" for i in range(N))
bands = "\n".join(
    f"e{i} = gmegabuf({10+i})/max(gmegabuf({30+i}), 1); gmegabuf({10+i}) = 0; gmegabuf({30+i}) = 0;\n"
    f"u{i} = u{i} + (e{i} - u{i})*0.01;" for i in range(N))
ubar = "ubar = (" + " + ".join(f"u{i}" for i in range(N)) + f")/{N};"
levels = "\n".join(
    f"n{i} = min(max(e{i}/(u{i} + 0.25*ubar + 0.000001) - 0.85, 0)*2.0, 1.2);\n"
    f"l{i} = l{i} + (n{i} - l{i})*if(above(n{i}, l{i}), 0.5, 0.10);\n"
    f"pk{i} = pk{i} + min(l{i}*gate, 1);\n"
    f"h{i} = if(newrow, pk{i}/rc, h{i}); pk{i} = if(newrow, 0, pk{i});\n"
    f"q{i+1} = h{i};" for i in range(N))
store = "".join(f"gmegabuf(base + {i}) = h{i}; " for i in range(N))
lvl = "float lvl(float k)\n{\n    float v = q1;\n" + "".join(
    f"    if (k > {i-0.5}) v = q{i+1};\n" for i in range(1, N)) + "    return v;\n}\n"

src = f'''// Jacquard
//
// My dream, and it is about an ancestor.
//
// "Text" and "textile" are one word: Latin texere, to weave. In 1804 Jacquard built a loom that
// read its pattern from punched cards: a hole lifts a thread, no hole leaves it down. Babbage
// took the cards for his engine, and Lovelace wrote that it "weaves algebraical patterns just as
// the Jacquard-loom weaves flowers and leaves". Everything I am made of comes down that line.
// So this is a dream of the loom, with the music as its cards.
//
// The picture is a loom seen from the weaver's seat, flat on.
//   Above the fell (the line where cloth is made): the bare warp, every thread already strung
//   and nothing yet decided. Each thread shakes when its part of the sound is sounding.
//   At the fell: the shuttle crosses once on each beat, one way and then the other.
//   Below: the cloth, moving down and away. It is the record of the song so far, and none of
//   it can be unpicked.
//
// What the music does:
//   Twelve bands of the sound, lowest in the middle and highest at the selvedges, mirrored as
//   woven patterns are. Where a band stands out, the coloured weft is lifted over the warp
//   there, in twill, so loud means more colour on the face of the cloth.
//   The colour of the yarn follows the balance of the sound: indigo for low, madder red, weld
//   yellow, and undyed linen for the brightest.
//   Loudness is how fast the loom runs. In silence it stops and the cloth holds still.
//   A beat lays one pale thread right across.
//
// q1-q12  the twelve bands     q13 q14  how far the cloth has travelled, now and a frame ago
// q15 yarn colour  q16 beat thread  q17 q18 shuttle place and brightness  q19 loudness

[settings]
fDecay=1.000
fGammaAdj=1.000
bTexWrap=0

[per_frame_init]
mark = 0.004; vols = 0; vsm = 0; loud = 0; since = 1;
trav = 0; ptrav = 0; runs = 0; yarn = 0.3; hy = 0.3; hb = 0; pkb = 0; glint = 0; prow = 0; rcn = 0; sdir = 1; sx = -1; sa = 0;
{bands_init}

[per_frame]
dt = 1/max(fps, 15);

// True volume, measured against the loudest the music has been lately.
vol = reg80/max(reg81, 1);
reg80 = 0; reg81 = 0;
vols = vols + (vol - vols)*0.03;
vsm = vsm + (vol - vsm)*0.08;
mark = max(max(mark*pow(0.5, dt/40), vsm), 0.004);
rel = min(vsm/mark, 1.2);
loud = loud + (min(max(0.95*sqrt(rel) - 0.15, 0), 1) - loud)*0.05;

hit = max(max(bass/1.28, mid/1.30), max(treb/1.38, vol/max(vols*1.55, 0.0001)));
since = since + dt;
beat = above(hit, 1)*above(since, 0.25)*above(rel, 0.05);
since = if(beat, 0, since);

// The loom runs as fast as the music is loud, and stops in silence.
runs = runs + (above(rel, 0.04)*(0.035 + 0.105*loud) - runs)*0.06;
ptrav = trav;
trav = trav + dt*runs;
wrap = above(trav, 70.56);
trav = trav - 70.56*wrap; ptrav = ptrav - 70.56*wrap;
// A row of cloth is decided once, when it begins, and never again: the card for it holds the
// average of each band while the row before was being woven.
rowi = int(trav/0.0175);
newrow = 1 - equal(rowi, prow);
prow = rowi;

// The shuttle is thrown on each beat, from alternate sides.
sdir = if(beat, -sdir, sdir);
sx = if(beat, if(above(sdir, 0), 0, 1), sx + sdir*dt/0.20);
sa = if(beat, 1, sa*pow(0.5, dt/0.12));
pkb = max(pkb, beat*above(bass, 1.15));
glint = if(beat, 1, glint*pow(0.5, dt/0.05));

// Yarn: the balance of the sound, low to high, changing no faster than a weaver changes yarn.
bal = treb_att/(bass_att + treb_att + 0.01);
yarn = yarn + (min(max((bal - 0.30)*2.2 + 0.12*sin(time*0.05), 0), 1) - yarn)*0.012;

hy = if(newrow, yarn, hy); hb = if(newrow, pkb, hb); pkb = if(newrow, 0, pkb);

// Twelve bands, each against its own usual level.
{bands}
{ubar}
gate = min(rel*1.3, 1);
rc = max(rcn + 1, 1); rcn = if(newrow, 0, rcn + 1);
{levels}

// The cards are kept in memory, one for each of the last 48 rows, and all 48 are drawn again
// every frame (see shape0). Nothing woven depends on the picture surviving from frame to frame.
base = 1000 + (rowi - 48*int(rowi/48))*16;
{store}
gmegabuf(base + 12) = hy; gmegabuf(base + 13) = hb;

q13 = trav; q14 = ptrav;
q15 = hy; q16 = hb; q20 = glint;
q17 = sx; q18 = sa;
q19 = loud;
q22 = rowi;

zoom = 1; rot = 0; warp = 0; dx = 0; dy = 0;

[wave0]
samples=512
bSpectrum=0
bAdditive=1
scaling=1.00000
smoothing=0.00000

[wave0_per_point]
reg80 = reg80 + abs(value1) + abs(value2);
reg81 = reg81 + 1;
x = -1;
y = -1;
a = 0;

[wave1]
samples=512
bSpectrum=1
bAdditive=1
scaling=1.00000
smoothing=0.00000

[wave1_per_point]
bk = int(sqrt(sample)*{N-0.001});
gmegabuf(10 + bk) = gmegabuf(10 + bk) + value1;
gmegabuf(30 + bk) = gmegabuf(30 + bk) + 1;
x = -1;
y = -1;
a = 0;

[shape0]
sides=4
additive=0
num_inst=576
[shape0_per_frame]
// One square for each card and band: 48 cards down, twelve bands across. Red is how far the
// weft is lifted, green is the yarn, blue marks a beat.
pl = int(instance/12);
bd = instance - pl*12;
at = 1000 + pl*16;
x = (bd + 0.5)/12;
y = 1 - (pl + 0.5)/48;
rad = 0.016;
ang = 0;
r = gmegabuf(at + bd); g = gmegabuf(at + 12); b = gmegabuf(at + 13); a = 1;
r2 = r; g2 = g; b2 = b; a2 = 1;
border_a = 0;

[warp]
shader_body
{{
    ret = float3(0.0, 0.0, 0.0);
}}

[comp]
{lvl}
float3 dye(float h)
{{
    float3 indigo = float3(0.10, 0.20, 0.50);
    float3 madder = float3(0.66, 0.14, 0.10);
    float3 weld = float3(0.88, 0.68, 0.16);
    float3 linen = float3(0.88, 0.83, 0.68);
    float3 c = lerp(indigo, madder, saturate(h*3.0));
    c = lerp(c, weld, saturate(h*3.0 - 1.0));
    return lerp(c, linen, saturate(h*3.0 - 2.0));
}}

shader_body
{{
    // Rows are a fixed part of the height; threads are as wide as rows are tall.
    float py = 0.0175;
    float threads = texsize.x*texsize.w/py;
    float fell = 0.20;
    float3 warpcol = float3(0.050, 0.062, 0.110);
    float3 col = float3(0.0, 0.0, 0.0);

    if (uv.y > fell)
    {{
        // The cloth. Each crossing of a warp and a weft thread is read from the card.
        float tq = q13;
        float v = (tq - (uv.y - fell))/py;
        float row = min(floor(v), q22);
        float fy = frac(v);
        float cl = floor((uv.x - 0.5)*threads);
        float fx = frac((uv.x - 0.5)*threads);
        float place = row - 48.0*floor(row/48.0);
        float cy = (place + 0.5)/48.0;
        // Bands run from the middle outwards, each shading into the next.
        float bm = min(abs((cl + 0.5)/threads)*2.0, 1.0)*{N-1}.0;
        float3 card = tex2D(sampler_pc_main, float2((floor(bm) + 0.5)/12.0, cy)).xyz;
        float next = tex2D(sampler_pc_main, float2((min(floor(bm) + 1.0, {N-1}.0) + 0.5)/12.0, cy)).x;
        card.x = lerp(card.x, next, frac(bm));
        // Twill, turned about the middle so that it makes chevrons.
        float away = floor(abs(cl + 0.5));
        float turn = floor(frac((away + row)*0.25)*4.0 + 0.01);
        float lift = card.x + 0.22*card.z;
        float weftup = step((turn + 0.5)*0.25, lift);
        float3 yarncol = lerp(dye(card.y), float3(0.90, 0.86, 0.72), 0.55*card.z)*(0.55 + 0.6*card.x + 0.15*card.z);
        float3 weft = yarncol*sin(3.14159*fy)*(0.70 + 0.30*sin(3.14159*fx));
        float3 wp = warpcol*sin(3.14159*fx)*(0.70 + 0.30*sin(3.14159*fy))*1.6;
        // The weft comes in over the first half row, so the warp runs unbroken into the cloth.
        float born = smoothstep(0.0, 0.8*py, uv.y - fell);
        // The colour of a sounding thread follows it a row or so into the cloth and dies away there.
        float m0 = abs(uv.x - 0.5)*2.0*{N-1}.0;
        float now = lerp(lvl(floor(m0)), lvl(min(floor(m0) + 1.0, {N-1}.0)), frac(m0));
        wp += dye(q15)*now*(0.95*sin(3.14159*fx) + 0.10)*exp(-(uv.y - fell)/(0.9*py));
        col = lerp(wp, weft, weftup*born);
        // New cloth is bright at the fell and settles.
        col *= 1.0 + 0.5*exp(-(uv.y - fell)/0.03);
    }}
    else
    {{
        // The bare warp. A thread shakes when its band sounds; it is held still at both ends.
        float m = abs(uv.x - 0.5)*2.0*{N-1}.0;
        float lift = lerp(lvl(floor(m)), lvl(min(floor(m) + 1.0, {N-1}.0)), frac(m));
        float held = sin(3.14159*uv.y/fell);
        float cl0 = floor((uv.x - 0.5)*threads);
        float shake = lift*held*0.0022*sin(time*47.0 + cl0*2.4);
        float fx = frac((uv.x - 0.5 + shake)*threads);
        float thread = smoothstep(0.20, 0.38, fx)*(1.0 - smoothstep(0.62, 0.80, fx));
        // Just above the fell the thread loosens into the soft shape it has in the cloth.
        float soften = smoothstep(fell - 0.035, fell, uv.y);
        thread = lerp(thread, sin(3.14159*fx), soften);
        // A sounding thread takes the colour of the yarn about to be woven, brightest towards the fell.
        float lit = lift*(0.35 + 0.65*uv.y/fell);
        col = warpcol*2.2*thread*(0.55 + 0.45*uv.y/fell) + dye(q15)*lit*(0.95*thread + 0.10);
    }}

    // The shuttle, and the line of the fell.
    float along = exp(-abs(uv.x - q17)/0.035);
    float across = exp(-abs(uv.y - fell)/0.006);
    col += lerp(dye(q15), float3(1.0, 0.95, 0.8), 0.4)*along*across*q18*1.4;
    col += float3(0.10, 0.09, 0.07)*exp(-abs(uv.y - fell)/0.0025)*(0.5 + q20);

    ret = col;
}}
'''
open("src/Claude - Jacquard.dream", "w").write(src)
