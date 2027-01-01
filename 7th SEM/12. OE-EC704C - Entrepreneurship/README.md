# OE-EC704C — Entrepreneurship (Per-Subject Guide)

> **Semester:** VII (B.Tech ECE / ROB Open Elective, MAKAUT) · **Edition:** Version 1.0 (2027 Exam Edition)  
> **Coverage Window:** All 3 Verified Available Post-Pandemic Papers (`2023–24` to `2025–26` | Rolling 5-Year Max Rule)  
> **Output Book:** [OE-EC704C_Entrepreneurship_ReOrganizer.pdf](OE-EC704C_Entrepreneurship_ReOrganizer.pdf) (`49 pages`, `100% Audited 112M/yr`)

---

## Subject Folder Layout

- `front_back_page/` — Subject-personalized `OE-EC704C_Front_Matter.tex` (Front Cover, Edition Notice, `112M/yr` Audited Blueprint) and `OE-EC704C_Back_Matter.tex` (4-Pillar Ecosystem & Branded Back Cover).
- `modules/` — Self-contained standalone module `.tex` & `.pdf` files (`M01`–`M04`).
- `assets/` — Packed `300 DPI` exam-drawable schematics (`generate_diagrams.py`), module subfolders (`module1..4/`), and license ledger (`assets/ATTRIBUTION.md`).

---

## Analyzed MAKAUT Question Papers & Audited `112M/yr` Matrix

- **2022–23:** *Not publicly archived online across MAKAUT/student repositories (`CS/B.TECH(N)/ODD/SEM-7/7718/2022-2023/I124`); unasked syllabus topics covered in Part D Reserves.*
- **2023–24:** `CS/B.TECH(N)/ODD/SEM-7/7718/2023-2024/I124` (Paper Code: `OE-EC704C / OE-ROB 701B`, UPID: `007718`)
- **2024–25:** `CS/B.TECH(N)/ODD/SEM-7/7718/2024-2025/I124` (UPID: `007718`)
- **2025–26:** `CS/B.TECH(N)/ODD/SEM-7/7718/2025-2026/I124` (UPID: `007718`)

| Mod | Subject Module | 23–24 | 24–25 | 25–26 | 3-Yr Avg | Stars |
|---|---|---:|---:|---:|---:|---|
| **M1** | Industrial Policy (NIP-91), Entrepreneurship & SSIs | 33M | 22M | 60M | **38.3M** | ★★★★★ Critical |
| **M2** | Market Survey, Pricing, Channels, Promotion & Finance | 22M | 21M | 32M | **25.0M** | ★★★★★ Critical |
| **M3** | Financial Mgmt., Working Capital, BEP & Taxation | 29M | 22M | 0M | **17.0M** | ★★★★☆ High |
| **M4** | Decision Making, Forecasting, Motivation & PPR/DPR | 28M | 47M | 20M | **31.7M** | ★★★★★ Critical |
| **Total** | **Full Paper Offered Marks Audit** | **112M** | **112M** | **112M** | **112.0M** | **100% Audited** |

---

## Notable Trends & Typo Verification

1. **`2023–24 Q1(VII)` Paper Typo:** Prints *"Who is an an Entrepreneur?"* (duplicate *"an"* preserved verbatim and noted cleanly).
2. **`M3` Rebound Alert (`0M` in `2025–26`):** Module 3 dropped from `29M` (`2023–24`) and `22M` (`2024–25`) to `0M` in `2025–26`, making Break-Even Analysis, Capital Structure, GST/Advance Tax, Working Capital Cycle, and Double-Entry Bookkeeping top 2027 targets.
3. **`M4` Consecutive Streak (`Forecasting`):** Demand Forecasting / Forecasting appeared across all three papers (`2023–24 Q6 [5M]`, `2024–25 Q7 [15M]`, `2025–26 Q9 [15M]`).

---

## Build Commands (From Repo Root)

```powershell
# Compile all 4 standalone modules
.\scripts\compile_module.ps1 -Subject "OE-EC704C"

# Build the complete OE-EC704C Question Bank Book (pure XeLaTeX)
.\scripts\build_book.ps1 -Subject "OE-EC704C"
```
