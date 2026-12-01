# Court hall set for the seismoscope story. Y-up meters, +Z faces the camera.
# One set: a raised platform with the bronze jar at center, red pillars,
# lantern stands, and a stone floor with a carpet runner.
room=grp('Court hall')
SETS={'hall':room}
SET_LIGHT={'hall':('#5a6f8e',.22)}

stone=surface('Stone floor', '#2f3540', '#5a6472', grain=(14,.30,12), bump=.10)
carpet=surface('Deep red carpet', '#5e1f1c', '#8e3a30', grain=(10,12,.40), bump=.06)
lacquer=matte('Red lacquer', '#7a2e22', .38, .05)
darkwood=surface('Dark wood', '#3a2617', '#5f4126', grain=(.40,12,13), bump=.12)
wallmat=surface('Hall wall', '#4a2c22', '#6e4634', grain=(11,.35,12), bump=.10)
bronze=matte('Bronze', '#8a6b32', .34, .78)
patina=matte('Patina bronze', '#4f7a5e', .42, .60)
brass=matte('Brass', '#ba8841', .30, .70)
ivory=matte('Ivory', '#e1cbb1', .43)
darkmouth=matte('Dark', '#1c1a17', .60, 0)

# Floor, carpet, back wall and plaque
solid(room,'Stone floor',(0,-.05,.60),(7.2,.10,6.4),stone)
solid(room,'Carpet runner',(0,.006,.95),(1.7,.012,3.4),carpet,bevel=.004)
solid(room,'Back wall',(0,1.70,-1.85),(7.2,3.40,.15),wallmat)
solid(room,'Wall rail',(0,.92,-1.76),(7.2,.07,.06),darkwood)
solid(room,'Plaque frame',(0,2.42,-1.74),(1.80,.66,.06),brass,bevel=.01)
solid(room,'Plaque panel',(0,2.42,-1.72),(1.58,.48,.05),darkmouth,bevel=.008)

# Platform steps (top surface y=.36, center z=-.85)
solid(room,'Platform step 1',(0,.06,-.85),(3.6,.12,2.6),stone,bevel=.01)
solid(room,'Platform step 2',(0,.18,-.85),(3.2,.12,2.2),stone,bevel=.01)
solid(room,'Platform top',(0,.30,-.85),(2.8,.12,1.8),darkwood,bevel=.01)

# Pillars with gold bands
for sx in (-1,1):
    round_prop(room,'Pillar',(sx*1.9,1.60,-1.55),.15,.16,3.20,lacquer)
    round_prop(room,'Pillar band',(sx*1.9,.62,-1.55),.165,.165,.07,brass)
    round_prop(room,'Pillar band',(sx*1.9,2.58,-1.55),.165,.165,.07,brass)
    solid(room,'Hanging scroll',(sx*2.95,1.95,-1.72),(.52,1.50,.04),ivory,bevel=.006)
    solid(room,'Scroll bar',(sx*2.95,2.74,-1.72),(.60,.06,.06),darkwood)

# Lantern stands
for sx in (-1,1):
    rod(room,'Lantern pole',(sx*2.35,0,.55),(sx*2.35,1.72,.55),.030,darkwood)
    rod(room,'Lantern arm',(sx*2.35,1.72,.55),(sx*2.16,1.80,.55),.022,darkwood)
    ellipsoid(room,'Lantern shade',(sx*2.14,1.62,.55),(.115,.145,.115),mat_emit('#ffb45e',3.6))
    light(room,'Lantern glow','POINT',(sx*2.14,1.58,.55),26,(1,.62,.30),size=.14)

# Low table with a scroll, right side
for dx in (-.36,.36):
    for dz in (-.14,.14):
        solid(room,'Table leg',(1.55+dx,.20,.90+dz),(.06,.40,.06),darkwood)
solid(room,'Table top',(1.55,.425,.90),(.92,.05,.46),darkwood,bevel=.008)
rod(room,'Scroll',(1.28,.475,.86),(1.82,.475,.86),.030,ivory)
rod(room,'Scroll',(1.28,.475,.97),(1.82,.475,.97),.030,patina)

# The seismoscope: stand, jar body, eight dragon spouts with balls, eight frogs.
jar=grp('Seismoscope',(0,.36,-.85),parent=room)
solid(jar,'Jar stand',(0,.09,0),(1.0,.18,1.0),darkwood,bevel=.012)
round_prop(jar,'Jar foot',(0,.21,0),.30,.34,.06,bronze)
round_prop(jar,'Jar belly',(0,.49,0),.40,.44,.50,bronze)
round_prop(jar,'Jar shoulder',(0,.80,0),.24,.40,.12,bronze)
round_prop(jar,'Jar neck',(0,.91,0),.235,.235,.10,bronze)
round_prop(jar,'Jar rim',(0,.985,0),.27,.25,.05,brass)
ellipsoid(jar,'Jar knob',(0,1.05,0),(.07,.05,.07),brass)

import math as _m
FALL_K=1  # spout index whose ball falls (front-right, toward camera)
BALL_START=None
BALL_REST=None
for k in range(8):
    a=_m.radians(40+45*k)
    s,c=_m.sin(a),_m.cos(a)
    rod(jar,'Dragon spout',(.20*s,.86,.20*c),(.44*s,.70,.44*c),.035,bronze)
    ellipsoid(jar,'Dragon head',(.46*s,.71,.46*c),(.055,.045,.07),bronze)
    if k==FALL_K:
        BALL_START=(.47*s,.36+.72,-.85+.47*c)
        BALL_REST=(.62*s,.36+.115,-.85+.62*c)
    else:
        ellipsoid(jar,'Bronze ball',(.47*s,.72,.47*c),(.048,.048,.048),brass)
    ellipsoid(jar,'Frog body',(.62*s,.03,.62*c),(.105,.055,.115),patina)
    round_prop(jar,'Frog mouth',(.62*s,.085,.62*c),.05,.05,.02,darkmouth)

# The falling ball lives in room space so the timeline can move it freely.
BALL=ellipsoid(room,'Falling ball',BALL_START,(.048,.048,.048),brass)

light(room,'Warm key','AREA',(-2.2,3.4,3.2),520,(1,.76,.54),size=2.2,aim=(0,1,-.3))
light(room,'Cool fill','AREA',(2.4,2.4,2.6),170,(.47,.64,1),size=1.6,aim=(0,1,-.5))
light(room,'Front bounce','AREA',(0,2.6,3.6),85,(1,.82,.67),size=3.2,aim=(0,1,-.4),shadow=False)

MOVING_OBJECTS=[BALL]
