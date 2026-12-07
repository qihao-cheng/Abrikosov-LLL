"""Evaluate the effect of a calibrated two-dimensional optical point-spread function."""
from pathlib import Path
import json
import runpy
import time

import numpy as np
from numpy.polynomial.hermite import hermgauss


ROOT = Path(__file__).resolve().parent
Profile = runpy.run_path(str(ROOT / "optical-wall-check.py"))["Profile"]


def image_coefficient(profile, mode, y, sigma):
    """Complex density coefficient after convolution with an isotropic Gaussian."""
    j = np.arange(len(profile.k) - mode)
    k, h = profile.k[j], profile.k[j + mode]
    width_factor = 1 + 4 * np.pi * sigma**2
    normal = np.exp(-2 * np.pi * (y - (k + h) / 2)**2 / width_factor)
    normal *= np.exp(-np.pi * (h - k)**2 / 2) / np.sqrt(width_factor)
    tangential = np.exp(-2 * (np.pi * sigma * mode / profile.T)**2)
    pairs = profile.c[j + mode] * profile.c[j].conj()
    return profile.norm**2 * tangential * np.sum(pairs * normal)


def sampled_coefficient(profile, mode, y, sigma):
    """Independent Fourier integration of the squared field, then 2D PSF quadrature."""
    x = np.arange(256) * profile.T / 256
    nodes, weights = hermgauss(28)
    shifts = np.sqrt(2) * sigma * nodes
    phase = np.exp(-2j * np.pi * profile.k[:, None] * x)
    coefficients = (profile.norm * profile.c) * np.exp(
        -np.pi * (y + shifts[:, None] - profile.k)**2)
    density = abs(coefficients @ phase)**2
    samples = np.fft.ifft(density, axis=1)[:, mode]
    normal_average = weights @ samples / np.sqrt(np.pi)
    x_average = weights @ np.exp(-2j * np.pi * mode * shifts / profile.T) / np.sqrt(np.pi)
    return normal_average * x_average


def main():
    start = time.monotonic()
    # Yao et al., arXiv:2304.10468, Methods, Imaging setup.
    l_b_um, psf_sd_um = 1.6, 0.670
    length_um = np.sqrt(2 * np.pi) * l_b_um
    sigma = psf_sd_um / length_um
    cases = json.loads((ROOT / "wall-incommensurate-branches.json").read_text())["runs"]
    profile = Profile(next(r for r in cases if (r["branch"], r["width"], r["w"]) ==
                           ("eight_seeded", 14, 0)))
    crossing = json.loads((ROOT / "wall-crossing-depth22.json").read_text())["crossings"][0]
    out = {"source": "https://arxiv.org/pdf/2304.10468", "magnetic_length_um": l_b_um,
           "psf_standard_deviation_um": psf_sd_um, "length_unit_um": length_um,
           "optical_wall_10_90_at_branch_exchange_um": 2*np.log(9)*crossing*length_um,
           "along_wall_wavelength_um": {m: profile.T * length_um / m for m in (4, 7)},
           "branch": "five aligned rows; eight_seeded at H=14 and w=0",
           "amplitudes": [], "check": "Independent Gaussian quadrature and sampled Fourier transform."}
    errors = []
    for y in (1., 2., 3., 5., 6., 7., 10.):
        for blur in (0., sigma):
            vals = {m: image_coefficient(profile, m, y, blur) for m in (0, 4, 7)}
            for m in vals:
                errors.append(abs(vals[m] - sampled_coefficient(profile, m, y, blur)))
            out["amplitudes"].append({"y": y, "psf_sd_um": blur * length_um,
                                      "mode_4": abs(vals[4] / vals[0]),
                                      "mode_7": abs(vals[7] / vals[0])})
    out["maximum_complex_coefficient_error"] = max(errors)
    assert max(errors) < 1e-12
    out["elapsed_seconds"] = time.monotonic() - start
    (ROOT / "imaging-transfer.json").write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
