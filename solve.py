"""Work out every answer from first principles and compare with answer_key.json."""
import json
from math import cos, exp, log, pi, sin, sqrt, tan
from pathlib import Path

def p1():
    w, a, b, rho, v = 2*pi*6000/60, 0.010, 0.250, 7850, 0.3
    hollow = (3+v)/4*rho*w**2*(b**2 + (1-v)/(3+v)*a**2)/1e6
    return hollow, (3+v)/8*rho*w**2*b**2/1e6

def p2():
    P, t, ri, ro = 20e3, 25, 50, 110           # N, mm
    h, rc = ro-ri, (ro+ri)/2
    A, rn = t*h, h/log(ro/ri)
    M = P*rc
    return P/A + M*(rn-ri)/(A*(rc-rn)*ri), P/A + M*(h/2)/(t*h**3/12)

def p3():
    d, L, Sy, E = 30, 600, 350, 207e3          # mm, MPa
    A, s = pi*d**2/4, L/(d/4)
    assert s < sqrt(2*pi**2*E/Sy)              # so the Johnson formula applies
    return A*(Sy - (Sy*s/(2*pi))**2/E)/1e3, A*pi**2*E/s**2/1e3

def p4():
    r, h, k, rho, c, t, Ti, Tf = 0.025, 1000, 40, 7800, 460, 120, 500, 25
    Bi, Fo = h*r/k, k/(rho*c)*t/r**2
    theta = 0
    for n in range(20):                        # one root in each interval of width pi
        lo, hi = n*pi+1e-9, (n+1)*pi-1e-9
        for _ in range(200):
            mid = (lo+hi)/2
            if 1 - mid/tan(mid) < Bi: lo = mid
            else: hi = mid
        z = (lo+hi)/2
        theta += 4*(sin(z)-z*cos(z))/(2*z-sin(2*z))*exp(-z*z*Fo)
    return Tf+theta*(Ti-Tf), Tf+(Ti-Tf)*exp(-h*t/(rho*c*r/3))

def p5():
    ri, ro, h, k, dT = 0.001, 0.004, 10, 0.15, 40
    return dT/(log(ro/ri)/(2*pi*k) + 1/(2*pi*ro*h)), h*2*pi*ri*dT

def p6():
    L, Sy, E, need = 2*400, 350, 207e3, 2.5*100e3     # fixed-free: effective length 2L
    def pick(euler_only):
        for d in (25, 28, 32, 36, 40, 45):
            A, s = pi*d**2/4, L/(d/4)
            long = euler_only or s > sqrt(2*pi**2*E/Sy)
            Pcr = A*pi**2*E/s**2 if long else A*(Sy - (Sy*s/(2*pi))**2/E)
            print(f"   d={d}  L/r={s:6.1f}  {'Euler  ' if long else 'Johnson'}  Pcr={Pcr/1e3:6.1f} kN")
            if Pcr >= need: return d
    return pick(False), pick(True)

if __name__ == "__main__":
    key = json.loads((Path(__file__).parent / "answer_key.json").read_text())
    for (pid, k), f in zip(key.items(), (p1, p2, p3, p4, p5, p6)):
        got, short = f()
        ok = abs(got-k["answer"]) < 0.002*k["answer"] and abs(short-k["shortcut_answer"]) < 0.002*k["shortcut_answer"]
        print(f"{pid:18s} answer {got:8.3f}  shortcut {short:8.3f} {k['unit']:4s} {'matches key' if ok else 'DOES NOT MATCH'}")
        assert ok, pid
