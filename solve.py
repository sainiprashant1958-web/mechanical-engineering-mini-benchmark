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

def bisect(f, a, b):
    for _ in range(200):
        m = (a+b)/2
        if f(a)*f(m) <= 0: b = m
        else: a = m
    return a

def peak(f, a, b):                             # maximum of a single-peaked function
    for _ in range(300):
        c, d = a+(b-a)/3, b-(b-a)/3
        if f(c) < f(d): a = c
        else: b = d
    return (a+b)/2

def p7():  return 41/28*140/0.5, (3.5-sqrt(2))*140/0.5      # Routh-Hurwitz limit; undamped
def p8():  return sqrt(9.81*0.3/3), sqrt(9.81*0.3)
def p9():
    e = 105/21*20/104
    return 100*(1-e)/(1-0.96*e), 96
def p10(): return bisect(lambda K: log(K)-1+1/K**2, 1.5, 4), exp(1)
def p11(): return (3*1.4-1)/(1.4-1), 2
def p12(): return 2/(2+sqrt(2)), 1
def p13():
    n = 1000
    return sum((1+cos(2*pi*i/n))**3 for i in range(n))/n, 1
def p14(): return 2*sqrt(1+2*120/10), 2*sqrt(1+120/10)
def p15():                                     # series solution of the buckling equation
    def slope(c):
        term, total = 1.0, 1.0
        for n in range(1, 40):
            term *= -c/((3*n)*(3*n-1)); total += term
        return total
    return bisect(slope, 1, 10)*1e4/10**2, 2*pi**2/4*1e4/10**2
def p16():
    T = peak(lambda T: 24*sqrt(3*T)-12*T-27, 0.76, 6.74)
    return 4*(24*sqrt(3*T)-12*T-27), 4*6.75
def p17():
    taper = lambda k: (log(k)-2*(k-1)/(k+1))/(k-1)**2
    return peak(lambda k: (k-1)/(1+k**1.5)**2, 1.01, 4), peak(taper, 1.2, 4)

if __name__ == "__main__":
    key = json.loads((Path(__file__).parent / "answer_key.json").read_text())
    for (pid, k), f in zip(key.items(), (p1, p2, p3, p4, p5, p6, p7, p8, p9, p10,
                                   p11, p12, p13, p14, p15, p16, p17)):
        got, short = f()
        ok = abs(got-k["answer"]) < 0.002*k["answer"] and abs(short-k["shortcut_answer"]) < 0.002*k["shortcut_answer"]
        print(f"{pid:24s} answer {got:8.3f}  shortcut {short:8.3f} {k['unit']:4s} {'matches key' if ok else 'DOES NOT MATCH'}")
        assert ok, pid
