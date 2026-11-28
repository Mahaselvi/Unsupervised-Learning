#Functions for quantization
import numpy as np
from sklearn.cluster import KMeans
def quantization(img,k,seed=42,sample_size=10000):
    h,w,_=img.shape
    pixels=img.reshape(-1,3)
    rng=np.random.default_rng(seed)
    n=min(sample_size,len(pixels))
    samples=pixels[rng.choice(len(pixels),size=n,replace=False)]
    km=KMeans(n_clusters=k,n_init=3,random_state=seed).fit(samples)
    labels=km.predict(pixels)
    new_pixels=km.cluster_centers_[labels]
    return new_pixels.reshape(h,w,3),km.cluster_centers_

def psnr(original,new):
    mse=np.mean((original-new)**2)
    return 10*np.log10(1.0/mse)

def compression_ratio(k,n_pixels):
    original_bits=n_pixels*24
    bits_per_index=int(np.ceil(np.log2(k)))
    new_bits=n_pixels*bits_per_index+k*24
    return original_bits/new_bits

def evaluate(img,ks):
    h,w,_=img.shape
    results=[]
    for k in ks:
        new_img,palette=quantization(img,k)
        results.append({'k':k, 
                        'image':new_img,
                        'psnr':psnr(img,new_img),
                        'compression':compression_ratio(k,h*w),})
    return results