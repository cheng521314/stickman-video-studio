"""Coverage timed to the supplied 51.9-second Chinese narration.

Beats follow the story: hook (present the jar) -> jar (how it looks) ->
laugh (the court mocks) -> fall (the ball drops) -> news (the messenger)
-> end (nobody laughs). The falling ball is animated in animated_props.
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
        (0.0, 2.60, 1.90, 3.60, 0.0, 1.00, -0.40, 50),
        (4.5, 2.05, 1.78, 3.25, -0.05, 1.02, -0.45, 48),
        (9.26, 1.70, 1.70, 3.00, -0.10, 1.05, -0.50, 46), aperture=5.6),
    camera('jar', 'hall',
        (9.26, 1.35, 1.45, 1.15, 0.0, 1.05, -0.55, 40),
        (13.5, 0.30, 1.38, 1.35, 0.0, 1.00, -0.55, 39),
        (18.14, -1.15, 1.35, 1.05, 0.0, 1.00, -0.55, 38), aperture=5.0),
    camera('laugh', 'hall',
        (18.14, -0.55, 1.50, 2.25, -1.45, 1.05, 0.45, 42),
        (23.0, -0.75, 1.47, 2.05, -1.48, 1.02, 0.48, 41),
        (27.95, -0.85, 1.45, 1.90, -1.50, 1.00, 0.50, 40), aperture=5.0),
    camera('fall', 'hall',
        (27.95, 0.95, 1.32, 0.80, 0.10, 0.95, -0.55, 36),
        (32.0, 0.85, 1.24, 0.68, 0.14, 0.84, -0.52, 35),
        (37.53, 0.80, 1.20, 0.62, 0.16, 0.80, -0.50, 34), aperture=4.6, focus=(0.30, 0.62, -0.44)),
    camera('news', 'hall',
        (37.53, 2.90, 1.80, 3.30, 0.60, 0.95, 0.20, 48),
        (42.5, 2.45, 1.68, 2.90, 0.35, 0.95, -0.05, 46),
        (47.78, 2.20, 1.60, 2.70, 0.20, 0.95, -0.20, 44), aperture=5.6),
    camera('end', 'hall',
        (47.78, 0.40, 2.00, 3.90, 0.0, 1.00, -0.50, 52),
        (52.0, 0.20, 1.90, 3.60, 0.0, 1.00, -0.55, 50), aperture=5.6),
]

REVIEW_TIMES = [
    (0.8, 'Hero presents the jar to the court'),
    (12.0, 'Camera glides across the jar, hero pointing'),
    (24.0, 'Minister mocks, court laughing'),
    (28.6, 'Ball resting in the frog mouth after the drop'),
    (45.2, 'Messenger reports, court shocked'),
    (50.5, 'Emperor steps toward the jar, hero smiles'),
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
            act('hero', (0.95, 0, 0.25), t, [(0.1, 'present', 5.6), (6.0, 'calm', 3.1)],
                weight_shifts=[(1.2, .06, .2, .5)], emission=.79),
            act('emperor', (-0.95, .36, -0.85), t, [(0, 'stern', 9.2)], emission=.72),
            act('minister', (-1.50, 0, 0.55), t, [(0, 'calm', 5.9), (6.05, 'laugh', 3.0)], emission=.74),
            act('court1', (-2.15, 0, -0.15), t, [(0, 'calm', 6.1), (6.2, 'laugh', 2.9)], emission=.70),
            act('court2', (2.00, 0, -0.35), t, [(0, 'calm', 6.25), (6.35, 'laugh', 2.8)], emission=.70),
        ]
    if beat == 'jar':
        return [
            act('hero', (0.85, 0, 0.15), t, [(9.4, 'present', 8.5)], emission=.79),
            act('emperor', (-0.95, .36, -0.85), t, [(9.3, 'stern', 8.7)], emission=.72),
        ]
    if beat == 'laugh':
        return [
            act('minister', (-1.50, 0, 0.55), t, [(18.3, 'laugh', 3.5), (21.95, 'mock', 3.6), (25.6, 'calm', 2.2)], emission=.76),
            act('court1', (-2.15, 0, -0.15), t, [(18.3, 'laugh', 3.4), (22.0, 'laugh', 3.4)], emission=.70),
            act('court2', (2.00, 0, -0.35), t, [(18.4, 'laugh', 3.3), (22.1, 'laugh', 3.3)], emission=.70),
            act('hero', (0.95, 0, 0.25), t, [(18.2, 'calm', 9.6)], emission=.77),
            act('emperor', (-0.95, .36, -0.85), t, [(18.2, 'stern', 9.6)], emission=.72),
        ]
    if beat == 'fall':
        return [
            act('hero', (0.95, 0, 0.25), t, [(28.0, 'shock', 2.2), (30.6, 'calm', 6.8)], emission=.78),
            act('minister', (-1.50, 0, 0.55), t, [(28.0, 'shock', 1.8), (30.4, 'laugh', 3.0), (33.7, 'mock', 3.7)], emission=.75),
            act('court1', (-2.15, 0, -0.15), t, [(28.0, 'shock', 1.8), (30.4, 'laugh', 3.0)], emission=.70),
        ]
    if beat == 'news':
        cast = [
            act('hero', (0.95, 0, 0.25), t, [(37.6, 'gaze', 10.0)], emission=.78),
            act('emperor', (-0.95, .36, -0.85), t, [(37.6, 'stern', 6.6), (44.3, 'shock', 1.6), (46.0, 'rise', 1.6)], emission=.72),
            act('minister', (-1.50, 0, 0.55), t, [(37.6, 'calm', 6.8), (44.5, 'shock', 3.1)], emission=.74),
            act('court1', (-2.15, 0, -0.15), t, [(37.6, 'calm', 6.7), (44.4, 'shock', 3.2)], emission=.70),
            act('court2', (2.00, 0, -0.35), t, [(37.6, 'calm', 6.8), (44.55, 'shock', 3.1)], emission=.70),
        ]
        if t < 43.4:
            if t >= 41.6:
                cast.append(walk('messenger', (2.95, 0, 1.50), (1.20, 0, 0.65), t, 1.7, 41.7, 3))
        else:
            cast.append(act('messenger', (1.20, 0, 0.65), t, [(43.5, 'report', 2.6)], emission=.74))
        return cast
    if beat == 'end':
        cast = [
            act('hero', (0.95, 0, 0.25), t, [(47.9, 'calm', 1.9), (49.9, 'smile', 2.1)], emission=.79),
            act('minister', (-1.50, 0, 0.55), t, [(47.9, 'shock', 4.1)], emission=.74),
            act('messenger', (1.20, 0, 0.65), t, [(47.9, 'report', 4.1)], emission=.72),
        ]
        if t >= 48.2:
            cast.append(walk('emperor', (-0.95, .36, -0.85), (-0.48, .36, -0.80), t, 1.7, 48.3, 2))
        else:
            cast.append(act('emperor', (-0.95, .36, -0.85), t, [(47.9, 'rise', 4.1)], emission=.72))
        return cast
    return []


def animated_props(shot, t):
    # The ball sits in the dragon's mouth until 27.5s, drops into the frog's
    # mouth by 27.92s (the narration's clink), bounces once, then rests.
    if t < 27.5:
        BALL.location.x, BALL.location.y, BALL.location.z = BALL_START
        return
    if t < 27.92:
        q = clamp01((t - 27.5) / .42)
        BALL.location.x = lerp_value(BALL_START[0], BALL_REST[0], q)
        BALL.location.z = lerp_value(BALL_START[2], BALL_REST[2], q)
        BALL.location.y = lerp_value(BALL_START[1], BALL_REST[1], q * q)
        return
    if t < 28.32:
        u = (t - 27.92) / .40
        BALL.location.x, BALL.location.z = BALL_REST[0], BALL_REST[2]
        BALL.location.y = BALL_REST[1] + .012 * math.sin(math.pi * u) * (1 - u)
        return
    BALL.location.x, BALL.location.y, BALL.location.z = BALL_REST
