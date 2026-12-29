# Asset Attribution — PE-EC702B (Digital Image and Video Processing)

All diagrams and visual assets in this subject folder are verified open-license resources (Wikimedia Commons) or 300-DPI technical illustrations generated under **CC BY-NC-SA 4.0**.

## Module 1: Digital Image Fundamentals

- **Downloaded Wikimedia Commons Assets** (conceptual/visual references, checked for non-overlap)
- `module1/fig_m1_photoreceptor_dist.png` — Source: [Human_photoreceptor_distribution.svg](https://commons.wikimedia.org/wiki/File:Human_photoreceptor_distribution.svg) | License: **CC BY-SA 3.0** | Author: Cmglee (based on Wandell's *Foundations of Vision*)
- `module1/fig_m1_mach_band.png` — Source: [Mach_band.svg](https://commons.wikimedia.org/wiki/File:Mach_band.svg) | License: **Public domain** | Author: Wikimedia Commons
- `module1/fig_m1_simultaneous_contrast.png` — Source: [Simultaneous_Contrast.svg](https://commons.wikimedia.org/wiki/File:Simultaneous_Contrast.svg) | License: **Public domain** | Author: Wikimedia Commons
- `module1/fig_m1_bilinear_interp.png` — Source: [Bilinear_interpolation_visualisation.svg](https://commons.wikimedia.org/wiki/File:Bilinear_interpolation_visualisation.svg) | License: **CC BY-SA 3.0** | Author: Cmglee

### Generated 300-DPI Technical & Exam-Drawable Diagrams (`generate_m1_diagrams.py` & `generate_diagrams.py`, CC BY-NC-SA 4.0)
- `module1/fig_m1_dip_steps.png` — 10 Fundamental Steps in Digital Image Processing & Central Knowledge Base
- `module1/fig_m1_eye_exam_schematic.png` — Simplified 8-label exam-drawable cross-section of the human eye (Cornea, Iris/Pupil, Lens, Sclera, Choroid, Retina, Fovea, Optic Nerve & Blind Spot)
- `module1/fig_m1_retinal_geometry.png` — Similar-Triangles Retinal Image Formation Geometry ($d_f \approx 17\text{ mm}$)
- `module1/fig_m1_weber_adaptation.png` — Brightness Adaptation Windows ($10^{10}$ range) & Weber Ratio Discrimination Curve
- `module1/fig_m1_sensor_arrangements.png` — Single Sensor, 1D Sensor Strip, and 2D CCD/CMOS Sensor Array
- `module1/fig_m1_sampling_quantization_demo.png` — Spatial Sampling (Checkerboard) & Amplitude Quantization (False Contouring) Demonstration
- `module1/fig_m1_pixel_adjacency.png` — DIP Coordinate Neighborhoods ($N_4, N_D, N_8$), Unique $m$-Path Resolution, and $D_4$/$D_8$ Contours

## Module 2: Image Enhancements and Filtering
- `module2/fig_m2_hist_equalization_wiki.png` — Source: [Histogram_equalization.png](https://commons.wikimedia.org/wiki/File:Histogram_equalization.png) | License: **CC0** | Author: Phillip Capper
- `module2/fig_m2_median_filter_wiki.png` — Source: [Median_filtering.png](https://commons.wikimedia.org/wiki/File:Median_filtering.png) | License: **CC BY-SA 4.0** | Author: B.Palackova

## Module 3: Color Image Processing
- `module3/fig_m3_rgb_hsi_models.png` — Exam-drawable RGB unit color cube + HSI double-cone model (`generate_diagrams.py`, **CC BY-NC-SA 4.0**)

## Module 4: Image Segmentation
- `module4/fig_m4_sobel_demo.png` — Source: [Valve_sobel_(3).PNG](https://commons.wikimedia.org/wiki/File:Valve_sobel_(3).PNG) | License: **CC BY-SA 3.0** | Author: Simpsons contributor (talk)

## Module 6: Image Compression
- `module6/fig_m6_dct_basis.png` — Source: [DCT-8x8.png](https://commons.wikimedia.org/wiki/File:DCT-8x8.png) | License: **Public domain** | Author: Devcore
- `module6/fig_m6_jpeg_zigzag.png` — Source: [JPEG_ZigZag.svg](https://commons.wikimedia.org/wiki/File:JPEG_ZigZag.svg) | License: **Public domain** | Author: Alex Khristov


## Generated 300-DPI Technical Diagrams (Modules 2–8, `assets/generate_diagrams.py`, CC BY-NC-SA 4.0)
- `module2/fig_m2_gray_transforms.png` — Intensity transformation curves & 8-bit bit-plane slicing diagram
- `module2/fig_m2_histograms.png` — Canonical histogram shapes & solved `[2..6]->[0..7]` stretch plot
- `module2/fig_m2_freq_filters.png` — ILPF/BLPF/GLPF & HPF radial profiles + 5-stage Homomorphic pipeline
- `module2/fig_m2_spatial_derivatives.png` — 1st vs. 2nd-order derivatives & Unsharp/Highboost schematic
- `module3/fig_m3_hsi_and_complements.png` — $180^\circ$ color complements wheel, HSI sectors & $I$-only equalization
- `module4/fig_m4_discontinuity_masks.png` — Point, Line, Roberts, Prewitt, Sobel, and Laplacian spatial kernels
- `module4/fig_m4_chain_code.png` — 8-directional Freeman chain code compass & $3\times 3$ square clockwise trace
- `module5/fig_m5_wavelets_qmf.png` — Multi-resolution Heisenberg tiling & 2-channel QMF subband filter bank
- `module6/fig_m6_compression.png` — Baseline JPEG 5-stage encoder & bottom-up Huffman tree (`2022-23 Q11(b)`)
- `module7/fig_m7_video_coding.png` — Block Matching Motion Estimation & I/P/B frame prediction / GOP hierarchy
- `module8/fig_m8_shot_recognition.png` — Temporal shot boundary detection (hard vs. soft cuts) & recognition pipeline
