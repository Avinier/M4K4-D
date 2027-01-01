#!/usr/bin/env python3
"""Writes servo-line-esp32.html, the flat guide for desk test 2. Edit here, then:  python3 build.py
Pin order: Espressif ESP32-S3-DevKitC-1, seen from above with the USB sockets to the left."""
from pathlib import Path

P = 14                                   # px per breadboard hole
TOP = ['G', '5V', '14', '13', '12', '11', '10', '9', '46', '3', '8', '18', '17', '16', '15', '7', '6', '5', '4', 'RST', '3V3', '3V3']
BOT = ['G', 'G', '19', '20', '21', '47', '48', '45', '0', '35', '36', '37', '38', '39', '40', '41', '42', '2', '1', 'RX', 'TX', 'G']


def t(x, y, s, cls='', a='middle'):
    return f'<text x="{x}" y="{y}" class="{cls}" text-anchor="{a}">{s}</text>'


def box(x, y, w, h, cls, r=6):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" class="{cls}"/>'


def wire(d, c):
    return f'<path d="{d}" class="we"/><path d="{d}" class="w {c}"/>'


def svg(w, h, label, body, caption):
    return (f'<figure><div class="scroll"><svg viewBox="0 0 {w} {h}" role="img" aria-label="{label}">{body}</svg></div>'
            f'<figcaption>{caption}</figcaption></figure>')


def clip(x, y, c):                       # crocodile clip, mouth to the left
    return (f'<path d="M{x} {y} l34 -9 h26 v18 h-26 z" class="clip {c}"/><path d="M{x+4} {y} h30" class="teeth"/>')


def overview():
    b = ''
    b += wire('M118 92 H190', 'grey') + t(154, 82, 'USB', 's')
    b += wire('M330 76 H400', 'white') + wire('M330 108 H400', 'black')
    b += t(365, 66, 'data', 's') + t(365, 126, 'ground', 's')
    b += wire('M452 92 H520', 'grey') + wire('M610 92 H660', 'grey')
    b += wire('M730 80 C760 80 760 52 786 52', 'grey') + wire('M730 104 C760 104 760 132 786 132', 'grey')
    b += wire('M414 210 V118', 'red') + wire('M438 210 V118', 'black')
    b += box(18, 62, 100, 60, 'dev') + t(68, 97, 'Mac', 'b')
    b += box(190, 54, 140, 76, 'esp') + t(260, 86, 'ESP32', 'b inv') + t(260, 106, 'on its breadboard', 's inv')
    b += box(400, 66, 52, 52, 'plug') + t(426, 50, 'loose plug', 's')
    b += box(520, 58, 90, 68, 'srv') + t(565, 88, 'neck', 'b inv') + t(565, 107, '1', 's inv')
    b += box(660, 66, 70, 52, 'hub') + t(695, 88, 'small', 's') + t(695, 103, 'board', 's')
    b += box(786, 26, 76, 52, 'srv') + t(824, 50, 'tilt', 'b inv') + t(824, 68, '2', 's inv')
    b += box(786, 106, 76, 52, 'srv') + t(824, 130, 'roll', 'b inv') + t(824, 148, '3', 's inv')
    b += box(356, 210, 140, 46, 'dev') + t(426, 230, 'bench supply', 'b') + t(426, 247, '7.00 V · 1.000 A', 's')
    b += ('<path d="M512 176 H868" class="brace"/>' + t(690, 196, 'stays plugged together from last time', 's'))
    return svg(880, 270, 'The ESP32 takes the place of the adapter. The supply feeds the loose plug directly.', b,
               'The ESP32 takes the adapter’s place. Power goes from the supply straight into the loose plug, never through the breadboard.')


def plug(meter):
    b = ''
    ys = {'black': 78, 'red': 108, 'white': 138}
    for c, y in ys.items():
        b += wire(f'M20 {y} H130', c)
    b += t(22, 60, 'to the neck servo', 's', 'start')
    b += box(130, 58, 84, 100, 'plug', 5)
    for c, y in ys.items():
        b += box(186, y - 7, 28, 14, 'hole', 2) + f'<path d="M192 {y} H226" class="pin"/>' + box(226, y - 7, 44, 14, 'jh ' + c, 3)
    b += t(172, 180, 'loose plug', 's')
    b += wire('M270 78 C330 78 330 48 400 48', 'black') + box(400, 41, 44, 14, 'jh black', 3) + '<path d="M444 48 H486" class="pin"/>'
    b += wire('M270 108 H400', 'red') + box(400, 101, 44, 14, 'jh red', 3) + '<path d="M444 108 H486" class="pin"/>'
    b += wire('M270 138 C330 138 330 190 400 190', 'white') + box(400, 183, 44, 14, 'jh white', 3) + '<path d="M444 190 H476" class="pin"/>'
    # second pin in the black clip: the wire to row D
    b += wire('M300 14 H400', 'black') + box(400, 7, 44, 14, 'jh black', 3) + '<path d="M444 14 C460 14 462 40 486 44" class="pin"/>'
    b += t(292, 18, 'to row D (step 4)', 's', 'end')
    b += clip(470, 46, 'black') + clip(470, 108, 'red')
    b += wire('M530 46 H640', 'black') + wire('M530 108 H640', 'red')
    b += box(640, 20, 150, 116, 'dev') + t(715, 50, 'bench supply', 'b') + t(715, 78, '7.00 V', 'lcd') + t(715, 102, '1.000 A', 'lcd')
    b += t(715, 124, 'output on' if meter else 'output off', 's ' + ('ok' if meter else 'warn'))
    if meter:
        b += '<path d="M522 56 C560 84 626 66 626 104 V190" class="probe k"/>'
        b += '<path d="M560 216 H500 V120" class="probe r"/><path d="M500 190 H478" class="probe r"/>'
        b += box(560, 190, 230, 56, 'dev') + t(675, 212, 'meter, DC volts', 'b') + t(675, 232, 'black probe stays on the black clip', 's')
        b += box(508, 138, 108, 22, 'tag') + t(562, 153, '1  reads +7.0 V', 's')
        b += box(300, 208, 176, 22, 'tag') + t(388, 223, '2  reads 3.4 V or less', 's')
        cap = 'Red probe first on the red clip (1), then on the white jumper’s free end (2).'
    else:
        b += t(486, 194, 'free end, touches nothing yet', 's', 'start')
        cap = 'Black on black, red on red, white on white. The black clip holds two pins: the plug’s, and the wire that goes to row D later.'
    return svg(810, 256 if meter else 206, 'Three jumper wires in the loose servo plug, clipped to the bench supply.', b, cap)


def resistor(x1, x2, y, bands, label, ly):
    m = (x1 + x2) / 2
    b = f'<path d="M{x1} {y} H{x2}" class="leg"/>' + box(m - 15, y - 6, 30, 12, 'res', 5)
    for i, c in enumerate(bands):
        b += f'<rect x="{m - 12 + i * 5.2}" y="{y - 6}" width="2.8" height="12" fill="{c}"/>'
    return b + t(m, ly, label, 'b')


def board():
    X0, Y0 = 62, 110                     # first column, row j
    col = lambda i: X0 + i * P
    jy = [Y0 + k * P for k in range(5)]                    # upper half
    by = [Y0 + (7 + k) * P for k in range(5)]              # lower half
    b = box(34, Y0 - 22, 666, 12 * P + 32, 'bb', 8)
    for i in range(45):
        for y in jy + by:
            b += f'<circle cx="{col(i)}" cy="{y}" r="2.1" class="h"/>'
    # ESP32: pins in the 2nd hole from each edge
    b += box(22, jy[1] - 9, 22 * P + 44, 9 * P + 18, 'esp', 6)
    b += box(6, jy[1] + 8, 30, 34, 'usb', 3) + box(6, by[3] - 42, 30, 34, 'usb', 3)
    used_t, used_b = {4: 'green', 20: 'orange'}, {0: 'black'}
    for i in range(22):
        b += f'<circle cx="{col(i)}" cy="{jy[1]}" r="3.4" class="gp {"on" if i in used_t else ""}"/>'
        b += f'<circle cx="{col(i)}" cy="{by[3]}" r="3.4" class="gp {"on" if i in used_b else ""}"/>'
        b += (f'<text transform="translate({col(i) + 3.5} {jy[1] + 10}) rotate(90)" class="pl {"on" if i in used_t else ""}">{TOP[i]}</text>')
        b += (f'<text transform="translate({col(i) + 3.5} {by[3] - 9}) rotate(-90)" class="pl {"on" if i in used_b else ""}">{BOT[i]}</text>')
    b += t(214, 201, 'ESP32', 'b inv') + t(60, 201, 'USB end', 's inv', 'start')
    A, B, C, D = col(26), col(32), col(26), col(32)
    for x, ys, n in ((A, jy, 'A'), (B, jy, 'B'), (C, by, 'C'), (D, by, 'D')):
        b += f'<rect x="{x - 6}" y="{ys[0] - 6}" width="12" height="{4 * P + 12}" rx="6" class="row"/>'
        lx, ly = x + (-22 if n in 'AC' else 22), ys[4] if n in 'AB' else ys[0]
        b += f'<circle cx="{lx}" cy="{ly}" r="10" class="let"/>' + t(lx, ly + 5, n, 'b inv')
    b += resistor(A, B, jy[4], ('#7a4a24', '#111', '#111', '#7a4a24', '#7a4a24'), '1 kΩ', jy[4] - 12)
    b += resistor(C, D, by[0], ('#7a4a24', '#111', '#111', '#111', '#7a4a24'), '100 Ω', by[0] + 22)
    # wires, upper half
    b += wire(f'M{col(4)} {jy[0]} V42 H{B} V{jy[0]}', 'green')
    b += wire(f'M{col(20)} {jy[0]} V78 H{A} V{jy[0]}', 'orange') + wire(f'M{B} {jy[2]} H760', 'white')
    b += t(col(4) - 8, 46, 'from 12', 's', 'end') + t(col(20) - 8, 82, 'from 3V3', 's', 'end')
    b += t(766, jy[2] + 4, 'white jumper', 's', 'start')
    # wires, lower half
    yb = by[4]
    b += wire(f'M{col(0)} {yb} V{yb + 40} H{C} V{by[3]}', 'black') + wire(f'M{D} {by[3]} V{yb + 40} H760', 'black')
    b += t(col(0) + 10, yb + 34, 'from G', 's', 'start') + t(766, yb + 44, 'black clip', 's', 'start')
    return svg(850, 340, 'Breadboard with the ESP32 and four rows A to D: 3.3 volt, data, ground, ground to the servos.', b,
               'Seen from above, USB sockets to the left. A to D are any four free rows with at least three rows between them. The five holes of a row are joined inside.')


STEPS = [
    ('Take the adapter out', '', [
        'Supply output off. The adapter’s USB cable out of the Mac.',
        'Pull the neck servo’s cable out of the red adapter. That end is now the loose plug.',
        'Take the red and black jumper wires out of the adapter’s V1 and G screws.',
        'Leave the rest plugged together: neck servo, small board, tilt, roll.'],
     None, None),
    ('Power into the loose plug', plug(False), [
        'Push one jumper wire into each of the plug’s three holes: black at the black wire, red at the red one, a white or light one at the white one.',
        'Red clip on the red jumper’s other end. Tape over the bare metal.',
        'Black clip on the black jumper’s other end, <b>together with one more black jumper</b>. That one goes to row D in step 4. The plug’s own black jumper never goes to row D.',
        'Tape the three jumpers to the plug so none can slip out.'],
     'Red is 7 V. It never goes to the breadboard or the ESP32: that would kill the ESP32 at once. And if the servos lose their black wire, their 7 V comes out of the white one.', None),
    ('Measure twice', plug(True), [
        'Supply at 7.00 V and 1.000 A. Output on.',
        'Black probe on the black clip, red probe on the red clip: <b>+7.0 V</b>, no minus sign.',
        'Red probe on the white jumper’s free end: <b>3.4 V or less</b>. Even 0 is fine.',
        'Output off.'],
     'White shows more than 3.4 V? Output off. The plug’s black jumper has no contact with the black clip. Don’t connect white to the ESP32 until this is right.', None),
    ('Wire the breadboard', board(), [
        'Output off, USB out. The motor wires can stay in the ESP32.',
        'Pick four free rows and fill them from the table.',
        'At the ESP32, use the free hole beside the pin. If there is none, share the pin’s hole, at a slant from outside.',
        'Resistor legs are thin. Fold their ends double with pliers so they hold, and keep them apart from everything else.'],
     '3V3 is at the end <b>away</b> from the USB sockets. On the same side, near the USB end, is 5V: not that one. I can’t see that mistake from here, so look twice.',
     [('Row', 'What goes in', 'Job'),
      ('A', 'wire to <b>3V3</b> · one leg of the 1 kΩ', 'lets the data wire rise'),
      ('B', 'other leg of the 1 kΩ · wire to <b>12</b> · the white jumper from the plug', 'data'),
      ('C', 'one leg of the 100 Ω · wire to <b>G</b>, on the other side, at the USB end', 'ground'),
      ('D', 'other leg of the 100 Ω · the jumper from the black clip', 'ground to the servos')]),
    ('Check the contacts', '', [
        'USB cable from the Mac into the ESP32’s socket marked <b>UART</b>. Supply output still off.',
        'Tell me <b>“wires”</b>. I see from here which wire makes contact and whether the resistors are swapped.',
        'To watch it yourself while you push: open Terminal and run <code>cd ~/robotics/makad/project/03-build/bench && ./servos.sh live</code>. It ends by itself when all is good.',
        'Nothing connects? Press the ESP32 itself firmly into the breadboard first.'],
     None, None),
    ('Output on, four runs', '', [
        'Output on. Read the amps: about <b>0.06 A</b>, and nothing moves.',
        'Flags clear, hands away, one finger near OUTPUT.',
        'Say the four words below, one after the other. Wait for my answer each time.'],
     'More than 0.2 A with nothing moving, the C.C. light, or a strange smell: output off at once.',
     [('Say', 'What happens', 'Pass'),
      ('find', 'I ask every number who is there. Nothing moves.', '1, 2 and 3 answer, nobody else'),
      ('read', '10,000 questions to each servo. Nothing moves.', '0 lost'),
      ('move', 'Neck, then tilt, then roll: 18° each way. About 20 seconds.', 'right order, 0 lost'),
      ('together', 'All three at once, about 9 seconds. Watch the highest amps.', '0 lost, C.C. light off')]),
    ('Switch off', '', [
        'Supply output off <b>first</b>, then the USB cable.',
        'Leave the breadboard wired. This test runs once more later, with the drive motors on.'],
     None, None),
]

FAULTS = [
    ('“Pin 12 doesn’t reach row B”', 'Press the ESP32 firmly into the breadboard. Then push in again: the wire on 12, the 3V3 wire, both legs of the 1 kΩ.'),
    ('“Something holds row B up”', 'Output off at once. The plug’s black jumper isn’t in contact with the black clip. With the output already off: the resistors are swapped, or 3V3 sits in row B.'),
    ('Nobody answers', 'Output on? Then output off and meter on Ω: black clip to a G pin must read about 100. If not, row C or D is loose.'),
    ('Only one or two answer', 'A plug at the small board or the neck servo isn’t fully in.'),
    ('Some answers lost', 'Keep the white wire away from the red one, and push the G wire in again. Then tell me the numbers.'),
]


def table(rows):
    h, *r = rows
    return ('<div class="scroll"><table><thead><tr>' + ''.join(f'<th>{c}</th>' for c in h) + '</tr></thead><tbody>'
            + ''.join('<tr><td class="k">' + x[0] + '</td>' + ''.join(f'<td>{c}</td>' for c in x[1:]) + '</tr>' for x in r)
            + '</tbody></table></div>')


def step(n, s):
    title, fig, lines, warn, tab = s
    return (f'<section class="step" id="s{n}"><h2><span class="n">{n}</span>{title}</h2><ol>'
            + ''.join(f'<li>{x}</li>' for x in lines) + '</ol>' + (table(tab) if tab else '') + fig
            + (f'<p class="warn">{warn}</p>' if warn else '') + '</section>')


CSS = """
:root{--bg:#eef0ee;--panel:#fafbfa;--ink:#141b22;--muted:#515c67;--line:#cdd4da;--accent:#1d5c9e;--warn:#96330f;--warn-bg:#f7e4da;--ok:#246238;
 --dev:#dfe4e8;--esp:#25303a;--srv:#3d4650;--hub:#2f6f8f33;--bb:#fff;--hole:#9aa4ad;--row:#f3cf5b88;--plug:#f4f2ea;--edge:#6b7680;
 --red:#cc3a31;--black:#2a2f35;--white:#fff;--grey:#97a1ab;--blue:#2f65c2;--green:#2b8f4c;--orange:#dd7420;--wedge:#55606b;color-scheme:light}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#0f1316;--panel:#161c21;--ink:#e4eaf0;--muted:#a3aeb9;--line:#2c363f;--accent:#86b6f0;--warn:#f6a983;--warn-bg:#38211a;--ok:#86d29b;
 --dev:#242d35;--esp:#05080b;--srv:#0b0f13;--hub:#2f6f8f66;--bb:#222a31;--hole:#56626d;--row:#c79a2266;--plug:#3a3d3c;--edge:#7e8a95;--black:#05070a;--white:#f3f3ee;--wedge:#a9b4be;color-scheme:dark}}
:root[data-theme="dark"]{--bg:#0f1316;--panel:#161c21;--ink:#e4eaf0;--muted:#a3aeb9;--line:#2c363f;--accent:#86b6f0;--warn:#f6a983;--warn-bg:#38211a;--ok:#86d29b;
 --dev:#242d35;--esp:#05080b;--srv:#0b0f13;--hub:#2f6f8f66;--bb:#222a31;--hole:#56626d;--row:#c79a2266;--plug:#3a3d3c;--edge:#7e8a95;--black:#05070a;--white:#f3f3ee;--wedge:#a9b4be;color-scheme:dark}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 "IBM Plex Sans",system-ui,-apple-system,"Segoe UI",sans-serif}
main{max-width:900px;margin:0 auto;padding:28px 16px 56px;display:grid;gap:18px;grid-template-columns:minmax(0,1fr)}
h1,h2{font-family:"Archivo","Helvetica Neue",Arial,sans-serif;line-height:1.15;margin:0;text-wrap:balance}
h1{font-size:clamp(1.7rem,4vw,2.3rem);font-weight:800}
h2{font-size:1.3rem;font-weight:700;display:flex;gap:12px;align-items:center}
.lede{margin:0;color:var(--muted);max-width:66ch}
.n{flex:none;width:32px;height:32px;border-radius:50%;background:var(--accent);color:var(--bg);display:grid;place-items:center;font-size:1rem}
.step,.kit,.faults{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:18px;display:grid;gap:14px;grid-template-columns:minmax(0,1fr)}
ol,ul{margin:0;padding-left:1.35em;display:grid;gap:6px;max-width:70ch}
li::marker{color:var(--accent);font-weight:600}
figure{margin:0;display:grid;gap:8px;min-width:0;grid-template-columns:minmax(0,1fr)}
.scroll{overflow-x:auto;min-width:0}
svg{display:block;width:100%;min-width:700px;height:auto}
figcaption{color:var(--muted);font-size:14px;line-height:1.45;max-width:76ch}
.warn{margin:0;background:var(--warn-bg);color:var(--warn);border-radius:8px;padding:10px 14px;font-weight:500}
table{border-collapse:collapse;width:100%;font-size:15px}
th{text-align:left;color:var(--muted);font-size:13px;font-weight:500;padding:0 12px 6px 0}
td{border-top:1px solid var(--line);padding:8px 12px 8px 0;vertical-align:top}
td.k{font-weight:600;white-space:nowrap}.faults td.k{white-space:normal;min-width:160px}
.foot{color:var(--muted);font-size:14px;margin:0;max-width:76ch}
code{font:13.5px "IBM Plex Mono",ui-monospace,Menlo,monospace}
svg text{fill:var(--ink);font-family:"IBM Plex Sans",system-ui,sans-serif}
.s{font-size:13px}.b{font-size:15px;font-weight:600}svg .inv{fill:#fff}svg .s.ok{fill:var(--ok);font-weight:600}svg text.warn{fill:var(--warn);font-weight:600}
.lcd{font:600 19px "IBM Plex Mono",ui-monospace,monospace}
.dev{fill:var(--dev);stroke:var(--edge)}.esp{fill:var(--esp);stroke:var(--edge)}.srv{fill:var(--srv);stroke:var(--edge)}.hub{fill:var(--hub);stroke:var(--edge)}
.plug{fill:var(--plug);stroke:var(--edge)}.hole{fill:#14181c}.tag{fill:var(--panel);stroke:var(--accent)}.usb{fill:#b4bcc3;stroke:#6b7680}
.we{fill:none;stroke:var(--wedge);stroke-width:6.5;stroke-linecap:round;stroke-linejoin:round}.w{fill:none;stroke-width:4.5;stroke-linecap:round;stroke-linejoin:round}
.w.red{stroke:var(--red)}.w.black{stroke:var(--black)}.w.white{stroke:var(--white)}.w.grey{stroke:var(--grey)}.w.blue{stroke:var(--blue)}.w.green{stroke:var(--green)}.w.orange{stroke:var(--orange)}
.jh{stroke:var(--wedge)}.jh.red,.clip.red{fill:var(--red)}.jh.black,.clip.black{fill:var(--black)}.jh.white{fill:var(--white)}.clip{stroke:var(--wedge)}.teeth{stroke:#cfd6dc;stroke-width:2;stroke-dasharray:3 2}
.pin,.leg{fill:none;stroke:#a7afb7;stroke-width:3}.leg{stroke-width:2.4}.res{fill:#8fc1dd;stroke:#4c7389}
.probe{fill:none;stroke-width:3;stroke-dasharray:7 4}.probe.k{stroke:var(--wedge)}.probe.r{stroke:var(--red)}
.brace{stroke:var(--muted);stroke-width:1.5;fill:none}
.bb{fill:var(--bb);stroke:var(--edge)}.h{fill:var(--hole)}.row{fill:var(--row);stroke:#b98a12}.let{fill:#8a6508}
.gp{fill:#c9a34a}.gp.on{fill:#ffd95a;stroke:#fff;stroke-width:1.5}
svg .pl{font:500 10px "IBM Plex Mono",ui-monospace,monospace;fill:#aeb9c3}svg .pl.on{fill:#ffd95a;font-weight:700;font-size:12px}
@media (max-width:700px){table{min-width:520px}}
"""

HTML = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Servo line on the ESP32</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@700;800&family=IBM+Plex+Mono:wght@500;600;700&family=IBM+Plex+Sans:wght@400;500;600&display=swap">
<style>{CSS}</style></head><body><main>
<header style="display:grid;gap:10px"><h1>Servo line on the ESP32</h1>
<p class="lede">Desk test 2. The same three servos as last time, but now the ESP32 talks to them itself, as it will in the robot. Seven short steps.</p></header>
<section class="kit">{overview()}
<p style="margin:0"><b>Get ready:</b> the servo chain from last time · ESP32 on its breadboard with USB cable · 7 jumper wires, pin to pin · one 1 kΩ resistor (meter reads about 1000) · one 100 Ω resistor (meter reads about 100) · tape · meter · bench supply.</p></section>
{''.join(step(i + 1, s) for i, s in enumerate(STEPS))}
<section class="faults"><h2>If I report a fault</h2>{table([('What I say', 'What to do')] + FAULTS)}
<p class="foot">Output off before you touch a wire, every time.</p></section>
<p class="foot">You can also run it yourself, from the folder <code>project/03-build/bench</code>: <code>./servos.sh wires</code>, then <code>find</code>, <code>read</code>, <code>move</code>, <code>together</code>. The drawings are simplified: pin order from Espressif’s board, wire colours are examples.</p>
</main></body></html>
"""
Path(__file__).with_name('servo-line-esp32.html').write_text(HTML)
print('servo-line-esp32.html', len(HTML) // 1024, 'KB')
