"""D-157: the numbers behind README.md. Run with plain python3. Wire resistance and contact values are datasheet or E."""
from math import log
HOT=1.16; A={16:13.2e-3,18:21e-3,20:33.3e-3,22:53e-3,26:134e-3,28:213e-3}
def R(awg,mm): return A[awg]*mm/1000*HOT
print('== 1 neck: wires joined at the two neck plugs')
for name,cN,cX in (('new contacts',10e-3,2),('worn contacts',20e-3,2)):
    seg=R(22,73)+R(22,167)+R(22,365)            # regulator->body plug->neck->hub, AWG22 throughout
    loop=2*seg+2*cX*cN                           # two plugs (body lift, neck), + and -
    for I in (0.4,2.4,2.8): print(f'  head rail {name}: loop {loop*1e3:.0f} mOhm, {I} A -> drop {I*loop:.2f} V, servo sees {6.3-I*loop:.2f} V (needs 5.23)')
yl=2*(R(22,73)+R(22,257))+2*10e-3
print(f'  yaw rail: {yl*1e3:.0f} mOhm, 2.4 A -> {2.4*yl:.2f} V of 11.1')
dl=2*(R(26,261)+R(22,119))+2*20e-3
print(f'  display 5 V: {dl*1e3:.0f} mOhm, 0.45 A -> {0.45*dl:.3f} V')
print('  XH contact 3 A rating: head 2.4 A =',round(2.4/3*100),'% ; 2.8 A =',round(2.8/3*100),'%')
print('== 2 ground shift between servo and controller')
star=R(16,310)+.7e-3+2e-3
for lab,I,oth,c in (('normal move',.4,2.0,10e-3),('head limited 1 A each',2.0,6,15e-3),('everything stalled',2.4,11.8,20e-3)):
    rm=R(22,605)+2*c+R(20,110); off=I*rm+oth*star
    print(f'  {lab}: servo ground sits {off:.2f} V above controller; servo low 0.40+{off:.2f}={.4+off:.2f} (limit 0.80), adapter high 2.9-{off:.2f}={2.9-off:.2f} (needs 2.0)')
    rs=R(28,400)+4*15e-3+20e-3
    i=off/(rs+rm); print(f'     plain signal-ground wire would carry {i:.2f} A; through 100 ohm {off/100*1e3:.1f} mA')
print('== 3 servo line: the ESP32 pulls it low itself, 1 k pulls it up')
for C in (100e-12,150e-12,220e-12):
    t=1e3*C*log(3.3/(3.3-2.0)); print(f'  C {C*1e12:.0f} pF: reaches 2.0 V in {t*1e6:.2f} us; half-bit 0.50 @1M, 2.00 @250k')
print(f'  a servo sinks {3.3/1e3*1e3:.1f} mA to pull it low')
for b,meas in ((1e6,.39e-3),(5e5,None),(2.5e5,None)):
    sw=(8+3*7)*10/b; rd=meas if meas else .39e-3+ (16*10)*(1/b-1e-6)
    tot=sw+3*rd; print(f'  {b/1e3:.0f}k: write all {sw*1e3:.2f} ms + 3 reads {3*rd*1e3:.2f} = {tot*1e3:.2f} ms of each 10 ms ({tot*1e4:.0f} %)')
print('== 4 Pi<->ESP32 plain 3.3 V wire, ~20 cm')
print(f'  low margin: 0.25*3.3 - 0.4 = {0.25*3.3-0.4:.2f} V ; high margin (2.9 out) {2.9-0.75*3.3:.2f} V')
i=10e-12*8.4/180e-9
for name,r in (('driven wire',50),('wire with 220 ohm in line',270),('servo line resting on 1 k',1000)): print(f'  motor edge 8.4 V/180 ns through 10 pF, {name}: {i*r*1e3:.0f} mV')
print('== 5 watchdog')
for v in (.5,.7):
    print(f'  {v} m/s: external 22 ms = {v*22:.0f} mm; built-in 50 ms = {v*50:.0f} mm; 100 ms = {v*100:.0f} mm; braking at 1.2 m/s2 = {v*v/2/1.2*1e3:.0f} mm')
print('== 6 sensors on the dot board')
print(f'  distance sensor max 2.70 V (10 cm), 3.1 V closer -> x2/3 = {2.7*2/3:.2f}/{3.1*2/3:.2f} V; floor LED (3.3-1.2-0.2)/100 = {(3.3-1.2-.2)/100*1e3:.0f} mA (pin sink 28 typ)')
print(f'  battery 8.4/4 = {8.4/4:.2f} V, divider draw {8.4/40e3*1e6:.0f} uA; ESP32 5 V after diode 5.0-0.3 = 4.7 (distance sensor needs 4.5)')
f=11*26*230/60; print(f'  speed sensor {f:.0f} Hz per channel; 10k x 100 pF = 1 us')
print('  joints: ESP32 pins 44 + plug wires 26 + other wires 14 + 17 resistors x2 + chip 8 + 2 capacitors x2 =',44+26+14+34+8+4)
print('== 7 fan, audio')
print(f'  fan 100 mA x 5 V = 0.5 W; pack {2*2.5*3.6:.0f} Wh; kit transistor base (3.3-0.7)/470 = {(3.3-.7)/470*1e3:.1f} mA for 100 mA (ratio {100/((3.3-.7)/470*1e3):.0f})')
print(f'  sound clock 48k x 64 = {48e3*64/1e6:.2f} MHz')
# mass: final/v1/cad/check_d107_mass.py (D-157 rows)
