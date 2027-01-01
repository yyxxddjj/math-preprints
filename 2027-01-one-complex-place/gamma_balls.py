"""Enclose the BCG product in the cubic example. Tested with python-flint 0.9.0."""
import json

import flint
from flint import arb, acb, ctx

if not __debug__:
    raise SystemExit("Run this verification without -O.")
ctx.prec = 560

# Cardano's formula uses two positive real cube roots.
root69 = arb(69).sqrt()
r = ((9+root69)/18).root(3) + ((9-root69)/18).root(3)
t = acb(-r/2, (1/r-r*r/4).sqrt())
candidate = (t**2+(t**4-4).sqrt())/2
y = candidate if abs(candidate) > 1 else 1/candidate
assert abs(y) > 1 and t.imag > 0


def embed(i, j, k):
    return 19*i+(t-6)*j+(t*t+2)*k


gamma = embed(-1, -38, -76)
alpha, beta = embed(0, 7, 15), embed(0, 22, 47)
assert (alpha/gamma).imag < 0 < (beta/gamma).imag
tau = acb(0, 2*arb.pi())
P, Q, W = (-tau*alpha/gamma).exp(), (tau*beta/gamma).exp(), (-tau/19).exp()


def series(p, q, w, n):
    """Sum the logarithmic expansion and add its tail to both coordinates."""
    u, v = q/w, p*w
    result = acb(0)
    for j in range(1, n+1):
        # Restart complex powers regularly to control interval wrapping.
        if j % 64 == 1:
            pj, qj, uj, vj = p**j, q**j, u**j, v**j
        else:
            pj, qj, uj, vj = pj*p, qj*q, uj*u, vj*v
        result += (uj-vj)/(j*(1-pj)*(1-qj))
    # The exact w lies on the unit circle.
    rho = max(abs(p).upper(), abs(q).upper())
    assert rho < 1
    z = rho**(n+1)
    tail = (2*z/((n+1)*(1-rho)*(1-z)**2)).upper()
    return result + acb(arb(0, tail), arb(0, tail)), tail


large, large_tail = series(P**11, Q**11, W**11, 56000)
small, small_tail = series(P, Q, W, 610000)
value = (large-11*small).exp()
V = abs(value)**2
# Use only V and t on the right in the rational reconstruction.
s = -2-5*t+4*t**2
b = 2-s
d = 31-s*b
w = V+1/V
conj_s = (4+d-s**2-w**2)/(b-s*w)
recovered = (conj_s-V*s)/(1/V-V)
reconstruction_error = abs(recovered**2-y**(-10))
assert reconstruction_error < arb("1e-110")
modular_error = abs(V-abs(y)**(-10))
phase_error = abs(value-y**(-5))
assert large_tail < arb("1e-119") and small_tail < arb("1.36e-118")
assert arb("0.0260185153577771348155") < V < arb("0.0260185153577771348156")
assert modular_error < arb("1.23e-118") and phase_error < arb("4.29e-118")
print(json.dumps({
    "python_flint": flint.__version__,
    "precision_bits": ctx.prec,
    "terms": [56000, 610000],
    "log_tail_bounds": [str(large_tail), str(small_tail)],
    "smoothed_value": str(value),
    "squared_modulus": str(V),
    "reconstructed_quotient": str(recovered**2),
    "quotient_absolute_error": str(reconstruction_error),
    "squared_modulus_absolute_error": str(modular_error),
    "distance_to_y_to_minus_five": str(phase_error),
    "scope": "The complex distance bound does not prove an equality of phases."
}, indent=2))
