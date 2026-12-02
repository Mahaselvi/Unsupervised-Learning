# Hierarchical Clustering
 
Hands-on exploration of agglomerative (hierarchical) clustering: how a dendrogram is built, how the four linkage methods differ, and how hierarchical clustering compares with K-Means on synthetic and real data.
 
## How it works
 
1. Every point starts as its own cluster.
2. The two closest clusters are merged, and this repeats until only one cluster is left.
3. The merge history is drawn as a **dendrogram** (a tree). Cutting the tree at a chosen height, or at a chosen number of clusters, gives the final clusters.
The **linkage** decides how the distance between two *clusters* is measured:
 
| Linkage | Distance between two clusters |
|---|---|
| single | distance between the closest pair of points, one from each cluster |
| complete | distance between the farthest pair of points |
| average | mean of all pairwise distances between points in the two clusters |
| ward | merge the pair of clusters that increases the total within-cluster variance the least |
 
## 1. Building a dendrogram on a small dataset
 
15 points from `make_blobs` (3 centres), with ward linkage. Each point is labelled by its index, so the first merges in the tree can be matched to the closest pairs in the scatter plot.
 
![Small demo: points and dendrogram](Dendrogram_demo.png)
 
## 2. Four linkages on `make_moons`
 
Same data (300 points, `noise=0.05`), same `n_clusters=2`. Only the linkage changes. K-Means is included as a baseline.
 
![K-Means and four linkages on make_moons](Makemoons.png)
 
| Method | ARI |
|---|---|
| K-Means | 0.25 |
| single | **1.00** |
| complete | 0.40 |
| average | 0.31 |
| ward | 0.52 |
 
**ARI (Adjusted Rand Index)** compares the clusters with the true labels. 1.0 is a perfect match and values near 0 are no better than random.
 
Single linkage separates the moons perfectly. Within each crescent, neighbouring points are very close, and the gap between the two crescents is larger. Because single linkage only looks at the nearest pair of points, it follows each curve and joins the crescents last. The other methods favour compact groups, so they cut across the crescents, much like K-Means does.
 
### More noise (`noise=0.2`)
 
The same comparison on noisier moons (same 300 points and random seed, only the noise changes):
 
![Noisy moons](Makemoons_2.png)
 
| Method | ARI |
|---|---|
| K-Means | 0.28 |
| single | 0.00 |
| complete | 0.15 |
| average | 0.29 |
| **ward** | **0.69** |
 
**Single linkage is fragile to noise.** Its ARI fell from 1.00 to 0.00, because stray points bridge the two crescents and the nearest-pair rule chains them together. Ward was the best method at 0.69.
 
## 3. Wine dataset (178 samples, 13 features, 3 classes)
 
The features were standardised first, because distance-based methods would otherwise be dominated by features with large values, such as proline. Each linkage was cut into 3 clusters and compared with the true wine classes.
 
| Method | ARI |
|---|---|
| single | -0.007 |
| complete | 0.577 |
| average | -0.005 |
| **ward** | **0.790** |
| K-Means (for comparison) | 0.897 |
 
![Wine dendrogram and PCA plot (ward)](Wine_clustering.png)
 
![Wine K-Means clusters on PCA](Kmeans_clustering.png)
 
The PCA plots project the 13 features down to 2 dimensions for visualisation only. The clustering itself uses all 13 scaled features.
 
In the ward dendrogram, the last merges happen at distances of roughly 12.6, 27.7 and 35.4. The large jump from 12.6 to 27.7 shows that cutting just below it gives 3 clusters, which matches the 3 true classes. The dashed line at 20 in the plot marks this cut. The dendrogram is truncated to its last 20 merges, and the numbers in brackets are the number of samples in each branch.
 
## Findings
 
- **The best linkage depends on the data.** Single linkage is the best on the moons and nearly useless on Wine, while ward is the best on Wine and mediocre on the moons.
- **Ward works well on compact, round-ish clusters** such as Wine, because it minimises within-cluster variance, which is the same objective as K-Means.
- **Single linkage suits elongated or curved clusters** that are well separated, such as the moons, but it is sensitive to noise, outliers and chaining (ARI 1.00 on the clean moons, 0.00 at `noise=0.2`). On Wine, single and average linkage with 3 clusters give one huge cluster (174 points) and two tiny ones (3 and 1 points), so their ARI is about 0.
- **K-Means beat hierarchical clustering on Wine** (0.90 against 0.79 for the best linkage), even though hierarchical clustering doesn't need k to be chosen in advance. Hierarchical clustering is not automatically better.
- **The dendrogram helps choose k.** A large vertical gap before a merge suggests a natural cut.
## Limitations
 
- ARI needs true labels, so it can only be used on labelled practice datasets. For unlabelled data, a measure like silhouette score is needed, and silhouette favours round clusters, so it can mislead on shapes like the moons.
- Only two noise levels (0.05 and 0.2) and one random seed were used for the moons.
- Hierarchical clustering needs a full pairwise distance matrix, so it suits datasets of up to a few thousand points rather than very large ones.
## Project structure
 
```
02-hierarchical-clustering/
├── hierarchical_clustering.ipynb
├── Dendrogram_demo.png
├── Makemoons_1.png
├── Makemoons_2.png
├── Wine_clustering.png
├── Kmeans_clustering.png
└── README.md
```
 
## How to run
 
```bash
pip install numpy pandas matplotlib scikit-learn scipy jupyter
jupyter notebook hierarchical_clustering.ipynb
```
 
All datasets come from scikit-learn (`make_blobs`, `make_moons`, `load_wine`), so nothing needs to be downloaded.
 
## What I learned
 
- How a dendrogram is built from the merge history (`scipy.cluster.hierarchy.linkage`) and cut into clusters with `fcluster`.
- How each linkage defines the distance between clusters, and why that changes the result.
- How to evaluate clustering against true labels with ARI.
- Why scaling matters for distance-based methods.
- That no single algorithm or linkage wins everywhere.
 