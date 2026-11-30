# Image Colour Quantization with K-Means
 
Reducing a photo from hundreds of thousands of colours to just `k` colours using K-Means clustering, then measuring how much quality is lost and how much size is saved.
 
## The idea
 
A colour image is a grid of pixels, and each pixel is three numbers: `[R, G, B]`. Flattening a 427 × 640 image gives a table of 273,280 rows and 3 columns, which is exactly the kind of data K-Means works on.
 
1. Treat every pixel as a data point with 3 features (R, G, B).
2. Fit K-Means with `k` clusters. Each centroid is one colour in the new **palette**.
3. Replace every pixel with the colour of its cluster's centroid.
4. Reshape back to `(height, width, 3)` to get the quantized image.
To keep it fast, the palette is learned from a random sample of 10,000 pixels, then every pixel in the image is assigned to its nearest palette colour.
 
## Results
 
### Image 1: China (`china.jpg`)
 
![China image at different k values](china_k_comparison.png)
 
### Image 2: Flower (`flower.jpg`)
 
![Flower at different k values](flower_k_comparison.png)
 
### Quality and compression
 
| k (colours) | Compression ratio | PSNR, china (dB) | PSNR, flower (dB) |
|---|---|---|---|
| 2 | 24.0x | 17.04 | 19.56 |
| 8 | 8.0x | 24.87 | 26.50 |
| 16 | 6.0x | 27.52 | 29.53 |
| 32 | 4.8x | 30.00 | 31.79 |
| 64 | 4.0x | 32.31 | 34.00 |
 
Extra runs: the china image at k=3 gave 19.93 dB (12.0x), and the flower at k=4 gave 23.43 dB (12.0x).
 
**Metrics used**
- **PSNR** (Peak Signal-to-Noise Ratio, in dB): measures how close the quantized image is to the original. Higher is better. Roughly, below 20 dB is poor, 20 to 30 dB shows noticeable loss, and 30 dB and above looks good.
- **Compression ratio**: original size (24 bits per pixel) divided by the quantized size (`ceil(log2(k))` bits per pixel for the index, plus the `k × 24` bit palette). This is a theoretical figure from bit counts, not a measured file size.
## Findings
 
- **More colours means higher quality but less compression.** For the china image, going from k=2 to k=64 raises PSNR from 17.04 dB to 32.31 dB, while the compression ratio falls from 24x to 4x.
- **Returns shrink as k grows.** From k=2 to k=8, PSNR rises by about 3.9 dB per doubling of k for the china image. Beyond k=8, each doubling adds only about 2.3 to 2.7 dB, while the compression ratio keeps dropping.
- **Low k gives visible banding.** At k=8, the smooth sky in the china image breaks into flat patches of colour. By k=16 to 32 the image looks close to the original, and k=64 is hard to tell apart from it.
- **The flower scores higher than the china image at every k**, by roughly 1.6 to 2.5 dB. A likely reason is that the flower photo has a more limited colour range (a dark, blurred teal background and orange petals), while the china image has a gradient sky, many greens and fine detail. So the same k can represent the flower more accurately.
- **The compression ratio is identical for both images**, because it depends only on `k` and the image size, not on the content. Quality is what differs between images.
- **The best k depends on the image.** Taking about 30 dB as "good", the flower reaches it at around k=16 (29.53 dB) and the china image at k=32 (30.00 dB).
## Limitations
 
- PSNR measures pixel-by-pixel error, not how the image looks to a person, so it's a guide rather than a final judgement.
- The compression ratio is calculated from bit counts. I did not compare real file sizes (for example, a palette PNG against the original JPG).
- Only two images were tested, and both are photographs.
## Project structure
 
```
01-image-color-quantization/
├── Image_quantisation.ipynb      # step-by-step walkthrough on the china image (functions defined inline)
├── Image_quantisation_2.ipynb    # flower image, using the helper module
├── Quantization.py               # reusable functions: quantization, psnr, compression_ratio, evaluate
├── images/                       # original photos and result figures
└── README.md
```
 
## How to run
 
```bash
pip install numpy matplotlib scikit-learn jupyter
jupyter notebook
```
 
Both images come from `sklearn.datasets.load_sample_image`, so nothing needs to be downloaded. To use your own photo, load it with `matplotlib.image.imread` and divide by 255 if the values are 0 to 255 (check `img.max()` first). The functions expect values between 0 and 1.
 
```python
from Quantization import evaluate
 
img = load_sample_image("flower.jpg") / 255.0
results = evaluate(img, [2, 4, 8, 16, 32, 64])
```
 
## What I learned
 
- How an image becomes a table of data: reshaping `(H, W, 3)` into `(H×W, 3)` and back.
- Fitting K-Means on a sample and predicting on the full data to save time.
- Choosing `k` as a design decision driven by quality (PSNR) and size, instead of by elbow or silhouette scores.
- Moving reusable code into a separate `.py` module that several notebooks can import.
## Ideas to extend
 
- Add a flat graphic or logo with few solid colours, and compare how low `k` can go.
- Compute the elbow and silhouette scores for each image and compare them with PSNR.
- Measure real file sizes of palette PNG outputs.
- Compare with `MiniBatchKMeans` for speed.
 