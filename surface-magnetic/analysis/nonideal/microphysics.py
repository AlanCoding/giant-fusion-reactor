"""Published pure-H EOS and OPAL opacity, with explicit domain diagnostics.

Raw tables are downloaded separately; see data-manifest.json. Radiation is
added here, not counted as part of the material EOS. No mixture-effective H.
"""
from pathlib import Path
import hashlib
import json
import math
import re
import numpy as np
from scipy.interpolate import RectBivariateSpline
from scipy.optimize import brentq
from scipy.constants import k, m_p, h, m_e, sigma, c

HERE = Path(__file__).resolve().parent
ARAD = 4*sigma/c


class HydrogenEOS:
    def __init__(self, directory=None):
        directory = Path(directory or HERE/'generated/data')
        manifest = json.loads((HERE/'data-manifest.json').read_text())
        source = directory/'TABLE_H_TP_v1'
        if not source.exists():
            raise FileNotFoundError('Run nonideal/fetch_data.py before using the EOS')
        if hashlib.sha256(source.read_bytes()).hexdigest() != manifest['files'][source.name]:
            raise ValueError('EOS checksum differs from the pinned input')
        data = np.loadtxt(source)
        self.logt = np.unique(data[:, 0]); self.logp = np.unique(data[:, 1])
        cube = data.reshape(len(self.logt), len(self.logp), 10)
        # Local bilinear interpolation cannot overshoot into negative compressibility.
        self.splines = {i: RectBivariateSpline(self.logt, self.logp, cube[:, :, i],
                                             kx=1, ky=1) for i in (2, 3, 4, 5, 6, 7, 8)}

    def state(self, temperature, material_pressure):
        lt = math.log10(temperature); lp = math.log10(material_pressure)-9
        inside = self.logt[0] <= lt <= self.logt[-1] and self.logp[0] <= lp <= self.logp[-1]
        # Bounded trial continuation is flagged; never accepted as an extension.
        tt = np.clip(lt, self.logt[0], self.logt[-1])
        pp = np.clip(lp, self.logp[0], self.logp[-1])
        v = {i: float(s(tt, pp, grid=False)) for i, s in self.splines.items()}
        rho = 10**v[2]*1000
        thermo_finite = all(np.isfinite(v[i]) for i in v) and -50 < v[4] < 20 and -50 < v[3] < 30
        entropy = 10**np.clip(v[4], -50, 20)*1e6
        rho_t, rho_p = v[5], v[6]
        # s_total = s_material + 4 a T^3/(3 rho). Differentiate at fixed Pm.
        sr = 4*ARAD*temperature**3/(3*rho)
        ds_t = entropy*v[7]+sr*(3-rho_t)
        ds_p = entropy*v[8]-sr*rho_p
        pr = ARAD*temperature**4/3
        total = material_pressure+pr
        denominator = ds_t-4*pr/material_pressure*ds_p
        nad = -ds_p*total/material_pressure/denominator if denominator > 0 else float('nan')
        dlnrho_dlnp_s = rho_t*nad+rho_p*(total/material_pressure-4*pr/material_pressure*nad)
        gamma1 = 1/dlnrho_dlnp_s if dlnrho_dlnp_s > 0 else float('nan')
        # Rectangular published tables contain unphysical high-density/cold corners.
        ion_quantum = rho/m_p*(h/math.sqrt(2*math.pi*m_p*k*temperature))**3
        valid = bool(inside and thermo_finite and rho_p > 0 and ds_t > 0 and 0 < nad < 1
                     and gamma1 > 0 and ion_quantum < .1 and temperature >= 3000
                     and 1e-8 <= rho/1000 <= 1e6)
        return dict(rho=rho, pressure=total, pm=material_pressure, pr=pr,
                    u=10**np.clip(v[3], -50, 30)*1e6, entropy=entropy+sr, nad=nad,
                    gamma1=gamma1, eos_valid=valid, ion_quantum=ion_quantum,
                    rho_t=rho_t, rho_p=rho_p)

    def pressure(self, rho, temperature):
        target = math.log10(rho/1000)
        lt = math.log10(temperature)
        if not self.logt[0] <= lt <= self.logt[-1]:
            raise ValueError('Temperature outside EOS table')
        lp = brentq(lambda lp: float(self.splines[2](lt, lp, grid=False))-target,
                    self.logp[0], self.logp[-1], xtol=1e-11)
        return 10**(lp+9)


class Opacity:
    """Pure H (X=1,Y=Z=0) OPAL table; no extrapolation passed off as data."""
    def __init__(self, directory=None):
        directory = Path(directory or HERE/'generated/data')
        source = directory/'GN93hz'
        manifest = json.loads((HERE/'data-manifest.json').read_text())
        if hashlib.sha256(source.read_bytes()).hexdigest() != manifest['files']['GN93hz']:
            raise ValueError('Opacity checksum differs from the pinned input')
        lines = source.read_text().splitlines()
        starts = [i for i, line in enumerate(lines) if 'TABLE #' in line and
                  'X=1.0000' in line and 'Y=0.0000' in line and 'Z=0.0000' in line]
        start = starts[-1]
        self.header = lines[start].strip()
        rows = []
        for line in lines[start+1:]:
            if 'TABLE #' in line: break
            values = line.split()
            if values and re.fullmatch(r'\d\.\d\d', values[0]):
                row = [float(x) for x in values]
                rows.append(row+[9.999]*(20-len(row)))
        data = np.array(rows)
        assert data.shape == (70, 20), data.shape
        self.t = data[:, 0]; self.r = np.arange(-8, 1.01, .5)
        self.values = data[:, 1:]

    def lookup(self, rho, temperature):
        lt = math.log10(temperature)
        lr = math.log10(rho/1000)-3*(lt-6)
        if not (self.t[0] <= lt <= self.t[-1] and self.r[0] <= lr <= self.r[-1]):
            return None
        i = min(max(np.searchsorted(self.t, lt)-1, 0), len(self.t)-2)
        j = min(max(np.searchsorted(self.r, lr)-1, 0), len(self.r)-2)
        block = self.values[i:i+2, j:j+2]
        if np.any(block >= 9.): return None
        a = (lt-self.t[i])/(self.t[i+1]-self.t[i]); b = (lr-self.r[j])/.5
        logkap = (1-a)*((1-b)*block[0, 0]+b*block[0, 1])+a*((1-b)*block[1, 0]+b*block[1, 1])
        return 10**logkap*.1  # cm^2/g -> m^2/kg


def classical_degeneracy(rho, temperature):
    return rho/m_p*(h/math.sqrt(2*math.pi*m_e*k*temperature))**3/2
