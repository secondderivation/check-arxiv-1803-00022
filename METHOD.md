# Original analysis routines

Selected functions from the first implementation, sparc_rar.py. These excerpts show the method and depend on the original analysis environment. Use [the standalone program](reproduce.py) for the limited offline replay.

~~~python
def interval(s):
    s = s.strip()
    dec = len(s.split(".")[1]) if "." in s else 0
    h = 0.5 * 10 ** (-dec)
    v = float(s)
    return v - h, v + h

def chi2(rows, D0, i0, ud, ub, D, inc, gas_sign, gdag, unit):
    s, nbad = 0.0, 0
    sd, si = D / D0, math.sin(math.radians(i0)) / math.sin(math.radians(inc))
    for R, Vo, eV, Vg, Vd, Vb, *_ in rows:
        Rp = R * sd
        sq = (lambda v: v * abs(v)) if gas_sign == "G1_signed" else (lambda v: v * v)
        gbar = unit * (ud * sq(Vd) + ub * sq(Vb) + sq(Vg)) * sd / Rp
        if gbar <= 0:
            nbad += 1
            continue
        gtot = gbar / (1 - math.exp(-math.sqrt(gbar / gdag)))
        Vp, eVp = Vo * si, eV * si
        gobs = unit * Vp ** 2 / Rp
        sg = unit * 2 * Vp * eVp / Rp
        s += ((gobs - gtot) / sg) ** 2
    return s, nbad
~~~
