"""Numerical check of compensated spherical heat integrals using Python Decimal."""
from decimal import Decimal as D, localcontext
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent
PI = D("3.1415926535897932384626433832795028841971693993751058209749445923078164062862")


def heat_brackets(alpha, c):
    """Return e_N-b_N and e_N-b_N+exp(-pi*alpha) without small-alpha cancellation."""
    if alpha < D(".001"):
        e_term, b_term, self_term = D(3), D(4), D(1)
        raw, compensated = D(-1), D(0)
        for k in range(1, 100):
            e_term *= -c*alpha/k
            b_term *= -4*alpha/(k+1)
            self_term *= -PI*alpha/k
            raw += e_term - b_term
            compensated += e_term - b_term + self_term
            if max(abs(e_term), abs(b_term), abs(self_term)) < D("1e-75"):
                break
        return raw, compensated
    e = D(3)*(-c*alpha).exp()
    b = (1-(-4*alpha).exp())/alpha
    return e-b, e-b+(-PI*alpha).exp()


def integrate(width, denomin):
    """Trapezoid in u=log(alpha); leading tails deliberately left uncorrected."""
    raw_integral, log_integral = D(0), D(0)
    c = D(8)/3
    endpoints = width*denomin
    for k in range(-endpoints, endpoints+1):
        u = D(k)/denomin
        alpha = u.exp()
        raw, compensated = heat_brackets(alpha, c)
        weight = D(".5") if abs(k)==endpoints else D(1)
        log_integral += weight*compensated/2
        raw_integral += weight*raw*alpha.sqrt()
    return log_integral/denomin, raw_integral/denomin


def main():
    with localcontext() as ctx:
        ctx.prec = 72
        n = D(4)
        r2 = D(8)/3
        ell = (n/(4*PI)).sqrt()
        h_log = -6*r2.ln()
        h_riesz = 12/r2.sqrt()
        direct_log = (h_log-n*n*(D(".5")-D(2).ln()))/n+ell.ln()
        direct_riesz = (h_riesz-n*n)/(n*ell)
        output = dict(N=4, s=1, unordered=False,
                      direct_log=str(direct_log), direct_riesz_1=str(direct_riesz), quadrature=[])
        for width, denomin in [(120,8), (160,8), (160,16)]:
            qlog, qriesz = integrate(width,denomin)
            output["quadrature"].append(dict(log_alpha_half_range=width, step=f"1/{denomin}",
                log_value=str(qlog), riesz_1_value=str(qriesz),
                signed_log_residual=str(qlog-direct_log),
                signed_riesz_1_residual=str(qriesz-direct_riesz)))
        assert abs(qlog-direct_log) < D("1e-60")
        assert abs(qriesz-direct_riesz) < D("1e-33")
        result = json.dumps(output,indent=2)
        (ROOT/"tetrahedron.json").write_text(result+"\n",encoding="utf-8")
        print(result)


if __name__ == "__main__":
    main()
