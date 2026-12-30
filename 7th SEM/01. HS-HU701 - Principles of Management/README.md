# HS-HU701 — Principles of Management (Per-Subject Guide)

> **Semester:** VII (B.Tech ECE, MAKAUT) · **Edition:** Version 1.0 (2027 Exam Edition)  
> **Coverage Window:** 4 Available Post-Pandemic Papers (`2022–23` to `2025–26` | Rolling 5-Year Max Rule)  
> **Output Book:** [HS-HU701_Principles_of_Management_ReOrganizer.pdf](HS-HU701_Principles_of_Management_ReOrganizer.pdf) (`56 pages`, `100% Audited 112M/yr`)

---

## Subject Folder Layout

- `front_back_page/` — Subject-personalized `HS-HU701_Front_Matter.tex` (Front Cover, Edition Notice, `112M/yr` Audited Blueprint) and `HS-HU701_Back_Matter.tex` (4-Pillar Ecosystem & Branded Back Cover).
- `modules/` — Self-contained standalone module `.tex` & `.pdf` files (`M01`–`M04`).
- `assets/` — Packed `300 DPI` exam-drawable schematics (`generate_diagrams.py`), module subfolders (`module1..4/`), and license ledger (`assets/ATTRIBUTION.md`).

---

## Analyzed MAKAUT Question Papers & Audited `112M/yr` Matrix

- **2022–23:** `CS/B.TECH(N)/ODD/SEM-7/7719/2022-2023/I019`
- **2023–24:** `CS/B.TECH(N)/ODD/SEM-7/7719/2023-2024/I019` (UPID: `007719`)
- **2024–25:** `CS/B.TECH(N)/ODD/SEM-7/7719/2024-2025/I019` (UPID: `007719`)
- **2025–26:** `CS/B.TECH(N)/ODD/SEM-7/7719/2025-2026/I019` (UPID: `007719`)

| Mod | Subject Module | 22–23 | 23–24 | 24–25 | 25–26 | 4-Yr Avg | Stars |
|---|---|---:|---:|---:|---:|---:|---|
| **M1** | Basic Concepts, Planning & Organization Structure | 58M | 43M | 8M | 86M | **48.8M** | ★★★★★ Critical |
| **M2** | Management & Society, People Mgmt. & Competencies | 24M | 36M | 28M | 3M | **22.8M** | ★★★★★ Critical |
| **M3** | Leadership, Decision Making & Economic/Quant. Analysis | 4M | 3M | 63M | 16M | **21.5M** | ★★★★☆ High |
| **M4** | Customer Mgmt. & Operations / Technology Mgmt. | 26M | 30M | 13M | 7M | **19.0M** | ★★★★☆ High |
| **Total** | **Full Paper Offered Marks Audit** | **112M** | **112M** | **112M** | **112M** | **112.0M** | **100% Audited** |

---

## Notable Cross-Module Split & PYQ Nuances

1. **Split Group-C Bundle (`2024–25 Q10`):** Part `(a)` (`10M` on SQC Control Charts) belongs to **Module 3**, while Part `(b)` (`5M` short note on Kaizen) belongs to **Module 4**. Both modules retain the full verbatim header/cross-links cleanly via `\QRef` without duplicating full solutions.
2. **`2023–24 Q1(X)` Ambiguity Clarification:** *"Performance appraisal serves as a basis for"* lists both *(a) Training* and *(b) Promotion*; the primary textbook key is **(b) Promotion**, while `\VSAItem`'s Concept Anchor notes its secondary use in training-needs analysis and compensation.

---

## Build Commands (From Repo Root)

```powershell
# Compile all 4 standalone modules
.\scripts\compile_module.ps1 -Subject "HS-HU701"

# Build the complete HS-HU701 Question Bank Book (pure XeLaTeX)
.\scripts\build_book.ps1 -Subject "HS-HU701"
```
