<div align="center">

# ECE MAKAUT ReOrganizer

### Reimagined Exam-Ready Solved Question Bank Series for MAKAUT B.Tech ECE (2022–23 to 2025–26 | 2027 Exam Edition — v1.0)

[![Batch](https://img.shields.io/badge/MAKAUT%20B.Tech%20ECE-2023--2027-142C54?style=for-the-badge)](https://github.com/Biraj2004/ECE_MAKAUT_ReOrganizer)
[![Papers](https://img.shields.io/badge/Post--Pandemic%20PYQs-2022--23%20to%202025--26-0D6E7A?style=for-the-badge)](https://github.com/Biraj2004/ECE_MAKAUT_ReOrganizer)
[![Typeset](https://img.shields.io/badge/Typeset-XeLaTeX%20(SIL%20OFL)-AF690A?style=for-the-badge)](ReOrganizer_Build_Guide.md)
[![Edition](https://img.shields.io/badge/2027%20Exam%20Edition-Version%201.0-A51C30?style=for-the-badge)](ReOrganizer_Build_Guide.md)
[![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-4A5568?style=for-the-badge)](LICENSE)

<br/>

**Authored, Typeset & Maintained by [Biraj Sarkar](https://iambiraj.vercel.app)**  
*Department of Electronics & Communication Engineering, Cooch Behar Government Engineering College (CGEC) · Batch 2023–27*

[Short Notes Web Portal](https://biraj2004.github.io/ECE_MAKAUT_Short-Notes/) • [ECE MAKAUT Short Notes](https://github.com/Biraj2004/ECE_MAKAUT_Short-Notes) • [Developer Portfolio](https://iambiraj.vercel.app) • [Build Guide](ReOrganizer_Build_Guide.md) • [Contribute](CONTRIBUTING.md)

</div>

---

## Why MAKAUT ReOrganizer?

Traditional university organizers are stuck in pre-2019 formats with cramped fonts, wall-of-text answers, missing steps, typos, and blurry diagrams. **ECE MAKAUT ReOrganizer** rebuilds the entire question-bank experience as a **modern, open-source, publisher-grade book series** modeled on top national exam guides:

- **Rolling Latest 5-Year Window (Max 5 Years | Min = Available Papers):** Engineered to always track **at most the latest 5 academic years** (shifting forward over time—e.g., `2023–24 to 2027–28` in two years—while currently covering all **4 available post-pandemic years: 2022–23 to 2025–26**). Every Group A (`1M`), Group B (`5M`), Group C (`15M`), and 2027 Syllabus Reserve question is solved cleanly in exam-hall format.
- **Memorization-First 4-Part Answer Architecture:**
  1. **Color-Coded Question Card (`\QuestionHeader`, `\VSAItem`, `\QuestionOR`):** Verbatim question with distinct Question ID, Year tag pill, and Marks badge, with consolidated `OR` variants separated onto dedicated indented lines.
  2. **Unified Open-Flow `ANSWER` Segregation & `Opening:` (`\QuickIntro`, `\AnswerDivider`):** An unboxed `ANSWER` badge + vertically centered rule cleanly opens the full solution block with a 1–2 line `Opening:` strip (`~5.5pt` balanced above and below) that flows directly into the body—no closed bottom box and zero double `\parskip` gaps.
  3. **Question-Dependent Lead-In Stems, Structured Core & Dynamic Links:** Natural 1-line signposting stems before bullets, `0.75pt`-bordered comparison tables (Adobe-proof z-order + `\hline\hline` `Total` rows), top-to-bottom math steps ($\le 2$ equals/line), boxed `\FinalAnswer`, dynamic clickable page links (`\FigRef`, `\QRef`, `\QuestionRef`), and **centered two-tier verified diagrams** (`[EXAM-DRAWABLE]` vs. `[VISUAL REFERENCE ONLY]`).
  4. **Memory Hook, Audited Star Rubric & Print-Typo Alerts:** Deterministic module star ratings derived mathematically from the audited `112M/yr` Blueprint, verbatim Official MAKAUT Syllabus scopes, mnemonics, and `\PrintNote` paper-typo alerts.
- **Complete Front & Back Cover Publishing Standard:** Includes a standalone generalized root template (`ReOrganizer_Front_Back_Cover_Template.tex` / `.pdf`) plus per-subject personalized `front_back_page/` files (**Front Cover `v1.0 • 2027 Exam Edition`**, **Syllabus & `112M/yr` Audited Blueprint**, **Contents**, module chapters, **4-Pillar Study Guide**, and **Back Cover**).
- **100% Open-Source Book Typography (SIL OFL):** Typeset in **XeLaTeX** using **Libertinus Serif** (`11pt` body), **IBM Plex Sans** (rule-based heading hierarchy, badges, tables), **IBM Plex Mono**, and **Libertinus Math**.

---

## The Complete 4-Pillar MAKAUT ECE Study Ecosystem

This repository completes the fourth pillar of an integrated open-source preparation suite for MAKAUT B.Tech ECE students—designed to work together from Day 1 of the semester right up to the exam hall:

| Pillar | Purpose | Solves |
|---|---|---|
| **1. Detailed Long Notes** | First-principles mastery, full derivations & graded numericals | Replaces fragmented textbooks with syllabus-exact depth |
| **2. Short Notes** ([Portal](https://biraj2004.github.io/ECE_MAKAUT_Short-Notes/)) | Rapid module-wise formulas, definitions & viva Q\&As | Enables fast night-before-exam sweeping |
| **3. PYQ Analysis** | 4-year weightage matrices, topic priorities & typo radar | Focuses prep via the 80/20 high-ROI syllabus rule |
| **4. MAKAUT ReOrganizer (This Project)** | Structured Exam-Hall Solved Question Bank (2022–26) | Models *exact exam-hall answer writing* with crisp structure & visuals |

---

## Subject Tracker (Semester-Wise)

| Sem | Code | Subject | Modules | Book PDF | Status |
|---|---|---|---|---|---|
| 7th SEM | `HS-HU701` | [Principles of Management](7th%20SEM/01.%20HS-HU701%20-%20Principles%20of%20Management/) | `M01–M04` (4/4) | [HS-HU701 Book PDF](7th%20SEM/01.%20HS-HU701%20-%20Principles%20of%20Management/Principles_of_Management_HS-HU701_ReOrganizer.pdf) | ✅ Complete (`56p`, v1.0) |
| 7th SEM | `PE-EC701B` | [Satellite Communication](7th%20SEM/03.%20PE-EC701B%20-%20Satellite%20Communication/) | `M01–M06` (6/6) | [PE-EC701B Book PDF](7th%20SEM/03.%20PE-EC701B%20-%20Satellite%20Communication/Satellite_Communication_PE-EC701B_ReOrganizer.pdf) | ✅ Complete (`63p`, v1.0) |
| 7th SEM | `PE-EC702B` | [Digital Image and Video Processing](7th%20SEM/06.%20PE-EC702B%20-%20Digital%20Image%20and%20Video%20Processing/) | `M01–M08` (8/8) | [PE-EC702B Book PDF](7th%20SEM/06.%20PE-EC702B%20-%20Digital%20Image%20and%20Video%20Processing/Digital_Image_and_Video_Processing_PE-EC702B_ReOrganizer.pdf) | ✅ Complete (`85p`, v1.0) |
| 7th SEM | `OE-EC704C` | [Entrepreneurship](7th%20SEM/12.%20OE-EC704C%20-%20Entrepreneurship/) | `M01–M04` (4/4) | [OE-EC704C Book PDF](7th%20SEM/12.%20OE-EC704C%20-%20Entrepreneurship/Entrepreneurship_OE-EC704C_ReOrganizer.pdf) | ✅ Complete (`49p`, v1.0, 3 verified yrs) |

---

## Repository Structure

```text
ECE_MAKAUT_ReOrganizer/
├── 7th SEM/
│   ├── 01. HS-HU701 - Principles of Management/       # Book PDF (56p), 4 modules, 300-DPI assets
│   ├── 03. PE-EC701B - Satellite Communication/       # Book PDF (63p), 6 modules, 300-DPI assets
│   ├── 06. PE-EC702B - Digital Image and Video Processing/  # Book PDF (85p), 8 modules, assets
│   └── 12. OE-EC704C - Entrepreneurship/              # Book PDF (49p), 4 modules, 300-DPI assets
├── styles/makaut_reorganizer.sty                      # Shared XeLaTeX book style package (v1.4)
├── templates/                                         # Starter skeletons for new subjects
├── scripts/                                           # Module compiler, Book builder, asset & PDF security tools
├── ReOrganizer_Front_Back_Cover_Template.tex / .pdf   # Generalized cover template
├── ReOrganizer_Build_Guide.md                         # Authoritative formatting & build specification
└── AGENTS.md / CONTRIBUTING.md / LICENSE
```

---

## Quick Build & Adding Future Subjects

```powershell
# Compile all standalone modules for a subject
.\scripts\compile_module.ps1 -Subject "PE-EC702B"

# Build Preview Book (Cover + Front Matter + available modules)
.\scripts\build_book.ps1 -Subject "PE-EC702B" -Preview

# Build Complete Subject Book (Cover + Front Matter + Modules + Study Ecosystem + Back Cover)
.\scripts\build_book.ps1 -Subject "PE-EC702B"
```

To add a new subject cleanly across any semester, copy the standardized starter skeletons in [templates/](templates/) (`TEMPLATE_Front_Matter.tex`, `TEMPLATE_Back_Matter.tex`, `TEMPLATE_Module.tex`) and follow the 7-Step Playbook in [ReOrganizer_Build_Guide.md](ReOrganizer_Build_Guide.md).

---

## Open-Source License & Sharing

Created and maintained as a free educational initiative by **Biraj Sarkar** ([iambiraj.vercel.app](https://iambiraj.vercel.app)).  
Academic notes, LaTeX templates, and original schematics are licensed under **[CC BY-NC-SA 4.0](LICENSE)** (free to share and adapt with attribution for non-commercial academic use; **strictly not for commercial resale**). Third-party open-license figures retain their respective Wikimedia Commons licenses as documented in each subject's `assets/ATTRIBUTION.md`.

**Independent Educational Disclaimer:** *ECE MAKAUT ReOrganizer* is an independent student-authored open-source project and is **not** affiliated with, sponsored by, or endorsed by MAKAUT (WB), CGEC, or any commercial publisher. Past university paper codes and question prompts are quoted strictly for non-commercial academic preparation and commentary under fair dealing.

If this project helped your preparation, **star the repository** and share it freely with your batchmates and juniors!
