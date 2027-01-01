# PE-EC702B — Digital Image and Video Processing (Per-Subject Guide)

> **Semester:** VII (B.Tech ECE, MAKAUT) · **Edition:** Version 1.0 (2027 Exam Edition)  
> **Coverage Window:** 4 Available Post-Pandemic Papers (`2022–23` to `2025–26` | Rolling 5-Year Max Rule)  
> **Output Book:** [PE-EC702B_Digital_Image_and_Video_Processing_ReOrganizer.pdf](PE-EC702B_Digital_Image_and_Video_Processing_ReOrganizer.pdf) (`85 pages`, `100% Audited 112M/yr`)

---

## Subject Folder Layout

- `front_back_page/` — Subject-personalized `PE-EC702B_Front_Matter.tex` (Front Cover, Edition Notice, `112M/yr` Audited Blueprint) and `PE-EC702B_Back_Matter.tex` (4-Pillar Ecosystem & Branded Back Cover).
- `modules/` — Self-contained standalone module `.tex` & `.pdf` files (`M01`–`M08`).
- `assets/` — Packed `300 DPI` schematics (`generate_diagrams.py`), verified Wikimedia figures (`module1..8/`), and full license ledger (`assets/ATTRIBUTION.md`).

---

## Analyzed MAKAUT Question Papers & Verified Weightage Matrix

- **2022–23:** `CS/B.TECH(N)/ODD/SEM-7/7712/2022-2023/I065`
- **2023–24:** `CS/B.TECH(N)/ODD/SEM-7/7712/2023-2024/I065` (UPID: `007712`)
- **2024–25:** `CS/B.TECH(N)/ODD/SEM-7/7712/2024-2025/I065` (UPID: `007712`)
- **2025–26:** `CS/B.TECH(N)/ODD/SEM-7/7712/2025-2026/I065` (UPID: `007712`)

| Mod | Subject Module | 22–23 | 23–24 | 24–25 | 25–26 | 4-Yr Avg | Stars |
|---|---|---:|---:|---:|---:|---:|---|
| **M1** | Digital Image Fundamentals | 42M | 10M | 27M | 34M | **28.3M** | ★★★★★ Critical |
| **M2** | Image Enhancements & Filtering | 42M | 41M | 15M | 7M | **26.3M** | ★★★★★ Critical |
| **M3** | Color Image Processing | 4M | 21M | 20M | 31M | **19.0M** | ★★★★☆ High |
| **M4** | Image Segmentation | 4M | 20M | 7M | 6M | **9.3M** | ★★★☆☆ Medium |
| **M5** | Wavelets & Multi-Resolution | 2M | 17M | 1M | 7M | **6.8M** | ★★★☆☆ Medium |
| **M6** | Image Compression | 17M | 2M | 17M | 27M | **15.8M** | ★★★★☆ High |
| **M7** | Fundamentals of Video Coding | 1M | 1M | 10M | 0M | **3.0M** | ★★☆☆☆ Selective |
| **M8** | Video Seg. & Object Recognition | 0M | 0M | 15M | 0M | **3.8M** | ★★☆☆☆ Selective |
| **Total** | **Full Paper Offered Marks Audit** | **112M** | **112M** | **112M** | **112M** | **112.0M** | **100% Audited** |

---

## Known MAKAUT Paper Anomalies Flagged in `\PrintNote{...}`

1. **`M01 Q.7(c)` (`2024–25 Q10`):** Official paper split the `5×5` matrix across pages 1–2 and omitted sub-question prompts & `$V$`-set definitions. Solved cleanly for standard Gonzalez & Woods metrics ($D_e, D_4, D_8$ and $4/8/m$-paths).
2. **`M03 Q.5(a)` (`2024–25 Q9(a)`):** Official paper misprinted `"HUV"` and `"HIS"` instead of **`YUV`** and **`HSI`**.
3. **`M04 Q.2` (`2024–25 Q4`):** Chain code string `7 8 8 7 7 0 3 1 2` contained invalid digit `8` (valid Freeman 8-codes are `0..7`); solved cleanly treating `8 ≡ 0 (mod 8)`.

---

## Build Commands (From Repo Root)

```powershell
# Compile all 8 standalone modules
.\scripts\compile_module.ps1 -Subject "PE-EC702B"

# Build the complete 85-page PE-EC702B Question Bank Book (pure XeLaTeX)
.\scripts\build_book.ps1 -Subject "PE-EC702B"
```
