#Functions for quantization
import numpy as np
from sklearn.cluster import KMeans
def quantization(img,k,seed,sample_size=10000):
    h,w,_=img.shape
    pixels=img.reshape(-1,3)
    rng=np.random.default_rng(seed)
    n=min(sample_size,len(pixels))
    samples=pixels[rng.choice(len(pixels),size=n,repeat=False)]
    km=KMeans(n_clusters=k,n_init=3,random_state=seed).fit(samples)
    labels=km.predict(pixels)
    new_pixels=km.cluster_centers_[labels]
    return new_pixels.reshape(h,w,3),km.cluster_centers_