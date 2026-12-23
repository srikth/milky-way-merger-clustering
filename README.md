# Milky Way Merger Clustering: Reconstructing Galactic Assembly Through Stellar Velocity-Space Analysis

<p align="center">
  <strong>Galactic Archaeology | Galactic Dynamics | Gaia DR3 | Stellar Kinematics | Galaxy Formation and Evolution</strong>
</p>

<p align="center">
  <img src="merger_clusters_v2.png" alt="Milky Way stellar velocity-space clustering showing candidate kinematic populations" width="100%">
</p>

## Overview

The Milky Way has experienced a complex assembly history involving mergers, accretion events, and the disruption of smaller stellar systems.

These events leave imprints in the kinematic structure of stellar populations. Stars originating from common progenitors can retain related orbital properties and characteristic distributions in velocity space, providing clues about the formation and evolution of the Galaxy.

This project develops a computational framework for investigating candidate Milky Way merger populations through three-dimensional stellar velocity-space analysis.

Using Gaia DR3 astrometric and radial-velocity measurements, the framework transforms stellar observations into Galactocentric coordinates and calculates radial, azimuthal, and vertical velocity components.

Gaussian Mixture Models (GMMs) are then applied to identify kinematically distinct stellar populations, with Bayesian Information Criterion (BIC) used to select the preferred number of components.

The project also includes a synthetic stellar population generator for testing the clustering methodology against predefined kinematic populations.

## Research Objectives

- Investigate the kinematic structure of Milky Way stellar populations.
- Identify candidate merger-related populations through velocity-space clustering.
- Explore the relationship between stellar kinematics and Galactic assembly history.
- Transform Gaia astrometric observations into Galactocentric velocity coordinates.
- Investigate radial, azimuthal, and vertical stellar motions.
- Apply unsupervised machine learning to identify kinematically distinct populations.
- Determine the preferred number of Gaussian mixture components using BIC.
- Evaluate clustering performance using synthetic populations with known labels.
- Develop a framework for exploratory analysis of real Gaia DR3 stellar observations.

## 1. Galactic Kinematic Framework

The analysis uses three-dimensional Galactocentric velocity information.

The stellar velocity vector is represented as:

\[
\mathbf v=(v_R,v_\phi,v_z)
\]

where:

- \(v_R\): Galactocentric radial velocity.
- \(v_\phi\): Galactocentric azimuthal velocity.
- \(v_z\): Vertical velocity relative to the Galactic plane.

All velocity components are expressed in km/s.

### 1.1 Radial Velocity

The Galactocentric radial velocity describes stellar motion toward or away from the Galactic centre:

\[
v_R=\frac{xv_x+yv_y}{R}
\]

where:

\[
R=\sqrt{x^2+y^2}
\]

and \(x,y,v_x,v_y\) represent Galactocentric positions and velocities.

### 1.2 Azimuthal Velocity

The azimuthal velocity describes stellar rotation around the Galactic centre:

\[
v_\phi=\frac{yv_x-xv_y}{R}
\]

The implementation adopts positive \(v_\phi\) for prograde Galactic rotation.

### 1.3 Vertical Velocity

The vertical velocity is:

\[
v_z=v_z
\]

in the Galactocentric coordinate system.

It describes stellar motion perpendicular to the Galactic plane.

Together, these three components provide a simplified representation of stellar kinematic structure.

## 2. Gaia DR3 Data Integration

The real-data implementation retrieves stellar observations from the ESA Gaia Data Release 3 catalogue.

The project uses Astroquery to submit an asynchronous ADQL query to the Gaia archive.

### 2.1 Gaia Catalogue Selection

The implemented query applies the following selection criteria:

| Parameter | Selection |
|---|---|
| Parallax | \(>0.333\) mas |
| Parallax signal-to-noise | parallax_over_error \(>10\) |
| Astrometric quality | RUWE \(<1.4\) |
| Radial velocity | Available |
| Tangential velocity | \(>200\) km/s |
| Maximum requested records | 50,000 |

The approximate parallax cut corresponds to a distance within 3 kpc when using inverse parallax.

The tangential velocity is calculated using:

\[
v_{\mathrm{tan}}
=
4.74047
\frac{\sqrt{\mu_{\alpha *}^2+\mu_\delta^2}}
{\varpi}
\]

where:

- \(\mu_{\alpha *}\): Proper motion in right ascension.
- \(\mu_\delta\): Proper motion in declination.
- \(\varpi\): Parallax in milliarcseconds.

This selection emphasizes nearby high-tangential-velocity stars suitable for exploratory analysis of dynamically hot populations.

It is not a complete or unbiased census of Milky Way merger debris.

## 3. Galactocentric Coordinate Transformation

Gaia observations are initially expressed in equatorial coordinates.

The implementation uses Astropy to transform stellar measurements into a Galactocentric reference frame.

The input observational quantities include:

- Right ascension.
- Declination.
- Parallax.
- Proper motion in right ascension.
- Proper motion in declination.
- Radial velocity.

The transformation is implemented using:

```python
SkyCoord
Galactocentric
```

Stellar distances are calculated using inverse parallax:

\[
d=\frac{1}{\varpi}
\]

with the appropriate conversion between parallax units and distance.

The transformed positions and velocities are then used to calculate:

\[
(v_R,v_\phi,v_z)
\]

This provides the three-dimensional kinematic feature space used for clustering.

## 4. Synthetic Stellar Population Generation

The project includes a synthetic stellar population generator to test the clustering framework.

Four predefined kinematic populations are generated using multivariate Gaussian velocity distributions.

| Population | Number of stars | Mean velocity \((v_R,v_\phi,v_z)\) km/s |
|---|---:|---|
| Thick disc | 3,000 | (0, 190, 0) |
| Smooth halo | 1,500 | (0, 30, 0) |
| Radial merger | 1,500 | (0, 0, 0) |
| Stellar stream | 300 | (0, 150, -230) |
| **Total** | **6,300** | |

Each population has its own predefined velocity dispersion.

The synthetic observations are generated with a fixed random seed to ensure reproducibility.

The known population labels provide ground truth for evaluating the recovered clustering.

**Important:** These are idealized synthetic populations, not observed Milky Way stellar components.

## 5. Gaussian Mixture Model Clustering

The project applies Gaussian Mixture Models to identify candidate stellar populations in three-dimensional velocity space.

The probability density is expressed as:

\[
p(\mathbf v)
=
\sum_{k=1}^{K}
\pi_k
\mathcal N(\mathbf v\mid\boldsymbol\mu_k,\Sigma_k)
\]

where:

- \(K\): Number of Gaussian components.
- \(\pi_k\): Mixture weight.
- \(\boldsymbol\mu_k\): Mean velocity vector.
- \(\Sigma_k\): Covariance matrix.

The implementation evaluates models containing:

\[
K=1,2,\ldots,8
\]

Each model uses ten initialization attempts.

### Bayesian Information Criterion

The preferred number of Gaussian components is determined using:

\[
\mathrm{BIC}
=
-2\ln\hat{\mathcal L}
+
p\ln N
\]

where:

- \(\hat{\mathcal L}\): Maximum likelihood.
- \(p\): Number of model parameters.
- \(N\): Number of stellar observations.

The model with the minimum BIC is selected.

The final model assigns a cluster label to each star.

This approach allows the number of candidate kinematic groups to be selected without manually fixing the number of clusters in advance.

## 6. Synthetic Clustering Validation

For synthetic observations, the original population labels are retained.

The recovered cluster assignments are compared against these known labels using the Adjusted Rand Index (ARI).

\[
\mathrm{ARI}
=
\frac{\mathrm{RI}-\mathbb E[\mathrm{RI}]}
{\max(\mathrm{RI})-\mathbb E[\mathrm{RI}]}
\]

ARI evaluates agreement between two clustering assignments while correcting for chance agreement.

Interpretation:

| ARI | Interpretation |
|---|---|
| 1 | Perfect agreement |
| Approximately 0 | Agreement comparable to chance |
| Negative | Agreement worse than chance |

The implementation reports the ARI for the synthetic execution.

No real-data ARI is calculated because the Gaia observations do not have known merger-population ground-truth labels.

## 7. Candidate Population Statistics

For each recovered group, the implementation calculates:

- Number of assigned stars.
- Mean radial velocity.
- Mean azimuthal velocity.
- Mean vertical velocity.
- Radial velocity dispersion.
- Azimuthal velocity dispersion.
- Vertical velocity dispersion.

The velocity dispersions are calculated using:

\[
\sigma_i=
\sqrt{
\frac{1}{N}
\sum_{j=1}^{N}
(v_{i,j}-\bar v_i)^2
}
\]

where \(i\) represents the radial, azimuthal, or vertical component.

These statistics provide a quantitative description of each identified kinematic group.

## 8. Computational Results and Visualization

### Stellar Velocity-Space Clustering

![Milky Way merger clustering in Galactocentric velocity space](merger_clusters_v2.png)

The visualization contains two complementary projections of the recovered clustering.

### Panel 1: Radial–Azimuthal Velocity Space

\[
v_R \quad \mathrm{versus}\quad v_\phi
\]

This projection investigates the relationship between radial motion and Galactic rotation.

It provides a view of populations with different rotational and radial velocity distributions.

### Panel 2: Vertical–Azimuthal Velocity Space

\[
v_z \quad \mathrm{versus}\quad v_\phi
\]

This projection investigates vertical stellar motion relative to Galactic rotation.

It helps visualize kinematic separation between populations with different vertical velocity distributions.

### Scientific Interpretation

The two projections provide complementary information about the kinematic structure of the stellar sample.

Potentially distinct populations can exhibit differences in:

- Galactic rotation.
- Radial orbital motion.
- Vertical orbital motion.
- Velocity dispersion.
- Overall velocity-space distribution.

The recovered clusters are candidate kinematic populations. Their identification as specific historical merger events requires additional chemical, orbital, and observational evidence.

## 9. Computational Workflow

1. Initialize the Gaia DR3 ADQL query or synthetic population generator.
2. Retrieve Gaia astrometry and radial velocities when real-data mode is selected.
3. Apply astrometric quality and velocity selection criteria.
4. Convert stellar observations into Galactocentric coordinates.
5. Calculate radial, azimuthal, and vertical velocities.
6. Construct the three-dimensional velocity feature matrix.
7. Fit Gaussian Mixture Models with one to eight components.
8. Calculate BIC for each fitted model.
9. Select the model with the minimum BIC.
10. Assign candidate kinematic population labels.
11. Calculate group-level velocity statistics.
12. Evaluate synthetic clustering using ARI when ground-truth labels are available.
13. Generate the velocity-space clustering visualization.

## 10. Technology Stack

| Technology | Application |
|---|---|
| Python | Computational implementation |
| NumPy | Numerical calculations and population generation |
| Matplotlib | Scientific visualization |
| scikit-learn | Gaussian Mixture Model clustering |
| scikit-learn metrics | Adjusted Rand Index |
| Astropy | Astronomical coordinate transformations |
| Astroquery | Gaia archive data retrieval |

## 11. Installation and Execution

### Requirements

```bash
pip install numpy matplotlib scikit-learn astropy astroquery
```

### Synthetic population analysis

Run the default configuration:

```bash
python main.py
```

This generates 6,300 synthetic stellar velocities representing four predefined populations, performs clustering, and evaluates the recovered labels using ARI.

### Real Gaia DR3 analysis

Run:

```bash
python main.py --real
```

This activates the Gaia archive retrieval and real-data processing pipeline.

An internet connection and access to the Gaia archive are required.

### Generated output

```text
merger_clusters_v2.png
```

The program also prints the selected number of groups and their kinematic statistics.

## 12. Project Structure

```text
milky-way-merger-clustering/
│
├── main.py
├── merger_clusters_v2.png
└── README.md
```

## 13. Model Assumptions and Limitations

- The synthetic populations are idealized Gaussian distributions.
- The synthetic data are deliberately favourable for Gaussian mixture clustering.
- The real-data selection emphasizes high-tangential-velocity stars.
- The inverse-parallax distance estimate does not account for parallax uncertainties or distance priors.
- The analysis does not propagate Gaia astrometric or radial-velocity uncertainties.
- The analysis uses three velocity components without chemical abundances or stellar ages.
- The Gaussian Mixture Model operates directly on the velocity components without a separate feature-standardization step.
- BIC selects statistical mixture components, not necessarily distinct physical progenitors.
- The real-data analysis does not calculate an ARI because actual merger-population labels are unavailable.
- No Galactic orbit integration or dynamical-potential modelling is implemented.
- No specific merger event is confirmed by the displayed clustering alone.

These limitations are important when interpreting the recovered populations as possible signatures of the Milky Way's merger history.

## 14. Future Research Directions

Potential extensions include:

- Combining Gaia DR3 astrometry with APOGEE, GALAH, and LAMOST chemical abundance catalogues.
- Incorporating [Fe/H], [Mg/Fe], [Al/Fe], and other chemical abundance indicators.
- Adding stellar age estimates and age–velocity relations.
- Propagating observational uncertainties through Monte Carlo sampling.
- Incorporating parallax zero-point corrections and probabilistic distance estimates.
- Calculating orbital actions and integrals of motion.
- Integrating stellar orbits in realistic Milky Way gravitational potentials.
- Applying HDBSCAN and alternative density-based clustering methods.
- Investigating known merger structures, including Gaia-Sausage-Enceladus and Sequoia.
- Comparing recovered kinematic populations with cosmological simulations of galaxy formation.
- Combining chemical tagging and dynamical clustering to improve progenitor identification.

## Research Significance

This project connects observational astronomy, Galactic dynamics, stellar kinematics, and unsupervised machine learning.

By transforming Gaia observations into Galactocentric velocity space and identifying statistically distinct stellar populations, it provides a computational framework for exploring possible signatures of past Galactic mergers.

The synthetic-data validation provides a controlled test of the clustering pipeline, while the real-data mode establishes a pathway toward exploratory analysis of Gaia DR3 observations.

## Author

**Srikanth Shanmugam**

Galactic Archaeology | Galactic Dynamics | Stellar Astrophysics | Computational Astrophysics

- GitHub: https://github.com/srikth
- Portfolio: https://srikth.github.io

---

**Project status:** Completed computational implementation with synthetic stellar population generation, Gaia DR3 data retrieval, Galactocentric velocity transformations, Gaussian Mixture Model clustering, BIC-based model selection, and kinematic visualization.

**Scientific qualification:** Synthetic clustering can be validated against known simulated populations. Real Gaia clusters are exploratory kinematic groupings and require further chemical and dynamical investigation before being associated with specific historical merger events.
