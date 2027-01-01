#!/usr/bin/env python3
"""Desk test 1: neck, tilt and roll servo together on one line (04-hand-wired section 7, guide visuals/three-servos).

Adapter FE-URT-1 with its switch on 3.3V, 7.0 V and 1 A limit into V1/G. Run from project/03-build/bench:

    .venv/bin/python three_servos.py find        # exactly servos 1, 2 and 3 answer
    .venv/bin/python three_servos.py read        # 10,000 reads from each, taking turns
    .venv/bin/python three_servos.py move        # one after the other, small and slow
    .venv/bin/python three_servos.py together    # all three at once, still reading

Every command ends with PASS or FAIL. The moves switch torque off at the end, also after Ctrl-C or an error.
One servo alone: feetech_check.py. Register notes: archive/custom-pcbs/04-pcbs/feetech-link-contract.md.
"""
import argparse
import sys
import time

from scservo_sdk import COMM_SUCCESS, GroupSyncWrite, SCS_TOHOST

from feetech_check import (ACC, COUNTS_PER_TURN, LOAD, MAX_ANGLE, MIN_ANGLE, MODE, POS, STATUS, TEMP, TORQUE_ENABLE,
                           TORQUE_LIMIT, VOLT, Bus, deg, find_port, scan_ids, status_text)

NAMES = {1: "neck", 2: "tilt", 3: "roll"}
IDS = list(NAMES)
MAX_SUPPLY = 7.6   # V. The head servos are rated to 7.4 V; the servos report in 0.1 V steps
MIN_SUPPLY = 6.0   # V. Below this the neck servo is under its own rating
CLOSE = 40         # counts (3.5 degrees): the neck servo was up to 21 off at a 20 % torque limit on 20 December


class Line:
    """Reads that count every missing or damaged answer, per servo."""

    def __init__(self, bus):
        self.bus = bus
        self.good = dict.fromkeys(IDS, 0)
        self.bad = {sid: {} for sid in IDS}

    def pos(self, sid):
        value, result, _ = self.bus.pk.read2ByteTxRx(self.bus.port, sid, POS)
        if result != COMM_SUCCESS:
            why = self.bus.pk.getTxRxResult(result)
            self.bad[sid][why] = self.bad[sid].get(why, 0) + 1
            return None
        self.good[sid] += 1
        return SCS_TOHOST(value, 15)

    def failed(self, sid=None):
        return sum(sum(self.bad[s].values()) for s in ([sid] if sid else IDS))

    def report(self):
        for sid in IDS:
            n = self.failed(sid)
            print(f"  {sid} {NAMES[sid]:<5} {self.good[sid] + n:6d} reads, {n} failed")
            for why, k in self.bad[sid].items():
                print(f"           {k} x {why}")


def gap(pos, goal):
    """Shortest way from goal to pos: a servo resting at its zero point flickers between 0 and 4095."""
    half = COUNTS_PER_TURN // 2
    return (pos - goal + half) % COUNTS_PER_TURN - half


def verdict(ok, good, bad):
    print(f"PASS: {good}" if ok else f"FAIL: {bad}")
    return 0 if ok else 1


def check_supply(bus):
    for sid in IDS:
        volts = bus.r1(sid, VOLT) / 10
        if volts > MAX_SUPPLY:
            sys.exit(f"STOP: {volts:.1f} V at the {NAMES[sid]} servo. The head servos take 7.4 V at most. "
                     "Output off, then set the supply to 7.00 V.")
        if volts < MIN_SUPPLY:
            sys.exit(f"Only {volts:.1f} V at the {NAMES[sid]} servo. Set the supply to 7.00 V; "
                     "if it is, a plug or a V1/G screw is loose.")


def need_all(bus):
    missing = [f"{sid} ({NAMES[sid]})" for sid in IDS if bus.ping(sid) is None]
    if missing:
        sys.exit("No answer from " + ", ".join(missing) + ". Run 'find' first.")
    check_supply(bus)


def cmd_find(bus):
    print("Asking every number from 0 to 252 (about 10 s)...", flush=True)
    found = [sid for sid, _ in scan_ids(bus, range(253))]
    for sid in found:
        if sid not in NAMES:
            print(f"  {sid} ?      answers, but no servo of ours has this number")
            continue
        status = bus.r1(sid, STATUS)
        print(f"  {sid} {NAMES[sid]:<5} {bus.r1(sid, VOLT) / 10:.1f} V  {bus.r1(sid, TEMP)} °C  "
              f"at {deg(SCS_TOHOST(bus.r2(sid, POS), 15)):.0f}°  errors: {status_text(status)}")
    missing = [f"{sid} ({NAMES[sid]})" for sid in IDS if sid not in found]
    if found == IDS:
        check_supply(bus)
    return verdict(found == IDS, "1, 2 and 3 answer, nobody else.",
                   ("missing " + ", ".join(missing)) if missing else "an extra number answers.")


def cmd_read(bus, count):
    need_all(bus)
    line, t0 = Line(bus), time.time()
    print(f"{count} reads from each servo, taking turns...", flush=True)
    for i in range(count):
        for sid in IDS:
            line.pos(sid)
        if (i + 1) % max(1, count // 4) == 0:
            print(f"  {(i + 1) * 3} reads, {line.failed()} failed", flush=True)
        if line.failed() >= 100:
            print("  Stopped early: 100 failures are enough to know.")
            break
    print(f"Done in {time.time() - t0:.1f} s")
    line.report()
    return verdict(line.failed() == 0, "every answer came back clean.", "some answers were lost or damaged.")


def centre_for(bus, sid, delta):
    status = bus.r1(sid, STATUS)
    if status:
        sys.exit(f"The {NAMES[sid]} servo reports: {status_text(status)}. Not moving.")
    if bus.r1(sid, MODE) != 0:
        sys.exit(f"The {NAMES[sid]} servo is not in position mode. Not moving.")
    lo, hi = bus.r2(sid, MIN_ANGLE), bus.r2(sid, MAX_ANGLE)
    if hi <= lo:  # 0/0 means no limits on some firmware
        lo, hi = 0, COUNTS_PER_TURN - 1
    start = SCS_TOHOST(bus.r2(sid, POS), 15)
    if min(start, COUNTS_PER_TURN - 1 - start) < 30:  # 0 or 4095? It could set off the long way round
        sys.exit(f"The {NAMES[sid]} servo sits right on its zero point. Not moving. Supply output off, "
                 "turn its shaft a quarter turn by hand, output on, then try again.")
    return min(max(start, lo + delta + 50), hi - delta - 50)


def sweep(bus, line, moving, path, args):
    """Swing the servos in `moving` through `path` (counts from each one's centre). True if all arrived."""
    centre = {sid: centre_for(bus, sid, args.delta) for sid in moving}
    arrived = True
    try:
        for sid in moving:
            bus.w2(sid, TORQUE_LIMIT, args.torque)
            bus.w1(sid, TORQUE_ENABLE, 1)  # first torque, then goals: torque-on resets the goal (7 December)
        for step in path:
            group = GroupSyncWrite(bus.port, bus.pk, ACC, 7)
            for sid in moving:
                goal = centre[sid] + step
                group.addParam(sid, [args.acc, goal & 0xFF, goal >> 8, 0, 0, args.speed & 0xFF, args.speed >> 8])
            group.txPacket()  # one message, all start together
            t0, last = time.time(), {}
            while time.time() - t0 < args.settle:
                for sid in IDS:
                    pos = line.pos(sid)
                    if pos is None or sid not in moving:
                        continue
                    last[sid] = pos
                    if abs(gap(pos, centre[sid])) > args.delta + 150:
                        sys.exit(f"STOPPED: the {NAMES[sid]} servo ran past its range. Torque is off. "
                                 "Supply output off and on, then try again.")
            words = []
            for sid in moving:
                off = gap(last[sid], centre[sid] + step) if sid in last else None
                arrived = arrived and off is not None and abs(off) <= CLOSE
                words.append(f"{NAMES[sid]} " + ("no answer" if off is None else f"{off:+d}"))
            print(f"  {deg(step):+5.0f}°   off by (counts): " + ", ".join(words), flush=True)
    finally:
        for sid in moving:
            for _ in range(3):  # each servo by itself, so one silent servo can't keep the others on
                try:
                    bus.w1(sid, TORQUE_ENABLE, 0)
                    break
                except IOError:
                    time.sleep(0.02)
            else:
                arrived = False
                print(f"  COULD NOT SWITCH OFF the {NAMES[sid]} servo: supply OUTPUT off now.")
    return arrived


def finish(bus, line, arrived):
    line.report()
    hot = [f"{NAMES[sid]} {bus.r1(sid, TEMP)} °C" for sid in IDS]
    print("  " + ", ".join(hot))
    flags = [f"{NAMES[sid]}: {status_text(s)}" for sid in IDS if (s := bus.r1(sid, STATUS))]
    if flags:
        print("  errors: " + "; ".join(flags))
    return verdict(arrived and not line.failed() and not flags, "they moved, and every answer came back clean.",
                   "look at the lines above.")


def cmd_move(bus, args):
    need_all(bus)
    line, arrived = Line(bus), True
    for sid in IDS:
        centre_for(bus, sid, args.delta)  # find a reason not to move before the first one starts
    for sid in IDS:
        print(f"Now the {NAMES[sid]} servo ({sid})", flush=True)
        arrived = sweep(bus, line, [sid], [0, args.delta, -args.delta, 0], args) and arrived
    return finish(bus, line, arrived)


def cmd_together(bus, args):
    need_all(bus)
    line = Line(bus)
    print("All three together", flush=True)
    d = args.delta
    return finish(bus, line, sweep(bus, line, IDS, [0, d, -d, d, -d, 0], args))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("command", choices=["find", "read", "move", "together"])
    ap.add_argument("--port", help="serial port (found automatically if only one)")
    ap.add_argument("--count", type=int, default=10000, help="read: how many from each servo")
    ap.add_argument("--delta", type=int, default=200, help="counts to each side (200 = 18 degrees)")
    ap.add_argument("--speed", type=int, default=400, help="counts per second")
    ap.add_argument("--acc", type=int, default=20)
    ap.add_argument("--torque", type=int, default=300, help="torque limit, 300 = 30 %%")
    ap.add_argument("--settle", type=float, default=1.5, help="seconds per swing")
    args = ap.parse_args()
    if not (0 < args.speed <= 1000 and 0 < args.acc <= 254 and 0 < args.torque <= 500 and 0 < args.delta <= 500):
        sys.exit("Keep speed 1-1000, acc 1-254, torque 1-500 and delta 1-500 (0 would mean full speed).")

    bus = Bus(find_port(args.port), 1000000)
    try:
        if args.command == "find":
            return cmd_find(bus)
        if args.command == "read":
            return cmd_read(bus, args.count)
        return (cmd_move if args.command == "move" else cmd_together)(bus, args)
    except IOError as exc:
        sys.exit(f"FAIL: the line broke off ({exc}). Supply OUTPUT off, check the plugs, then run 'find'.")
    except KeyboardInterrupt:
        sys.exit("Stopped.")
    finally:
        bus.port.closePort()


if __name__ == "__main__":
    sys.exit(main())
