"""Coverage timed to the v2 Chinese narration (35.4 s, tighter cut).

Thirteen shots: inserts for the dragon head, the frog row and the falling
ball carry the story beats; the court is only seen in short reaction shots.
The falling ball is animated in animated_props, landing on the clink.
"""


def camera(beat, area, *keys, aperture=4.25, roll=.42, focus=None):
    start = keys[0][0]
    return {
        'time': start, 'set': area, 'beat': beat,
        'fstop': aperture, 'roll': roll, 'focus_target': focus,
        'camera_keys': [(round(at - start, 7), pose) for at, *pose in keys],
    }


SHOTS = [
    camera('hook', 'hall',
        (0.0, 2.45, 1.85, 3.45, -0.05, 1.00, -0.45, 49),
        (2.0, 2.15, 1.78, 3.15, -0.05, 1.02, -0.47, 47),
        (3.92, 1.95, 1.74, 2.95, -0.08, 1.03, -0.48, 46), aperture=5.6),
    camera('laugh1', 'hall',
        (3.92, -1.90, 1.50, 2.90, -1.20, 1.00, 0.10, 44),
        (5.4, -1.75, 1.47, 2.70, -1.25, 1.00, 0.12, 43),
        (6.87, -1.65, 1.45, 2.55, -1.30, 1.00, 0.15, 42), aperture=5.0),
    camera('jar', 'hall',
        (6.87, 1.15, 1.42, 1.05, 0.0, 1.02, -0.60, 40),
        (8.1, 0.35, 1.36, 1.20, 0.0, 1.00, -0.60, 39),
        (9.23, -0.75, 1.32, 1.00, 0.0, 0.98, -0.58, 38), aperture=5.0),
    camera('dragon', 'hall',
        (9.23, 0.85, 1.25, 0.55, 0.30, 1.02, -0.50, 36),
        (10.1, 0.78, 1.20, 0.42, 0.30, 1.00, -0.50, 35),
        (11.0, 0.72, 1.17, 0.32, 0.30, 0.99, -0.50, 34), aperture=4.6, focus=(0.30, 1.02, -0.50)),
    camera('frogs', 'hall',
        (11.0, 0.72, 0.66, 0.85, 0.05, 0.44, -0.40, 38),
        (12.3, 0.52, 0.62, 0.72, 0.02, 0.43, -0.40, 37),
        (13.61, 0.36, 0.60, 0.62, 0.0, 0.42, -0.40, 36), aperture=4.6, focus=(0.02, 0.43, -0.40)),
    camera('wait', 'hall',
        (13.61, 1.85, 1.50, 2.10, 0.35, 0.95, -0.50, 42),
        (14.6, 1.72, 1.47, 1.98, 0.32, 0.95, -0.50, 41),
        (15.67, 1.62, 1.45, 1.88, 0.30, 0.95, -0.50, 40), aperture=5.0),
    camera('mock', 'hall',
        (15.67, -0.55, 1.50, 2.25, -1.45, 1.05, 0.45, 42),
        (16.9, -0.68, 1.47, 2.08, -1.48, 1.02, 0.48, 41),
        (18.13, -0.78, 1.45, 1.95, -1.50, 1.00, 0.50, 40), aperture=5.0),
    camera('fall', 'hall',
        (18.13, 1.02, 0.86, 0.72, 0.37, 0.66, -0.41, 36),
        (19.4, 0.94, 0.80, 0.60, 0.39, 0.56, -0.39, 32),
        (21.11, 0.88, 0.77, 0.52, 0.39, 0.53, -0.39, 31), aperture=4.2, focus=(0.39, 0.53, -0.39)),
    camera('shock', 'hall',
        (21.11, -0.90, 1.50, 2.30, -1.80, 1.05, 0.20, 40),
        (21.9, -0.85, 1.48, 2.20, -1.82, 1.04, 0.20, 39),
        (22.72, -0.80, 1.46, 2.12, -1.85, 1.03, 0.20, 38), aperture=5.0),
    camera('laugh2', 'hall',
        (22.72, 2.30, 1.75, 3.20, -0.30, 1.00, -0.10, 46),
        (24.3, 2.10, 1.70, 3.00, -0.35, 1.00, -0.08, 45),
        (25.93, 1.95, 1.66, 2.85, -0.40, 1.00, -0.05, 44), aperture=5.6),
    camera('gaze', 'hall',
        (25.93, 0.35, 1.50, 1.65, 0.92, 1.08, 0.22, 38),
        (27.0, 0.42, 1.47, 1.55, 0.93, 1.06, 0.23, 37),
        (28.21, 0.48, 1.45, 1.47, 0.94, 1.05, 0.24, 36), aperture=4.6, focus=(0.94, 1.05, 0.24)),
    camera('news', 'hall',
        (28.21, 2.90, 1.80, 3.30, 0.60, 0.95, 0.20, 48),
        (30.1, 2.50, 1.68, 2.95, 0.40, 0.95, 0.0, 46),
        (32.02, 2.30, 1.62, 2.80, 0.30, 0.95, -0.05, 45), aperture=5.6),
    camera('end', 'hall',
        (32.02, 0.70, 2.00, 3.95, 0.30, 1.00, -0.50, 52),
        (34.3, 0.55, 1.95, 3.75, 0.30, 1.00, -0.52, 51),
        (36.0, 0.45, 1.90, 3.60, 0.30, 1.00, -0.55, 50), aperture=5.6),
]

REVIEW_TIMES = [
    (0.8, 'Hero presents the jar to the court'),
    (5.0, 'Court laughs at the toy maker line'),
    (8.0, 'Camera glides across the jar'),
    (10.0, 'Dragon head and ball close-up'),
    (12.3, 'Frog row with open mouths'),
    (17.4, 'Minister mocks: are your frogs hungry'),
    (19.9, 'Ball resting in the frog mouth right after the clink'),
    (21.9, 'Court shocked: nothing felt underfoot'),
    (24.0, 'Laughter again, minister points: fraud'),
    (27.0, 'Hero gazes at the direction the ball fell'),
    (30.8, 'Messenger reports the distant earthquake'),
    (35.0, 'Emperor at the jar, nobody laughs'),
]

def _ease(value):
    x = min(1.0, max(0.0, value))
    return x*x*(3.0-2.0*x)


def pose_actor(name, position, time, cues, *, samples=12, weight_shifts=(), **stage_options):
    """Build a stage actor from ordered (onset, bank, duration[, steps]) cues.

    Times and durations are in seconds. Each cue plays once and holds its
    last pose until the next cue. Set samples to the cast bank's default steps.
    Match one bank's last arm pose to the next
    bank's first pose when they connect in the same shot.

    A weight shift takes (onset, lean radians, attack seconds, recovery
    seconds). Use it for a brief upper-body accent around a planted stance.
    """
    onset, bank, duration, *steps = next(
        (cue for cue in reversed(cues) if time >= cue[0]), cues[0])
    frame_count = steps[0] if steps else samples
    frame = round((frame_count-1)*_ease((time-onset)/duration))

    lean = stage_options.get('lean', 0.0)
    for at, radians, attack, recovery in weight_shifts:
        progress = time-at
        if 0.0 <= progress < attack+recovery:
            amount = (_ease(progress/attack) if progress < attack
                      else 1.0-_ease((progress-attack)/recovery))
            lean += radians*amount
    return {**stage_options, 'card':f'{name}-{bank}-{frame}', 'pos':position, 'lean':lean}


def walk_actor(name, bank, start, end, time, *, onset, duration, cycles,
               phase=0, samples=25, **stage_options):
    """Move on a straight ground track while a planted-walk bank cycles."""
    progress = min(1.0, max(0.0, (time - onset) / duration))
    frame = round(((progress * cycles + phase) % 1) * (samples - 1))
    position = tuple(a + (b - a) * progress for a, b in zip(start, end))
    return {**stage_options, 'card': f'{name}-{bank}-{frame}', 'pos': position}

def ease_between(t, first, last):
    return gradual((t - first) / (last - first))


def walk(actor, start, end, t, duration, onset, stride, *, phase=0):
    q = clamp01((t - onset) / duration)
    i = round(((q * stride + phase) % 1) * 24)
    p = tuple(lerp_value(a, b, q) for a, b in zip(start, end))
    return {'card': f'{actor}-walk-{i}', 'pos': p, 'lean': .045, 'emission': .67}


def act(name, position, time, cues, **options):
    return pose_actor(name, position, time, [(at, bank, duration, 25) for at, bank, duration in cues],
                      emission=options.pop('emission', .70), **options)


def actors(shot, t):
    beat = shot['beat']
    if beat == 'hook':
        return [
            act('hero', (0.95, 0, 0.25), t, [(0.1, 'present', 3.7)],
                weight_shifts=[(1.2, .06, .2, .5)], emission=.79),
            act('emperor', (-0.95, .36, -0.85), t, [(0, 'stern', 3.9)], emission=.72),
            act('minister', (-1.50, 0, 0.55), t, [(0, 'calm', 3.9)], emission=.74),
            act('court1', (-2.15, 0, -0.15), t, [(0, 'calm', 3.9)], emission=.70),
            act('court2', (2.00, 0, -0.35), t, [(0, 'calm', 3.9)], emission=.70),
        ]
    if beat == 'laugh1':
        return [
            act('minister', (-1.50, 0, 0.55), t, [(3.95, 'laugh', 2.9)], emission=.75),
            act('court1', (-2.15, 0, -0.15), t, [(4.0, 'laugh', 2.85)], emission=.70),
            act('court2', (2.00, 0, -0.35), t, [(4.1, 'laugh', 2.75)], emission=.70),
            act('hero', (0.95, 0, 0.25), t, [(3.95, 'calm', 2.9)], emission=.77),
            act('emperor', (-0.95, .36, -0.85), t, [(3.95, 'stern', 2.9)], emission=.72),
        ]
    if beat == 'jar':
        return [
            act('hero', (0.85, 0, 0.15), t, [(6.95, 'present', 2.3)], emission=.79),
            act('emperor', (-0.95, .36, -0.85), t, [(6.9, 'stern', 2.3)], emission=.72),
        ]
    if beat == 'dragon':
        return [
            act('hero', (0.85, 0, 0.15), t, [(9.3, 'present', 1.7)], emission=.79),
        ]
    if beat == 'frogs':
        return []
    if beat == 'wait':
        return [
            act('hero', (0.95, 0, 0.25), t, [(13.7, 'gaze', 1.95)], emission=.78),
            act('emperor', (-0.95, .36, -0.85), t, [(13.65, 'stern', 2.0)], emission=.72),
            act('minister', (-1.50, 0, 0.55), t, [(13.65, 'calm', 2.0)], emission=.74),
        ]
    if beat == 'mock':
        return [
            act('minister', (-1.50, 0, 0.55), t, [(15.75, 'calm', 0.95), (16.72, 'mock', 1.35)], emission=.76),
            act('court1', (-2.15, 0, -0.15), t, [(15.75, 'laugh', 2.3)], emission=.70),
            act('court2', (2.00, 0, -0.35), t, [(15.8, 'laugh', 2.25)], emission=.70),
            act('hero', (0.95, 0, 0.25), t, [(15.7, 'calm', 2.4)], emission=.77),
            act('emperor', (-0.95, .36, -0.85), t, [(15.7, 'stern', 2.4)], emission=.72),
        ]
    if beat == 'fall':
        return []
    if beat == 'shock':
        return [
            act('minister', (-1.50, 0, 0.55), t, [(21.15, 'shock', 1.55)], emission=.75),
            act('court1', (-2.15, 0, -0.15), t, [(21.15, 'shock', 1.55)], emission=.70),
            act('court2', (2.00, 0, -0.35), t, [(21.2, 'shock', 1.5)], emission=.70),
        ]
    if beat == 'laugh2':
        return [
            act('minister', (-1.50, 0, 0.55), t, [(22.8, 'laugh', 1.5), (24.37, 'mock', 1.5)], emission=.75),
            act('court1', (-2.15, 0, -0.15), t, [(22.8, 'laugh', 3.05)], emission=.70),
            act('court2', (2.00, 0, -0.35), t, [(22.85, 'laugh', 3.0)], emission=.70),
            act('hero', (0.95, 0, 0.25), t, [(22.75, 'calm', 3.15)], emission=.77),
            act('emperor', (-0.95, .36, -0.85), t, [(22.75, 'stern', 3.15)], emission=.72),
        ]
    if beat == 'gaze':
        return [
            act('hero', (0.95, 0, 0.25), t, [(26.0, 'gaze', 2.2)], emission=.79),
            act('minister', (-1.50, 0, 0.55), t, [(26.0, 'calm', 2.2)], emission=.74),
        ]
    if beat == 'news':
        cast = [
            act('hero', (0.95, 0, 0.25), t, [(28.3, 'gaze', 1.8), (30.2, 'shock', 1.75)], emission=.78),
            act('emperor', (-0.95, .36, -0.85), t, [(28.3, 'stern', 1.95), (30.32, 'shock', 1.65)], emission=.72),
            act('minister', (-1.50, 0, 0.55), t, [(28.3, 'calm', 2.05), (30.42, 'shock', 1.55)], emission=.74),
            act('court1', (-2.15, 0, -0.15), t, [(28.3, 'calm', 2.05), (30.37, 'shock', 1.6)], emission=.70),
            act('court2', (2.00, 0, -0.35), t, [(28.3, 'calm', 2.05), (30.47, 'shock', 1.5)], emission=.70),
        ]
        if t < 30.25:
            if t >= 28.45:
                cast.append(walk('messenger', (2.95, 0, 1.50), (1.20, 0, 0.65), t, 1.7, 28.5, 3))
        else:
            cast.append(act('messenger', (1.20, 0, 0.65), t, [(30.3, 'report', 1.7)], emission=.74))
        return cast
    if beat == 'end':
        cast = [
            act('hero', (0.95, 0, 0.25), t, [(32.1, 'calm', 0.95), (33.12, 'smile', 2.8)], emission=.79),
            act('minister', (-1.50, 0, 0.55), t, [(32.1, 'shock', 3.85)], emission=.74),
            act('messenger', (1.20, 0, 0.65), t, [(32.1, 'report', 3.85)], emission=.72),
        ]
        if t >= 33.15:
            cast.append(walk('emperor', (-0.95, .36, -0.85), (-0.48, .36, -0.80), t, 1.7, 33.2, 2))
        else:
            cast.append(act('emperor', (-0.95, .36, -0.85), t, [(32.1, 'shock', 1.05)], emission=.72))
        return cast
    return []


def animated_props(shot, t):
    # The ball sits in the dragon's mouth until 19.13s, drops into the frog's
    # mouth by 19.55s (the clink cue), bounces once, then rests.
    if t < 19.13:
        BALL.location.x, BALL.location.y, BALL.location.z = BALL_START
        return
    if t < 19.55:
        q = clamp01((t - 19.13) / .42)
        BALL.location.x = lerp_value(BALL_START[0], BALL_REST[0], q)
        BALL.location.z = lerp_value(BALL_START[2], BALL_REST[2], q)
        BALL.location.y = lerp_value(BALL_START[1], BALL_REST[1], q * q)
        return
    if t < 19.95:
        u = (t - 19.55) / .40
        BALL.location.x, BALL.location.z = BALL_REST[0], BALL_REST[2]
        BALL.location.y = BALL_REST[1] + .012 * math.sin(math.pi * u) * (1 - u)
        return
    BALL.location.x, BALL.location.y, BALL.location.z = BALL_REST
