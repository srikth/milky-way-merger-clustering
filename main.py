
import sys
import numpy as np
import matplotlib.pyplot as plt
from sklearn.mixture import GaussianMixture
from sklearn.metrics import adjusted_rand_score

QUERY = """
SELECT TOP 50000 ra, dec, parallax, pmra, pmdec, radial_velocity
FROM gaiadr3.gaia_source
WHERE parallax > 0.333 AND parallax_over_error > 10 AND ruwe < 1.4
  AND radial_velocity IS NOT NULL
  AND 4.74047 * SQRT(pmra*pmra + pmdec*pmdec) / parallax > 200
ORDER BY random_index
"""


def real_velocities():
    import astropy.units as u
    from astropy.coordinates import SkyCoord, Galactocentric
    from astroquery.gaia import Gaia

    t = Gaia.launch_job_async(QUERY).get_results()
    col = lambda n: np.asarray(t[n], dtype=float)
    g = SkyCoord(ra=col("ra") * u.deg, dec=col("dec") * u.deg,
                 distance=(1 / col("parallax")) * u.kpc,
                 pm_ra_cosdec=col("pmra") * u.mas / u.yr,
                 pm_dec=col("pmdec") * u.mas / u.yr,
                 radial_velocity=col("radial_velocity") * u.km / u.s
                 ).transform_to(Galactocentric())
    x, y = g.x.to_value(u.kpc), g.y.to_value(u.kpc)
    vx, vy, vz = (v.to_value(u.km / u.s) for v in (g.v_x, g.v_y, g.v_z))
    r = np.hypot(x, y)
    v_r = (x * vx + y * vy) / r
    v_phi = (y * vx - x * vy) / r              # positive = prograde
    return np.column_stack([v_r, v_phi, vz]), None


def demo_velocities():
    """Invented populations, Gaussian in velocity (so favourable to this method)."""
    rng = np.random.default_rng(4)
    specs = [(3000, (0, 190, 0), (60, 45, 40)),      # thick disc
             (1500, (0, 30, 0), (130, 90, 90)),      # smooth halo
             (1500, (0, 0, 0), (170, 35, 80)),       # radial merger
             (300, (0, 150, -230), (50, 20, 30))]    # stream
    data = np.vstack([rng.normal(m, s, (n, 3)) for n, m, s in specs])
    truth = np.repeat(range(4), [s[0] for s in specs])
    return data, truth


def main():
    real = "--real" in sys.argv
    v, truth = real_velocities() if real else demo_velocities()

    models = [GaussianMixture(k, n_init=10, random_state=0).fit(v)
              for k in range(1, 9)]
    bic = [m.bic(v) for m in models]
    best = models[int(np.argmin(bic))]
    labels = best.predict(v)

    print(f"{'REAL' if real else 'SYNTHETIC'}: {len(v)} stars, "
          f"{best.n_components} groups chosen")
    print(f"{'group':>5s}{'stars':>8s}{'v_R':>8s}{'v_phi':>8s}{'v_z':>8s}"
          f"{'sig_R':>8s}{'sig_phi':>8s}{'sig_z':>8s}")
    for k in np.unique(labels):
        s = v[labels == k]
        print(f"{k:5d}{len(s):8d}" + "".join(f"{a:8.0f}" for a in s.mean(0))
              + "".join(f"{a:8.0f}" for a in s.std(0)))
    if truth is not None:
        print(f"Agreement with true groups (1 = perfect): "
              f"{adjusted_rand_score(truth, labels):.2f}")

    fig, ax = plt.subplots(1, 2, figsize=(13, 5))
    for a, i, name in ((ax[0], 0, "v_R"), (ax[1], 2, "v_z")):
        a.scatter(v[:, 1], v[:, i], c=labels, s=2, cmap="tab10", vmin=0, vmax=9)
        a.set(xlabel="v_phi (km/s)", ylabel=f"{name} (km/s)")
    fig.tight_layout()
    fig.savefig("merger_clusters_v2.png", dpi=150)
    plt.show()


if __name__ == "__main__":
    main()
