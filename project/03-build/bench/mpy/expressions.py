"""Head expressions, played by the ESP32 on the neck, tilt and roll servo. So far on loose servos on the desk.

Later the Pi only says which one ("curious"); this program knows the angles and the timing and moves the servos itself.
Angles and times: 02-prototypes/RP-01-head/storyboard.md, with the slower laugh and startle of
03-head/v1/feetech-motion-storyboard.md. "small" is that page's minimum viable version, "full" its best case.
Same wiring and supply as desk test 2. Run from project/03-build/bench:

    ./head.sh yes no                one or more, by name
    ./head.sh show1                 the first half of them, show2 the second
    ./head.sh show1 full            the big version
    ./head.sh stop                  a search that is stopped half way: it must glide to rest
    ./head.sh right30 yes up10 no   look somewhere first, then play from there; front = back to the middle
    ./head.sh follow yes curious    the same while the gaze slowly moves from left to right, as if someone walks past
    ./head.sh show3                 a tour of these

Every run first turns the servos slowly to the middle of their range (2048), and switches torque off at the end.
Ctrl-C glides to rest, then switches off.
"""
import gc
import time

from servo_line import (ACC, IDS, NAMES, STATUS, TEMP, TORQUE_LIMIT, TORQUE_ON, TURN, Line, Lost, Stop, centre_for, flags,
                        need_all, packet)

# Every frame: ms from the start, then tilt (+ = chin down), neck (+ = to the robot's right),
# roll (+ = its left side goes down), in degrees. The same pose twice = hold still.
SOFT = ('sleep', 'sad', 'curious', 'love')     # the softest start and stop; 'wake' has it on its first stroke only
MOVES = {
    'sleep': (((0, 0, 0, 0), (3000, 28, 0, 0), (3600, 28, 0, 0)),
              ((0, 0, 0, 0), (2400, 35, 0, 4), (3000, 35, 0, 4))),
    'wake': (((0, 28, 0, 0), (700, 4, 0, 0), (1000, 0, 0, 0)),
             ((0, 35, 0, 4), (550, 3, 0, 1), (700, -3, 0, 0), (850, 0, 0, 0))),
    'search': (((0, 0, 0, 0), (650, 0, -35, 0), (850, 0, -35, 0), (1650, 0, 35, 0), (1850, 0, 35, 0), (2500, 0, 0, 0)),
               ((0, 0, 0, 0), (650, 0, -50, 0), (850, 0, -50, 0), (1900, 0, 50, 0), (2100, 0, 50, 0), (2700, 0, 0, 0))),
    'softyes': (((0, 0, 0, 0), (250, 12, 0, 0), (480, -5, 0, 0), (700, 0, 0, 0)),) * 2,
    'yes': (((0, 0, 0, 0), (205, 14, 0, 0), (451, -6, 0, 0), (677, 11, 0, 0), (890, -4, 0, 0), (1000, 0, 0, 0)),
            ((0, 0, 0, 0), (183, 18, 0, 0), (403, -8, 0, 0), (610, 15, 0, 0), (803, -5, 0, 0), (900, 0, 0, 0))),
    'softno': (((0, 0, 0, 0), (200, 0, -15, 0), (450, 0, 12, 0), (700, 0, 0, 0)),) * 2,
    'no': (((0, 0, 0, 0), (180, 0, -16, 0), (434, 0, 16, 0), (672, 0, -12, 0), (873, 0, 8, 0), (1000, 0, 0, 0)),
           ((0, 0, 0, 0), (165, 0, -22, 0), (398, 0, 22, 0), (620, 0, -18, 0), (819, 0, 14, 0), (950, 0, 0, 0))),
    'laugh': (((0, 0, 0, 0), (150, 4, 0, 0), (280, -1, 0, 0), (430, 4, 0, 0), (580, -1, 0, 0), (800, 0, 0, 0)),
              ((0, 0, 0, 0), (110, 5, 0, 0), (253, -2, 0, 0), (425, 6, 0, 0), (583, -2, 0, 0), (713, 4, 0, 0),
               (823, 0, 0, 0), (993, 0, 0, 0))),
    'wobble': (((0, 0, 0, 0), (207, 0, 0, 8), (499, 0, 0, -8), (773, 0, 0, 6), (1004, 0, 0, -4), (1150, 0, 0, 0)),
               ((0, 0, 0, 0), (189, 0, 0, 12), (456, 0, 0, -12), (711, 0, 0, 10), (936, 0, 0, -7), (1080, 0, 0, 0))),
    'curious': (((0, 0, 0, 0), (650, -2, 0, 8), (1450, -2, 0, 8)),
                ((0, 0, 0, 0), (450, -4, 0, 12), (1350, -4, 0, 12))),
    'curiousyes': (((0, -2, 0, 8), (220, 10, 0, 8), (500, -5, 0, 8), (850, -2, 0, 8)),
                   ((0, -4, 0, 12), (180, 12, 0, 12), (400, -7, 0, 12), (620, 8, 0, 12), (900, -4, 0, 12))),
    'curiousno': (((0, -2, 0, 8), (200, -2, -13, 8), (500, -2, 13, 8), (850, -2, 0, 8)),
                  ((0, -4, 0, 12), (180, -4, -18, 12), (430, -4, 18, 12), (680, -4, -12, 12), (950, -4, 0, 12))),
    'happy': (((0, 0, 0, 0), (400, -6, 0, 4), (650, -3, 0, 2), (900, -3, 0, 2)),
              ((0, 0, 0, 0), (280, -10, 0, 6), (480, -5, 0, -3), (700, -3, 0, 2), (1000, -3, 0, 2))),
    'angry': (((0, 0, 0, 0), (400, 7, 0, 0), (900, 7, 0, 0), (1400, 0, 0, 0)),
              ((0, 0, 0, 0), (250, 10, 0, 0), (600, 10, 0, 0), (820, 10, 6, 0), (950, 10, 6, 0))),
    'sad': (((0, 0, 0, 0), (2200, 16, 0, 3), (3000, 16, 0, 3)),
            ((0, 0, 0, 0), (1800, 22, 0, 4), (2600, 22, 0, 4))),
    'startle': (((0, 0, 0, 0), (358, -10, 5, 4), (608, -10, 5, 4), (1308, 0, 0, 0)),
                ((0, 0, 0, 0), (258, -15, 8, 6), (508, -15, 8, 6), (778, -5, 3, 2), (1078, 0, 0, 0))),
    'confused': (((0, 0, 0, 0), (500, 2, 0, 6), (700, 2, 0, 6), (1100, 2, 0, -5), (1300, 2, 0, -5), (1800, 0, 0, 0)),
                 ((0, 0, 0, 0), (400, 3, 0, 8), (580, 3, 0, 8), (1050, 3, 0, -7), (1270, 3, 0, -7), (1600, 3, 0, 4),
                  (1900, 0, 0, 0))),
    'love': (((0, 0, 0, 0), (850, -2, 0, 5), (1650, -2, 0, 5)),
             ((0, 0, 0, 0), (650, -3, 0, 8), (1650, -3, 0, 8))),
}
# The wobble with a little neck, a quarter swing out of step with the roll (an option in the storyboard; compare on the head)
MOVES['wobble2'] = MOVES['wobble']
SWAY = {'wobble2': (((0, 0), (353, 3), (636, -3), (889, 2), (1150, 0)),
                    ((0, 0), (322, 3), (584, -3), (824, 2), (1080, 0)))}
FRONT = ('sleep', 'wake', 'search', 'stop')    # these start from the middle; all others play from wherever it looks
LOOKS = {'left': (1, -1), 'right': (1, 1), 'up': (0, -1), 'down': (0, 1)}
SHOWS = {'show1': ('sleep', 'wake', 'search', 'yes', 'no', 'laugh', 'wobble', 'stop'),
         'show2': ('curious', 'curiousyes', 'curiousno', 'happy', 'angry', 'sad', 'startle', 'confused', 'love'),
         'show3': ('right30', 'yes', 'curious', 'left30', 'no', 'wobble', 'up15', 'yes', 'front', 'wobble', 'wobble2')}
STOP_AT = 1250                       # ms into 'search', at its fastest

AXES = (2, 1, 3)                     # the order of the angles above: tilt, neck, roll servo
LIMIT = ((-22, 40), (-55, 55), (-18, 18))     # usable travel, storyboard 2.2
SIGN = (1, 1, 1)                     # which way each servo turns its axis: NOT CHECKED YET, needs the built head.
#                                      The neck's two gears are 1:1 and turn against each other.
MIDDLE = TURN // 2
TICK = 10000                         # us: a new goal for all three and one look at each, 100 times a second
TOP_SPEED = 6000                     # counts/s (527 degrees/s), above every move here. Never send 0: it means no limit
PUSH = (800, 1000)                   # torque limit in 0.1 %, small and full. It also limits speed, so 30 % is too little
GLIDE = 300                          # ms to come to rest when stopped
# Measured on 2 January 2027 at 7 V with nothing on the shafts; measure again with the head on, neck at 11.1 V:
# a servo repeats its goals late but at full size, tilt and roll by about 30 ms, the neck by about 60. So the quick two wait.
# (Aiming ahead by speed x delay instead made the neck swing 7 degrees too far in the big "no".)
WAIT = (3, 0, 3)                     # ticks of 10 ms
SHIFTS = 12                          # look for a delay of 0 to 110 ms
STICK = (0, 0.5, 0)                  # degrees it stops short of its goal: aim that much further, the way it is going
FAR = 45                             # degrees between goal and servo: it isn't following


def quintic(p, v, a, goal, ms):
    """One stroke from wherever the axis is, at whatever speed, to rest at the goal. s runs from 0 to 1."""
    c1, c2, h = v * ms, a * ms * ms / 2, goal - p
    return p, c1, c2, 10 * h - 6 * c1 - 3 * c2, -15 * h + 8 * c1 + 3 * c2, 6 * h - 3 * c1 - c2


def place(c, s):
    return c[0] + s * (c[1] + s * (c[2] + s * (c[3] + s * (c[4] + s * c[5]))))


def slope(c, s):
    return c[1] + s * (2 * c[2] + s * (3 * c[3] + s * (4 * c[4] + s * 5 * c[5])))


def bend(c, s):
    return 2 * c[2] + s * (6 * c[3] + s * (12 * c[4] + s * 20 * c[5]))


def soft(s):
    """Even the jerk is zero at both ends. Only from rest to rest."""
    return s * s * s * s * (35 + s * (-84 + s * (70 - 20 * s)))


def track(frames, t):
    """Place and speed (per ms) at t ms on a path that rests at every frame."""
    for (t0, a), (t1, b) in zip(frames, frames[1:]):
        if t < t1:
            c, s = quintic(a, 0, 0, b, t1 - t0), (t - t0) / (t1 - t0)
            return place(c, s), slope(c, s) / (t1 - t0)
    return frames[-1][1], 0


def brake(p, v, a, goal, ms):
    """Where to come to rest: as far as the speed carries it, never past the goal."""
    e = p + v * ms / 2 + a * ms * ms / 12
    return min(max(e, min(p, goal)), max(p, goal))


class Head:
    def __init__(self, line, push):
        self.line, self.push = line, push
        self.question = {s: packet(s, 2, (56, 8)) for s in IDS}    # position, speed, push, volts, temperature in one answer
        self.p, self.v, self.a = [0.0] * 3, [0.0] * 3, [0.0] * 3     # the expression, counted from the gaze
        self.gaze = [0.0, 0.0]             # tilt and neck: where it looks
        self.turn = None                   # a turn of the gaze under way: curves, start, ms, goal
        self.sway = self.began = None
        self.goal, self.left = (0, 0, 0), 0
        self.silent = [0] * 3
        self.aim = [0.0] * 3               # the part of STICK in use now
        self.past = None                   # the last poses, newest first
        self.unsent = self.late = 0
        self.volts = 99                    # the lowest seen
        self.on = False                    # torque, on any of them
        self.wild = True                   # not at the middle yet: no travel limits
        self.clear()

    def clear(self):
        """Start measuring."""
        self.want = [[999, -999] for _ in range(3)]
        self.did = [[999, -999] for _ in range(3)]
        self.off_by = [[0] * SHIFTS for _ in range(3)]         # the largest gap to the pose of 0, 10, 20... ms ago
        self.duty = [0] * 3

    def start(self):
        line = self.line
        need_all(line)
        for s in IDS:
            centre_for(line, s)            # its reasons not to move
        self.p = [(line.r2(s, 56) - MIDDLE) * 360 / TURN * SIGN[i] for i, s in enumerate(AXES)]
        self.on = True
        for s in IDS:
            line.w(s, TORQUE_LIMIT, self.push & 0xFF, self.push >> 8)
            line.w(s, TORQUE_ON, 1)        # first torque, then goals: torque-on resets the goal
        self.now()
        far = max([abs(p) for p in self.p])
        self.go((0, 0, 0), max(500, int(far * 25)))            # 75 degrees/s at most
        self.go((0, 0, 0), 300)
        self.wild = False

    def off(self):
        if not self.on:
            return True
        ok = True
        for s in IDS:
            for _ in range(5):
                try:
                    self.line.w(s, TORQUE_ON, 0)
                    break
                except Lost:
                    time.sleep_ms(20)
            else:
                ok = False
                print('  COULD NOT SWITCH OFF the %s servo: supply OUTPUT off now.' % NAMES[s])
        return ok

    def now(self):
        """The next stroke starts here and now."""
        self.mark = self.due = time.ticks_us()
        self.waited = False

    def look(self, goal, ms):
        """Turn the gaze, from wherever it is and however fast it moves, while anything else plays on."""
        now = self.gaze_now(True)
        goal = [min(max(g, lo), hi) for g, (lo, hi) in zip(goal, LIMIT)]
        self.turn = [quintic(p, v, a, g, ms) for (p, v, a), g in zip(now, goal)], self.due, ms, goal

    def gaze_now(self, all_of_it=False):
        """Tilt and neck as (place, speed[, acceleration])."""
        if self.turn:
            curves, start, ms, goal = self.turn
            s = time.ticks_diff(self.due, start) / 1000 / ms
            if s < 1:
                if all_of_it:
                    return [(place(c, s), slope(c, s) / ms, bend(c, s) / ms / ms) for c in curves]
                return [(place(c, s), slope(c, s) / ms) for c in curves]
            self.gaze, self.turn = [float(g) for g in goal], None
        return [(g, 0, 0) for g in self.gaze]

    def tick(self, pose, speed):
        """Add gaze and sway to the expression, send the three goals, look at the servos. Speed in degrees per ms."""
        pose, speed = list(pose), list(speed)
        for i, now in enumerate(self.gaze_now()):
            pose[i] += now[0]
            speed[i] += now[1]
        if self.sway:
            p, v = track(self.sway, time.ticks_diff(self.due, self.began) / 1000)
            pose[1] += p
            speed[1] += v
        par = [ACC, 7]
        if self.past is None:
            self.past = [pose] * SHIFTS
        self.past.insert(0, pose)
        self.past.pop()
        for i, s in enumerate(AXES):
            if abs(speed[i]) > 0.002:      # standing still it keeps the last direction
                aim = STICK[i] if speed[i] > 0 else -STICK[i]
                self.aim[i] += min(max(aim - self.aim[i], -0.1), 0.1)
            g = self.past[WAIT[i]][i] + self.aim[i]
            if not self.wild:
                g = min(max(g, LIMIT[i][0]), LIMIT[i][1])
            g = MIDDLE + int(round(SIGN[i] * g * TURN / 360))
            par += [s, 0, g & 0xFF, g >> 8, 0, 0, TOP_SPEED & 0xFF, TOP_SPEED >> 8]
        try:
            self.line.ask(packet(0xFE, 0x83, par), 0, answer=False)
        except Lost:
            self.unsent += 1               # the next one is 10 ms away
            if self.unsent > 5:
                raise
        for i, s in enumerate(AXES):
            try:
                a = self.line.ask(self.question[s], 8)
            except Lost as e:
                bad = self.line.bad[s]
                bad[str(e)] = bad.get(str(e), 0) + 1
                self.silent[i] += 1
                if self.silent[i] >= 5:
                    raise Stop('the %s servo stopped answering (%s).' % (NAMES[s], e))
                continue
            self.silent[i] = 0
            self.line.good[s] += 1
            n = a[0] | a[1] << 8
            is_at = ((-(n & 0x7FFF) if n & 0x8000 else n) - MIDDLE) * 360 / TURN * SIGN[i]
            gap = abs(is_at - pose[i])
            if gap > FAR:
                raise Stop('the %s servo is %d degrees away from its goal. Output off and on, then try again.'
                           % (NAMES[s], gap))
            for x, span in ((pose[i], self.want[i]), (is_at, self.did[i])):
                if x < span[0]:
                    span[0] = x
                if x > span[1]:
                    span[1] = x
            off = self.off_by[i]
            for k in range(SHIFTS):
                gap = abs(is_at - self.past[k][i])
                if gap > off[k]:
                    off[k] = gap
            self.duty[i] = max(self.duty[i], (a[4] | a[5] << 8) & 0x3FF)
            self.volts = min(self.volts, a[6] / 10)

    def go(self, goal, ms, is_soft=False, until=None):
        """One stroke. False if it was cut short after `until` ms; the next stroke then takes over in mid-move."""
        if not self.wild:
            away = [[n[0]] for n in self.gaze_now()] + [[0]]        # keep gaze + expression inside the travel
            if self.turn:
                away = [a + [g] for a, g in zip(away, self.turn[3] + [0])]
            goal = tuple([min(max(g, lo - min(a)), hi - max(a)) for g, (lo, hi), a in zip(goal, LIMIT, away)])
        is_soft = is_soft and not any(self.v) and not any(self.a)
        begin = list(self.p)
        c = [quintic(self.p[i], self.v[i], self.a[i], goal[i], ms) for i in range(3)]
        self.goal, t = goal, 0
        try:
            while True:
                if not self.waited:
                    self.due = time.ticks_add(self.due, TICK)
                    wait = time.ticks_diff(self.due, time.ticks_us())
                    if wait < -TICK:       # fell behind by a whole goal: go on from now
                        self.late += 1
                        self.due = time.ticks_us()
                    elif wait > 0:
                        time.sleep_us(wait)
                self.waited = False
                t = time.ticks_diff(self.due, self.mark) / 1000
                if t >= ms:
                    self.mark = time.ticks_add(self.mark, ms * 1000)     # the next stroke gets the few ms over
                    self.waited = True
                    return True
                if until is not None and t >= until:
                    self.mark = self.due
                    self.waited = True
                    return False
                s = t / ms
                if is_soft:
                    q, w = soft(s), 140 * (s * (1 - s)) ** 3 / ms
                    self.tick([b + (g - b) * q for b, g in zip(begin, goal)], [(g - b) * w for b, g in zip(begin, goal)])
                else:
                    self.tick([place(k, s) for k in c], [slope(k, s) / ms for k in c])
        finally:
            self.rest(c, begin, goal, ms, t, is_soft)

    def rest(self, c, begin, goal, ms, t, is_soft):
        """Where the stroke has got to: place, speed and acceleration, for whatever comes next."""
        s = min(t / ms, 1)
        self.left = ms - t
        if s >= 1:
            self.p, self.v, self.a = [float(g) for g in goal], [0.0] * 3, [0.0] * 3
        elif is_soft:
            h = [g - b for b, g in zip(begin, goal)]
            self.p = [b + k * soft(s) for b, k in zip(begin, h)]
            self.v = [k * 140 * (s * (1 - s)) ** 3 / ms for k in h]
            self.a = [k * 420 * (s * (1 - s)) ** 2 * (1 - 2 * s) / ms / ms for k in h]
        else:
            self.p = [place(k, s) for k in c]
            self.v = [slope(k, s) / ms for k in c]
            self.a = [bend(k, s) / ms / ms for k in c]

    def glide(self):
        """Stop cleanly: finish a stroke that is nearly over, otherwise brake. Gaze and sway brake too."""
        if not self.waited:
            self.now()                     # after Ctrl-C the clock still belongs to the broken-off stroke
        if self.sway:
            p, v = track(self.sway, time.ticks_diff(self.due, self.began) / 1000)
            self.p[1] += p
            self.v[1] += v
            self.sway, self.left = None, max(self.left, GLIDE + 1)
        if self.turn:
            self.look([brake(p, v, a, g, GLIDE) for (p, v, a), g in zip(self.gaze_now(True), self.turn[3])], GLIDE)
        if 0 < self.left <= GLIDE and not self.turn:
            self.go(self.goal, max(20, int(self.left)))
        elif self.left > 0 or self.turn:
            self.go([brake(p, v, a, g, GLIDE) for p, v, a, g in zip(self.p, self.v, self.a, self.goal)], GLIDE)

    def face(self, tilt, neck):
        """Look there and wait until it does; an expression still held is dropped on the way."""
        if self.turn:
            self.go(tuple(self.p), max(20, self.turn[2] - time.ticks_diff(self.due, self.turn[1]) // 1000 + 20))
        ms = max(700, int(12 * max(abs(tilt - self.gaze[0]), abs(neck - self.gaze[1]))))
        self.look((tilt, neck), ms)
        self.go((0, 0, 0), ms + 20, True)
        self.gaze_now()

    def play(self, name, full):
        """One expression from its first frame to its last, then a quarter second to settle."""
        frames = MOVES['search' if name == 'stop' else name][full]
        first = frames[0][1:]
        if name in FRONT and (self.turn or any(self.gaze)):
            self.face(0, 0)
        if tuple(self.p) != tuple([float(x) for x in first]):
            self.go(first, 700, True)
        gc.collect()                       # now, not in the middle of a nod
        self.now()
        self.go(first, 400)
        self.clear()
        if name in SWAY:
            self.sway, self.began = SWAY[name][full], self.mark
        for (t0, *_), (t1, *pose) in zip(frames, frames[1:]):
            until = STOP_AT - t0 if name == 'stop' and t1 > STOP_AT else None
            if not self.go(pose, t1 - t0, name in SOFT or (name == 'wake' and t0 == 0), until):
                self.glide()
                break
        self.sway = None
        self.go(tuple(self.p), 250)
        return self.verdict(name)

    def verdict(self, name):
        """Did every servo that had to move get there? A fifth of the move, or 1.5 degrees, may be missing or too much."""
        ok, words = True, []
        for i, s in enumerate(AXES):
            (lo, hi), (dlo, dhi) = self.want[i], self.did[i]
            if hi - lo < 1:
                continue
            may = max(1.5, 0.2 * max(abs(lo), abs(hi)))
            wrong = '  TOO SHORT' if max(dlo - lo, hi - dhi) > may else '  TOO FAR' if max(lo - dlo, dhi - hi) > may else ''
            ok = ok and not wrong
            off = self.off_by[i]
            best = min(off)
            late = '%d ms late' % (off.index(best) * 10) if off[0] - best > 0.5 else 'delay too small to see'
            words.append('%s asked %+.0f to %+.0f, did %+.1f to %+.1f, %s, otherwise within %.1f, push %d%%%s' % (
                NAMES[s], lo, hi, dlo, dhi, late, best, self.duty[i] // 10, wrong))
        print('%-10s  %s' % (name, ('\n' + ' ' * 12).join(words)))
        return ok


def looks(word):
    """'right30' -> (1, 30): axis and degrees. None for any other word."""
    for w, (axis, sign) in LOOKS.items():
        if word.startswith(w) and word[len(w):].isdigit():
            return axis, sign * int(word[len(w):])
    return None


def run(*words):
    full = 'full' in words
    names = []
    for w in words:
        if w != 'full':
            names += SHOWS.get(w, (w,))
    unknown = [n for n in names if n not in MOVES and n not in ('stop', 'front', 'follow') and not looks(n)]
    if unknown or not names:
        print('FAIL: say one or more of: ' + ' '.join(list(MOVES) + ['stop'] + list(SHOWS)) +
              ', full for the big version, and left30 right30 up10 down10 front follow to look around.')
        return False
    line = head = None
    fault = None
    try:
        line = Line()
        head = Head(line, PUSH[full])
        try:
            head.start()
            print('In the middle. %s, torque limit %d %%' % ('Full size' if full else 'Small size', head.push // 10))
            short = []
            tilt = neck = 0
            for k, n in enumerate(names):
                at = looks(n)
                if at or n == 'front':
                    tilt, neck = (at[1], neck) if at and at[0] == 0 else (tilt, at[1]) if at else (0, 0)
                    head.face(tilt, neck)
                    print('looks %.0f %s, %.0f %s' % (abs(head.gaze[0]), 'down' if head.gaze[0] > 0 else 'up',
                                                       abs(head.gaze[1]), 'left' if head.gaze[1] < 0 else 'right'))
                elif n == 'follow':
                    head.face(tilt, -25)
                    ms = sum([1350 + MOVES[m][full][-1][0] for m in names[k + 1:] if m in MOVES])
                    head.look((tilt, 25), max(ms, 1000))
                    neck = 25
                else:
                    if n in FRONT:
                        tilt = neck = 0
                    if not head.play(n, full):
                        short.append(n)
            head.face(0, 0)
            head.go((0, 0, 0), 300)
            if short:
                fault = 'a servo went too short or too far in: ' + ', '.join(short)
        except KeyboardInterrupt:
            fault = 'stopped by hand.'
            head.glide()
        finally:
            if not head.off():
                fault = 'a servo is still on.'
        line.report()
        print('  lowest supply %.1f V, goals sent late %d, not sent %d' % (head.volts, head.late, head.unsent))
        print('  ' + ', '.join(['%s %d C' % (NAMES[s], line.r1(s, TEMP)) for s in IDS]))
        wrong = ['%s: %s' % (NAMES[s], flags(b)) for s, b in [(s, line.r1(s, STATUS)) for s in IDS] if b]
        if wrong:
            fault = 'errors: ' + '; '.join(wrong)
        elif not fault and line.failed():
            fault = 'some answers were lost or damaged.'
    except Stop as e:
        fault = str(e)
    except Lost as e:
        fault = 'the line broke off (%s). Output off, check the plugs, then ./servos.sh find.' % e
    except KeyboardInterrupt:
        fault = 'stopped by hand.'
    finally:
        if line:
            line.close()
    print('FAIL: ' + fault if fault else 'PASS: ' + ' '.join(words))
    return not fault
