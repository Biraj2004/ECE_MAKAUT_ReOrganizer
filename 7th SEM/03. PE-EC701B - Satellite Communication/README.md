# PE-EC701B — Satellite Communication (`ECE MAKAUT ReOrganizer`)

**Edition:** Version 1.0 (2027 Exam Edition) • **Target Scope:** All 4 Post-Pandemic Papers (`2022–23`, `2023–24`, `2024–25`, `2025–26`)

---

## Verified 4-Year Offered-Marks Audit (`112M/yr`, 448M Total)

| Mod | Module Title | 22–23 | 23–24 | 24–25 | 25–26 | 4-Yr Avg | Star Rating |
|---|---|---|---|---|---|---|---|
| **M01** | Intro, Frequency Bands & Orbits Overview | 11M | 10M | 13M | 41M | **18.8M** | 4★ High |
| **M02** | Orbital Mechanics, Kepler's Laws & GEO | 29M | 32M | 11M | 26M | **24.5M** | 5★ Critical |
| **M03** | Satellite Sub-Systems (TTC&M, AOCS, Power, Transp.) | 17M | 32M | 37M | 18M | **26.0M** | 5★ Critical |
| **M04** | Typical Phenomena (Eclipse, Sun Outage & Doppler) | 2M | 1M | 6M | 1M | **2.5M** | 2★ Selective |
| **M05** | Satellite Link Budget, $T_{\text{sys}}$, Friis & $C/N$ | 17M | 36M | 39M | 26M | **29.5M** | 5★ Critical |
| **M06** | Modulation & Multiple Access (FM/FDMA/TDMA/CDMA) | 36M | 1M | 6M | 0M | **10.8M** | 3★ Medium |
| **Total** | **Full Paper Offered Marks Audit** | **112M** | **112M** | **112M** | **112M** | **112.0M** | **100% Audited** |

---

## Cross-Module Split Bundles & Paper Typo Log

- **Cross-Module Split Group-C Questions:** `22–23 Q7` splits across M01 (`Q7(a)`) and M02 (`Q7(b)`); `23–24 Q7` splits across M02 (`Q7(a,c)`) and M03 (`Q7(b)`); `23–24 Q9` & `Q11` split between M03 (`(a)`) and M05 (`(b,c)`); `24–25 Q9` splits across M02 (`(a)`) and M04 (`(b)`); `25–26 Q7` splits across M02 (`Q7(a,b)`) and M01 (`Q7(c)` / `Q2`); `25–26 Q10` splits across M05 (`Q10(a)`), M01 (`Q10(b)`), and M02 (`Q10(c)`). Symmetric clickable `\QRef` links tie every split pair together.
- **Printed Paper Typos Flagged (`\PrintNote`):**
  1. `2022–23 Q10(c)`: Printed `"T! carrier"` for **T1 carrier** ($1.536\text{ Mb/s}$ payload / $1.544\text{ Mb/s}$ framed).
  2. `2023–24 Q1(VII)`: Printed `"1NSAT-IA"` for **INSAT-1A**.
  3. `2023–24 Q10(a)`: Printed Earth mass $M = 5.98 \times 10^{28}$ instead of true Earth mass **$5.972 \times 10^{24}\text{ kg}$** ($\mu = GM = 3.986 \times 10^{14}\text{ m}^3/\text{s}^2$).
  4. `2024–25 Q7(b)`: Printed `"Altitude of GEO = 35768 Km"` instead of standard $35{,}786\text{ km}$.
  5. `2025–26 Q5 & Q6`: Printed `"difference frequency bands"` (for *different*) and `"bend pipe transponder"` (for *bent pipe*).

---

## Build Commands

```powershell
# Compile standalone modules
.\scripts\compile_module.ps1 -Subject "PE-EC701B"

# Build Complete ReOrganizer Book PDF
.\scripts\build_book.ps1 -Subject "PE-EC701B"
```
