"""Small real interval operations. Every endpoint computation uses directed MPFR."""
import gmpy2 as g

BITS = 160
DOWN = g.context(g.get_context(), precision=BITS, round=g.RoundDown)
UP = g.context(g.get_context(), precision=BITS, round=g.RoundUp)
NEAR = g.context(g.get_context(), precision=BITS, round=g.RoundToNearest)


class Interval:
    def __init__(self, lo, hi=None):
        with DOWN:
            self.lo = g.mpfr(lo)
        with UP:
            self.hi = g.mpfr(lo if hi is None else hi)
        assert self.lo <= self.hi

    def __add__(self, other):
        other = mpf(other)
        with DOWN:
            lo = self.lo + other.lo
        with UP:
            hi = self.hi + other.hi
        return Interval(lo, hi)

    __radd__ = __add__

    def __neg__(self):
        with NEAR:
            return Interval(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-mpf(other))

    def __rsub__(self, other):
        return mpf(other) + (-self)

    def __mul__(self, other):
        other = mpf(other)
        ends = ((self.lo, other.lo), (self.lo, other.hi),
                (self.hi, other.lo), (self.hi, other.hi))
        with DOWN:
            lo = min(x*y for x,y in ends)
        with UP:
            hi = max(x*y for x,y in ends)
        return Interval(lo, hi)

    __rmul__ = __mul__

    def inverse(self):
        assert self.lo > 0 or self.hi < 0
        with DOWN:
            lo = 1/self.hi
        with UP:
            hi = 1/self.lo
        return Interval(lo, hi)

    def __truediv__(self, other):
        return self * mpf(other).inverse()

    def __rtruediv__(self, other):
        return mpf(other) * self.inverse()

    def __pow__(self, n):
        assert isinstance(n, int) and n >= 0
        with DOWN:
            lo = min(self.lo**n, self.hi**n)
            if n > 0 and n % 2 == 0 and self.lo <= 0 <= self.hi:
                lo = 0
        with UP:
            hi = max(self.lo**n, self.hi**n)
        return Interval(lo, hi)

    def __lt__(self, other):
        return self.hi < mpf(other).lo

    def __le__(self, other):
        return self.hi <= mpf(other).lo

    def __gt__(self, other):
        return self.lo > mpf(other).hi

    def __ge__(self, other):
        return self.lo >= mpf(other).hi

    @property
    def mid(self):
        # This only proposes a quantized integer. Both endpoints are then checked.
        with NEAR:
            return (self.lo+self.hi)/2

    def __str__(self):
        return f"[{self.lo!s}, {self.hi!s}]"


def mpf(x):
    if isinstance(x, Interval):
        return x
    if isinstance(x, list):
        return Interval(*x)
    assert isinstance(x, int)
    return Interval(x)


def monotone(f, x):
    x = mpf(x)
    with DOWN:
        lo = f(x.lo)
    with UP:
        hi = f(x.hi)
    return Interval(lo, hi)


def sqrt(x):
    return monotone(g.sqrt, x)


def exp(x):
    return monotone(g.exp, x)


def trig(f, x):
    # For both sine and cosine |f'|<=1. No argument reduction in Python.
    x = mpf(x)
    with UP:
        width = x.hi - x.lo
        hi = min(1, f(x.lo) + width)
    with DOWN:
        lo = max(-1, f(x.lo) - width)
    return Interval(lo, hi)


def sin(x):
    return trig(g.sin, x)


def cos(x):
    return trig(g.cos, x)


with DOWN:
    pi_lo = g.const_pi()
with UP:
    pi_hi = g.const_pi()
pi = Interval(pi_lo, pi_hi)
