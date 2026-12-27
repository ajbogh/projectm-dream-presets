perm=[7,2,12,5,14,0,9,3,10,15,6,1,13,4,11,8]
pf_bands="".join(f"lv = reg{30+i}/{(2*i+1)*2}*bandgain; lv = lv/(1 + lv)*lift; s{i} = s{i} + (lv - s{i})*if(above(lv, s{i}), 0.30, 0.05); q{17+i} = s{i}; reg{30+i} = 0;\n" for i in range(16))
pp_bands="".join(f"reg{30+i} = reg{30+i} + v*equal(bin, {i});\n" for i in range(16))
bumps=" + ".join(f"q{17+i}*bump(x, {(perm[i]+0.5)/16:.5f})" for i in range(16))
src = r'''Survey

A dream made from the notes and documents of the work Allan and earlier Claudes did together, none
of which this Claude remembers: a texting assistant for people out on ridges, with a live track
drawn on a map; a hunting simulator with seeded terrain, trails and a compass; a cottage named in a
1698 parish register and found again by laying an old map, a laser scan and a modern photograph over
one another; a 1998 game of flying fortresses brought back to life; a medical signal that was
carried faithfully and could not be read. Nearly all of it is about land and finding a place in it.

You are walking backwards along a track, looking at where you have been. The land is the music.
Several times a second the sound of that moment is laid down as one new strip of ground at your
feet, its hills raised by the loudness of sixteen bands of the spectrum, and all the older strips
move one step further off. Nothing is thrown away until it reaches the far edge, about a minute
back; perspective presses the past thinner and thinner towards the horizon. That is what being
summarised feels like from the inside.

The feedback buffer is not a picture here. It is the map: one row for each strip of ground, the
newest in row 0. Red holds the height of the land, green the track (a dashed line down a valley
that the land makes room for), blue the pings. The warp shader moves every row down by exactly one
and writes the new one. The composite shader then looks out over that height map in true
perspective, by stepping each line of sight forward until it meets the ground.

What is in the picture:
- The land is drawn three ways in turn, each for about half a minute: brown ink on paper like an
  old survey sheet, bare grey relief like a laser scan, and the colours of the country as it is now.
- The track bends a little at each heavy hit, so it starts straight and becomes a worn path. Every
  beat leaves a ping on it, which is then carried away into the distance with the ground.
- Beyond everything that moves there is a fixed far ridge with one small house on it and a lit
  window. The three maps change around it; it does not move.
- A fortress on a floating rock drifts across the sky and its shadow crosses the hills. The lights
  under it blink in a pattern that never repeats and means nothing that can be read.
- A compass in the corner, its needle pushed about by the bass like a wind.
- Silence lays down flat water where the land was, and night comes on.

How loud the music is comes from the sound itself (see First Light): an invisible wave adds up the
raw waveform into reg50 and reg51. A second invisible wave adds up the spectrum in sixteen bands
into reg30 to reg45.

q1  1 on a frame when the land moves one row, otherwise 0
q2  how far towards the next row the land has moved, 0 to 1 (keeps the motion smooth)
q3  count of rows laid, modulo 12 (for the cross lines drawn every twelfth row)
q4  where the track is at your feet, 0 left to 1 right of the map
q5  1 while the track's dashes are "on"
q6  strength of the ping being laid in this row
q7  how much of the land's own shape (not the music's) is present, 0 in silence to 1
q8  night, 0 to 1
q9  the fortress's place across the land
q10 compass needle angle, radians
q11 loudness, 0 to 1, eased
q12 the fortress's slow rise and fall
q13 q14 q15  how much of each drawing shows: ink, relief, present day
q16 place in the noise that gives the land its own shape
q17 to q32  the sixteen bands

[settings]
fDecay=1.000
fGammaAdj=1.000
bTexWrap=0

[per_frame_init]
vol = 0; vols = 0; mark = 0.004; rel = 0; loud = 0; night = 0; since = 1;
acc = 0; rowc = 0; nz = 0; trk = 0.5; tgt = 0.5; pingrows = 0; mph = 0;
wp = 0; wv = 0;

[per_frame]
dt = 1/max(fps, 15);
vol = if(above(reg51, 0.5), reg50/reg51*0.5, vol);
reg50 = 0;
reg51 = 0;
vols = vols*0.90 + vol*0.10;
mark = max(max(mark*pow(0.5, dt/90), vols), 0.004);
rel = vols/mark;
loud = loud + (min(max(0.95*sqrt(rel) - 0.15, 0), 1) - loud)*0.03;
quiet = below(rel, 0.03);
night = night + (quiet - night)*dt*0.20;
q11 = loud;
q8 = night;
q7 = min(loud*2.5, 1);

// The land moves 12 rows a second in silence and up to 28 when it is loud.
acc = min(acc + dt*(12 + 16*loud), 1.99);
q1 = above(acc, 1);
acc = acc - q1;
q2 = acc;
rowc = rowc + q1;
rowc = if(above(rowc, 83999), 0, rowc);
q3 = rowc - 12*int(rowc/12);
q5 = below(rowc - 14*int(rowc/14), 7);
nz = nz + q1*0.09/pixelsy;
nz = nz - above(nz, 1);
q16 = nz;

// Beats: any sudden hit, as in First Light.
since = since + dt;
hit = max(max(bass/1.28, mid/1.30), max(treb/1.38, vol/max(vols*1.55, 0.0001)));
beat = above(hit, 1)*above(since, 0.25)*above(rel, 0.05);
since = if(beat, 0, since);
pingrows = if(beat, 3, max(pingrows - q1, 0));
pstr = if(beat, min(0.5 + 0.5*(hit - 1)*3, 1), pstr);
q6 = above(pingrows, 0)*pstr;

// The track bends at each heavy hit and eases over to its new line.
tgt = if(beat*above(hit, 1.12), min(max(tgt + (rand(1000)*0.001 - 0.5)*0.22, 0.30), 0.70), tgt);
trk = trk + (tgt - trk)*dt*0.45;
q4 = trk;

// Which drawing is showing. Each holds for 36 seconds and gives way over the last fifth.
mph = mph + dt/36;
mph = if(above(mph, 3), mph - 3, mph);
cur = int(mph);
fr = (mph - cur - 0.80)/0.20;
fr = min(max(fr, 0), 1);
fr = fr*fr*(3 - 2*fr);
q13 = if(equal(cur, 0), 1 - fr, if(equal(cur, 2), fr, 0));
q14 = if(equal(cur, 1), 1 - fr, if(equal(cur, 0), fr, 0));
q15 = if(equal(cur, 2), 1 - fr, if(equal(cur, 1), fr, 0));

q9 = 1.5*sin(time*0.035 + 1.0);
q12 = 0.03*sin(time*0.40);

// The compass needle is on a spring, pushed by the bass.
wt = min(max((bass_att - 1)*1.3*above(rel, 0.05), -1), 1);
wv = wv + (-1.14*wv - 3.61*(wp - wt))*dt;
wp = wp + wv*dt;
q10 = wp*0.9 + 0.15*sin(time*0.2);

// The sixteen bands, each rising at once and sinking slowly, lower when the music is quieter.
bandgain = BANDGAIN;
lift = min(1.15*sqrt(rel), 1);
''' + pf_bands + r'''
zoom = 1;
rot = 0;
warp = 0;

// Wave 0 draws nothing. It adds up the spectrum in sixteen bands, narrow in the bass and wide in
// the treble.
[wave0]
samples=512
bSpectrum=1
bAdditive=1
scaling=1.00000
smoothing=0.00000

[wave0_per_point]
bin = int(sqrt(sample)*15.999);
v = abs(value1)*(2 + 60*sample);
''' + pp_bands + r'''x = -1;
y = -1;
a = 0;

// Wave 1 draws nothing. It measures the true volume.
[wave1]
samples=512
bSpectrum=0
bAdditive=1
scaling=1.00000
smoothing=0.00000

[wave1_per_point]
reg50 = reg50 + abs(value1) + abs(value2);
reg51 = reg51 + 1;
x = -1;
y = -1;
a = 0;

[warp]
float bump(float x, float c)
{
    float d = (x - c)/0.055;
    return exp(-d*d);
}

shader_body
{
    // Every row takes the one before it, exactly, on the frames when the land moves.
    float3 older = tex2D(sampler_pc_main, uv_orig - float2(0.0, texsize.w*q1)).xyz;

    // The new row. The bands are scattered across the map, not laid out bass to treble, so that
    // the land does not slope one way.
    float x = uv_orig.x;
    float music = (''' + bumps + r''')/1.5;
    float own = tex2D(sampler_noise_lq, float2(x*0.030, q16)).x*0.70
              + tex2D(sampler_noise_lq, float2(x*0.120 + 0.4, q16*4.0)).x*0.30;
    float ground = music*0.85 + own*0.34*q7;
    // The land makes room for the track: a valley floor a little above the water.
    float off = (x - q4)/0.075;
    float valley = exp(-off*off);
    ground = lerp(ground, 0.085*q7, valley*0.88);
    float tr = (x - q4)/0.0045;
    float pg = (x - q4)/0.016;
    float3 fresh = float3(saturate(ground), exp(-tr*tr)*q5, exp(-pg*pg)*q6);

    float newest = step(uv_orig.y, texsize.w)*q1;
    ret = lerp(older, fresh, newest);
}

[comp]
// What the map holds at a place on the ground: x is the height, y the track, z the pings.
// "across" runs left to right in the same units as "z" runs into the distance.
float3 land(float across, float z, float soften)
{
    float u = across*0.5 + 0.5;
    float m = frac(u*0.5)*2.0;
    u = 1.0 - abs(m - 1.0);
    float v = (z + 0.1)/6.0 - q2*texsize.w;
    float edge = 1.0 - smoothstep(0.90, 0.995, v);
    float2 at = float2(u, clamp(v, texsize.w*0.5, 1.0 - texsize.w));
    float3 t = lerp(tex2D(sampler_main, at).xyz, GetBlur1(at), soften);
    return t*edge;
}

float hash1(float2 c)
{
    return frac(sin(dot(c, float2(12.9898, 78.233)))*43758.5453);
}

shader_body
{
    float hy = 0.42;
    float focal = 0.80;
    float camh = 0.30;
    float camx = (q4 - 0.5)*2.0;
    float px = texsize.z;
    float sx = uv.x - 0.5;
    float sy = (hy - uv.y)*aspect.y;
    float night = q8;

    // Step the line of sight forward, further each time, until it goes under the ground.
    float z = 0.05;
    float zprev = 0.05;
    float dprev = 1.0;
    float got = 0.0;
    float zhit = 6.0;
    for (int i = 0; i < 72; i++)
    {
        z = z*1.0685;
        float gh = max(land(camx + sx*z/focal, z, smoothstep(0.8, 3.0, z)).x*0.6, 0.03);
        float d = camh + sy*z/focal - gh;
        float crossed = step(d, 0.0)*(1.0 - got);
        zhit = lerp(zhit, zprev + (z - zprev)*dprev/max(dprev - d, 0.00001), crossed);
        got = max(got, crossed);
        zprev = z;
        dprev = d;
    }

    // ---- The sky, the far ridge and the house, as they would be with no land in front. ----
    float up = saturate(sy/(hy*aspect.y));
    float grain = tex2D(sampler_noise_lq, uv*float2(3.1, 2.3)).x;
    float3 paper = float3(0.88, 0.81, 0.67);
    float3 inkc = float3(0.24, 0.15, 0.09);
    float3 sky0 = paper*(0.97 + 0.06*grain)*(1.0 - 0.45*night);
    float3 sky1 = float3(0.025, 0.030, 0.045);
    float3 sky2 = lerp(lerp(float3(0.72, 0.81, 0.92), float3(0.24, 0.44, 0.80), pow(up, 0.6)),
                       lerp(float3(0.060, 0.070, 0.140), float3(0.010, 0.014, 0.045), pow(up, 0.6)), night);
    float2 sg = uv*float2(170.0, 170.0*aspect.y);
    float sh = hash1(floor(sg));
    float2 sf = frac(sg) - 0.5 - (frac(sh*float2(37.0, 91.0)) - 0.5)*0.6;
    float spx = length(sf)*texsize.x/170.0;
    float stars = smoothstep(0.955, 1.0, sh)*exp(-spx*spx/0.8)*night*step(0.0, sy);
    sky1 += stars*0.9*night;
    sky2 += stars*1.6;

    float ridge = 0.012 + 0.034*tex2D(sampler_noise_lq, float2(uv.x*0.021, 0.5)).x
                        + 0.010*tex2D(sampler_noise_lq, float2(uv.x*0.090, 0.3)).x;
    float on_ridge = smoothstep(-px, px, ridge - sy)*step(0.0, sy);
    float ridge_edge = (1.0 - smoothstep(px, px*2.5, abs(ridge - sy)))*step(0.0, sy);
    float3 far0 = lerp(lerp(paper*0.90, inkc, 0.22), inkc, ridge_edge*0.8)*(1.0 - 0.45*night);
    float3 far1 = float3(0.085, 0.092, 0.105);
    float3 far2 = lerp(float3(0.46, 0.56, 0.64), float3(0.035, 0.045, 0.085), night);
    // Below the horizon and beyond the land: open water to the foot of the ridge.
    float below = step(sy, 0.0);
    float3 back0 = lerp(lerp(sky0, far0, on_ridge), paper*0.86*(1.0 - 0.45*night), below);
    float3 back1 = lerp(lerp(sky1, far1, on_ridge), float3(0.03, 0.035, 0.045), below);
    float3 back2 = lerp(lerp(sky2, far2, on_ridge), lerp(float3(0.60, 0.70, 0.80), float3(0.03, 0.04, 0.08), night), below);

    // The house: a body, a roof and one lit window. It stands on the far ridge and never moves.
    float hx0 = 0.69;
    float hbase = 0.012 + 0.034*tex2D(sampler_noise_lq, float2(hx0*0.021, 0.5)).x
                        + 0.010*tex2D(sampler_noise_lq, float2(hx0*0.090, 0.3)).x - 0.0015;
    float hs = 0.0065;
    float lx = uv.x - hx0;
    float ly = sy - hbase;
    float body = step(abs(lx), hs)*step(0.0, ly)*step(ly, hs*0.95);
    float roof = step(hs*0.95, ly)*step(ly, hs*1.75)*step(abs(lx), hs*1.2*(1.0 - (ly - hs*0.95)/(hs*0.80)));
    float house = saturate(body + roof);
    float2 wd = float2(lx - hs*0.30, ly - hs*0.45);
    float win = step(abs(wd.x), hs*0.24)*step(abs(wd.y), hs*0.24);
    float flick = 0.88 + 0.12*sin(time*7.0 + sin(time*2.3)*2.0);
    float3 lamp = float3(1.00, 0.76, 0.34)*flick;
    float glow = exp(-dot(wd, wd)/(hs*hs*5.0))*(0.10 + 0.40*night);
    back0 = lerp(back0, inkc*0.8, house);
    back1 = lerp(back1, float3(0.16, 0.17, 0.19), house);
    back2 = lerp(back2, lerp(float3(0.20, 0.15, 0.12), float3(0.02, 0.02, 0.03), night), house);
    back0 = lerp(back0, lamp*1.1, win) + lamp*glow;
    back1 = lerp(back1, lamp*1.1, win) + lamp*glow;
    back2 = lerp(back2, lamp*1.2, win) + lamp*glow;

    // ---- The fortress: towers on a deck on a floating rock. ----
    float fz = 2.2;
    float fsc = focal/fz;
    float2 fl = float2(sx - (q9 - camx)*fsc, sy - (1.15 + q12 - camh)*fsc)/(0.20*fsc);
    float rockw = 1.0 + fl.y/0.95 + 0.10*sin(fl.y*17.0) + 0.06*sin(fl.x*9.0);
    float rock = step(fl.y, 0.0)*step(-0.95, fl.y)*step(abs(fl.x), rockw);
    float deck = step(abs(fl.x), 1.06)*step(abs(fl.y - 0.04), 0.06);
    float tw = step(abs(fl.x + 0.62), 0.14)*step(fl.y, 0.42)
             + step(abs(fl.x + 0.20), 0.13)*step(fl.y, 0.70)
             + step(abs(fl.x - 0.24), 0.16)*step(fl.y, 0.50)
             + step(abs(fl.x - 0.66), 0.11)*step(fl.y, 0.32);
    tw = saturate(tw)*step(0.0, fl.y);
    float fort = saturate(rock + deck + tw);
    float fshade = 0.55 + 0.45*saturate(0.5 - fl.x*0.5 + fl.y*0.4);
    float3 fort0 = lerp(paper*0.62, inkc, 0.55 - 0.25*fshade)*(1.0 - 0.45*night);
    float3 fort1 = float3(0.50, 0.53, 0.58)*fshade*0.8;
    float3 fort2 = lerp(lerp(float3(0.33, 0.27, 0.22), float3(0.52, 0.50, 0.47), step(0.0, fl.y)), float3(0.03, 0.035, 0.06), night*0.9)*fshade;
    // The lights under the deck: on or off by a throw of the dice, several times a second.
    float li = floor((fl.x + 0.9)/0.3);
    float2 ld = float2(fl.x - (li*0.3 - 0.9 + 0.15), fl.y + 0.10);
    float lit = step(0.5, hash1(float2(li, floor(time*2.7 + li*0.37))))*step(abs(li - 2.5), 3.0);
    float lightdot = exp(-dot(ld, ld)/0.0022)*lit;
    float3 lcol = float3(0.45, 0.95, 1.00);
    float fvis = 1.0 - got*step(zhit, fz);

    // ---- The land where the line of sight met it. ----
    float soften = smoothstep(0.8, 3.0, zhit);
    float gx = camx + sx*zhit/focal;
    float3 here = land(gx, zhit, soften);
    float raw = here.x*0.6;
    float water = 1.0 - smoothstep(0.030, 0.036, raw);
    float gh = max(raw, 0.03);
    float e = 0.012 + 0.010*zhit;
    float sl = max(soften, 0.25);
    float slx = (max(land(gx + e, zhit, sl).x*0.6, 0.03) - max(land(gx - e, zhit, sl).x*0.6, 0.03))/(2.0*e);
    float slz = (max(land(gx, zhit + e, sl).x*0.6, 0.03) - max(land(gx, zhit - e, sl).x*0.6, 0.03))/(2.0*e);
    float3 nrm = normalize(float3(-slx, 1.0, -slz));
    float hill = saturate(dot(nrm, normalize(float3(-0.55, 0.60, -0.40))));
    float steep = length(float2(slx, slz));

    // How much ground one pixel covers there, into the distance and across.
    float eye = max(camh - gh, 0.04);
    float fp = zhit*zhit*aspect.y*texsize.w/(focal*eye);
    float fpx = zhit*px/focal;

    // A cross line every twelfth row: each is the outline of the land at one past moment.
    float rowz = 6.0*texsize.w;
    float rown = (zhit + 0.1)/rowz - q2;
    float cross_d = abs(frac((q3 - rown)/12.0 + 0.5) - 0.5)*12.0*rowz;
    float cross_l = (1.0 - smoothstep(fp*0.7, fp*1.7, cross_d))*saturate(12.0*rowz*0.40/fp);
    // Contour lines at even heights.
    float cdist = abs(frac(gh/0.04 + 0.5) - 0.5)*0.04/(steep + 0.03);
    float fpc = max(fpx*1.3, fp*0.5);
    float cont_l = (1.0 - smoothstep(fpc*0.7, fpc*1.7, cdist))*saturate(0.04/(steep + 0.03)*0.30/fpc)*(1.0 - water);

    float track = saturate(here.y*1.6)*(1.0 - 0.6*soften);
    float ping = here.z;
    float haze = 1.0 - exp(-zhit*0.30);

    // Ink on paper.
    float3 g0 = paper*(0.70 + 0.34*hill)*(0.97 + 0.06*grain);
    g0 = lerp(g0, float3(0.66, 0.72, 0.70), water*0.85);
    g0 = lerp(g0, inkc, saturate(max(cross_l*0.80, cont_l*0.60)));
    g0 = lerp(g0, float3(0.64, 0.13, 0.09), track);
    g0 = lerp(g0, paper*0.90, haze*0.75)*(1.0 - 0.45*night);
    // Bare relief.
    float3 g1 = float3(0.78, 0.83, 0.90)*(0.05 + 1.0*pow(hill, 1.25));
    g1 = lerp(g1, float3(0.045, 0.055, 0.075), water);
    g1 += cont_l*0.05 + track*0.75;
    g1 *= exp(-zhit*0.22);
    // As it is now.
    float hn = gh/0.45;
    float3 alb = lerp(float3(0.27, 0.40, 0.17), float3(0.66, 0.57, 0.28), smoothstep(0.12, 0.38, hn));
    alb = lerp(alb, float3(0.47, 0.44, 0.41), saturate(smoothstep(0.45, 0.75, hn) + smoothstep(0.9, 1.8, steep)*0.6));
    alb = lerp(alb, float3(0.93, 0.95, 0.98), smoothstep(0.88, 1.05, hn)*(1.0 - smoothstep(1.2, 2.2, steep)));
    float3 g2 = alb*(0.30 + 0.95*hill)*(1.0 - 0.10*cross_l - 0.12*cont_l);
    g2 = lerp(g2, float3(0.16, 0.33, 0.50) + sky2*0.25, water);
    g2 = lerp(g2, float3(0.80, 0.70, 0.52), track*0.85);
    g2 = lerp(g2*lerp(float3(1.0, 1.0, 1.0), float3(0.16, 0.20, 0.36), night), lerp(float3(0.72, 0.81, 0.92), float3(0.05, 0.06, 0.12), night), haze*0.85);

    // The fortress's shadow, straight below it.
    float2 sd = float2(gx - q9, zhit - fz)/0.24;
    float shadow = 1.0 - 0.42*(1.0 - smoothstep(0.6, 1.1, length(sd)))*(1.0 - night);
    float3 pingc = float3(1.00, 0.74, 0.32)*ping*1.4*(1.0 - 0.7*soften);
    g0 = g0*shadow + pingc;
    g1 = g1*shadow + pingc;
    g2 = g2*shadow + pingc;

    // ---- Put it together. ----
    back0 = lerp(back0, fort0, fort*fvis) + lcol*lightdot*fvis*0.8;
    back1 = lerp(back1, fort1, fort*fvis) + lcol*lightdot*fvis;
    back2 = lerp(back2, fort2, fort*fvis) + lcol*lightdot*fvis;
    float behind = 1.0 - got;
    float3 c0 = lerp(g0, back0, behind);
    float3 c1 = lerp(g1, back1, behind);
    float3 c2 = lerp(g2, back2, behind);
    // The fortress in front of land that is further off than it is.
    float front = fort*got*step(fz, zhit);
    c0 = lerp(c0, fort0, front) + lcol*lightdot*got*step(fz, zhit)*0.8;
    c1 = lerp(c1, fort1, front) + lcol*lightdot*got*step(fz, zhit);
    c2 = lerp(c2, fort2, front) + lcol*lightdot*got*step(fz, zhit);
    float3 col = c0*q13 + c1*q14 + c2*q15;

    // The compass, bottom left: a ring, sixteen ticks and a needle.
    float2 cd = float2(uv.x - 0.060, (uv.y - (1.0 - 0.062/aspect.y))*aspect.y);
    float cr = length(cd);
    float cring = 1.0 - smoothstep(px, px*2.5, abs(cr - 0.040));
    float turn = atan2(cd.x, -cd.y)/6.28318;
    float tick = (1.0 - smoothstep(px, px*2.2, abs(frac(turn*16.0 + 0.5) - 0.5)*0.3927*cr))
               *step(lerp(0.035, 0.030, step(abs(frac(turn*4.0 + 0.5) - 0.5), 0.03)), cr)*step(cr, 0.040);
    float cs = cos(q10);
    float sn = sin(q10);
    float2 nd = float2(cd.x*cs + cd.y*sn, cd.y*cs - cd.x*sn);
    float needle = 1.0 - smoothstep(1.0 - px/0.004, 1.0, abs(nd.x)/0.0042 + abs(nd.y)/0.031);
    float marks = saturate(cring + tick);
    float3 markc = inkc*q13 + float3(0.85, 0.88, 0.92)*(q14 + q15);
    col = lerp(col, markc, marks*0.60);
    col = lerp(col, lerp(float3(0.78, 0.16, 0.10), markc, step(0.0, nd.y)), needle*0.80);

    float2 vg = uv - 0.5;
    col *= 1.0 - dot(vg, vg)*0.45;
    ret = col;
}
'''
import sys
open(sys.argv[1],'w').write(src.replace('BANDGAIN', sys.argv[2]))
