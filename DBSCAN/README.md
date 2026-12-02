# DBSCAN (Density-Based Clustering)
 
Hands-on exploration of DBSCAN: how its two parameters (`eps` and `min_samples`) change the result, how to choose `eps` with a k-distance plot, and how DBSCAN compares with K-Means and hierarchical clustering on the `make_moons` dataset at two noise levels.
 
Related project: [Hierarchical clustering](../02-hierarchical-clustering/), which uses the same moons dataset.
 
## How it works
 
DBSCAN groups points by **density**. A cluster is a dense region separated from other dense regions by sparse space.
 
- **`eps`**: the radius of the neighbourhood around a point.
- **`min_samples`**: how many points (including the point itself) must lie within `eps` for the area to count as dense.
Each point gets one of three roles:
 
| Role | Meaning |
|---|---|
| core point | has at least `min_samples` points within `eps` |
| border point | not a core point, but within `eps` of a core point, so it joins that cluster |
| noise point | neither, and is labelled `-1` |
 
A cluster is a set of core points linked through each other's neighbourhoods, plus their border points. Clusters grow by following chains of dense points, so they can take any shape, and the number of clusters does not need to be chosen in advance.
 
## 1. DBSCAN on clean moons
 
300 points from `make_moons` with `noise=0.05`, using `eps=0.2` and `min_samples=5`:
 
- 2 clusters found, 0 noise points, **ARI = 1.00**
- All 300 points are core points at this setting, so there are no border points.
**ARI (Adjusted Rand Index)** compares the clusters with the true labels. 1.0 is a perfect match and values near 0 are no better than random.
 
## 2. Effect of `eps` (`min_samples=5`)
 
![Effect of eps](eps_effects.png)
 
| eps | Clusters | Noise points | ARI |
|---|---|---|---|
| 0.05 | 7 | 260 | 0.01 |
| 0.1 | 7 | 13 | 0.38 |
| 0.15 | 2 | 0 | 1.00 |
| 0.2 | 2 | 0 | 1.00 |
| 0.3 | 2 | 0 | 1.00 |
| 0.5 | 1 | 0 | 0.00 |
 
A very small `eps` leaves most points as noise and breaks the moons into tiny fragments. A very large `eps` merges everything into one cluster. On this data, anything from 0.15 to 0.3 works.
 
## 3. Effect of `min_samples` (`eps=0.2`)
 
![Effect of min_samples](min_samples_effects.png)
 
| min_samples | Clusters | Noise points | ARI |
|---|---|---|---|
| 3 | 2 | 0 | 1.00 |
| 5 | 2 | 0 | 1.00 |
| 10 | 2 | 0 | 1.00 |
| 15 | 2 | 0 | 1.00 |
| 20 | 10 | 81 | 0.12 |
 
Requiring too many neighbours makes points in the thinner parts of the crescents fail the density test, so the moons break apart.
 
## 4. Choosing `eps` with a k-distance plot
 
![k-distance plot](kdistance.png)
 
For each point, the distance to its 5th nearest neighbour (counting the point itself as the first neighbour, as DBSCAN does) is calculated and sorted. Most points have a distance below about 0.12, and the curve then rises sharply. That bend (the "knee") is a good starting value for `eps`, and the points to the right of it are the ones most likely to become noise.
 
The knee suggests `eps` of roughly 0.12 to 0.15. In the sweep above, 0.1 still fragments the moons, and 0.15 is the first value that works, so the plot gives a sensible starting point and not an exact answer.
 
## 5. DBSCAN vs K-Means vs hierarchical clustering
 
![Comparison at two noise levels](comparison.png)
 
| Method | ARI, noise=0.05 | ARI, noise=0.2 |
|---|---|---|
| K-Means | 0.25 | 0.28 |
| single linkage | 1.00 | 0.00 |
| ward linkage | 0.52 | 0.69 |
| DBSCAN | 1.00 | 0.44 |
 
DBSCAN settings: `eps=0.2, min_samples=5` for `noise=0.05`, and `eps=0.21, min_samples=10` for `noise=0.2`. In the noisy case these were chosen by trying a grid of values and keeping the best ARI, which needs the true labels. On real unlabelled data this isn't possible, so 0.44 is an optimistic figure for DBSCAN.
 
## Findings
 
- **DBSCAN handles curved clusters.** On clean moons it matches single linkage (ARI 1.00), while K-Means (0.25) and ward (0.52) cut across the crescents.
- **DBSCAN is not automatically the best.** At `noise=0.2` the two crescents overlap, so there is no clear low-density gap between them. The tuned DBSCAN result had 4 clusters and 57 noise points (ARI 0.44), and ward linkage was better at 0.69.
- **Both parameters matter.** Too small an `eps` gives noise and fragments, and too large merges everything. A `min_samples` that is too high for the local density also breaks clusters apart.
- **Points that don't fit are labelled as noise (-1)**, instead of being forced into a cluster. This is useful for outlier and anomaly detection.
- **No need to choose the number of clusters.** It comes out of the density structure.
## Limitations
 
- ARI needs true labels, and tuning `eps` against ARI is only possible on practice datasets.
- Only one dataset (moons), two noise levels and one random seed were tested.
- DBSCAN uses a single `eps` for the whole dataset, so it is known to struggle when clusters have very different densities. That was not tested here.
- DBSCAN works on distances, so features need to be scaled when they are on different ranges. The moons data didn't need it.
## Project structure
 
```
03-dbscan/
├── dbscan.ipynb
├── Helper_dbscan.py      # n_clusters() and plot_clusters() helper functions
├── eps_effects.png
├── min_samples_effects.png
├── kdistance.png
├── comparison.png
└── README.md
```
 
## How to run
 
```bash
pip install numpy pandas matplotlib scikit-learn jupyter
jupyter notebook dbscan.ipynb
```
 
`Helper_dbscan.py` must stay in the same folder as the notebook, because the notebook imports from it. The dataset comes from `sklearn.datasets.make_moons`, so nothing needs to be downloaded.
 
## What I learned
 
- How DBSCAN defines core, border and noise points, and how `eps` and `min_samples` control them.
- How to choose a starting `eps` from a k-distance plot.
- That density-based clustering can follow shapes that K-Means can't, but only when clusters are separated by lower-density space.
- Why a method that wins on one dataset can lose on another.
 