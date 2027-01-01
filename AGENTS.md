# AGENTS.md — ECE MAKAUT ReOrganizer

> Read this before editing any file in `ECE_MAKAUT_ReOrganizer`.

---

## Project Overview

**ECE MAKAUT ReOrganizer** is an open-source, book-grade solved Question Bank series for **MAKAUT B.Tech ECE**, reimagined from the ground up to replace outdated legacy organizers.

- **Scope (Rolling 5-Year Window Rule):** Targets **at most the latest 5 academic years** (minimum = all available verified post-pandemic papers based on availability and doability). Currently covers **4 available years (`2022–23 to 2025–26`)** for **2027** exams (**Version 1.0**); shifts forward cleanly as newer papers arrive (e.g., `2023–24 to 2027–28` two years ahead).
- **Pedagogy:** Structured, memorization-friendly, exam-ready answers:
  1. Verbatim question + Year & Marks badge (`\QuestionHeader` / `\VSAItem`)
  2. **Visual `ANSWER` Segregation + `Opening:` (1–2 lines)** to write first in the exam hall (`\QuickIntro` / `\AnswerDivider`)
  3. **Question-dependent Lead-In Stems + point-wise breakdown / derivations / comparison tables** (`0.75pt` Adobe-proof z-order grids)
  4. **Two-tier verified diagrams** (`[Exam-Drawable]` clean pen-sketchable vs. `[Visual Reference]` conceptual intuition)
  5. **Boxed Final Answers** (numericals) & **Memory Hook / Examiner's Edge**
- **Typesetting Stack (100% Open Source):**
  - Compiler: **XeLaTeX only**
  - Fonts (SIL OFL): **Libertinus Serif** (body), **IBM Plex Sans** (headings, badges, tables), **IBM Plex Mono** (code/bitstrings), **Libertinus Math** (math)

---

## Directory Structure

```
ECE_MAKAUT_ReOrganizer/
├── AGENTS.md                           # This file
├── ReOrganizer_Build_Guide.md          # Generalized formatting, asset & content spec
├── ReOrganizer_Front_Back_Cover_Template.tex / .pdf  # Generalized standalone Front & Back cover template
├── README.md                           # Public project overview, ecosystem branding & status
├── CONTRIBUTING.md                     # Open-source contribution guide
├── LICENSE                             # CC BY-NC-SA 4.0 license & attribution notice
├── .gitignore
├── .env.example
├── styles/
│   └── makaut_reorganizer.sty          # Shared XeLaTeX book & module style package (v1.4)
├── templates/                          # Reusable starter skeletons for all future subjects
│   ├── TEMPLATE_Front_Matter.tex       # Front Cover (v1.0) + Edition Notice + Blueprint
│   ├── TEMPLATE_Back_Matter.tex        # 4-Pillar Ecosystem + Branded Back Cover
│   └── TEMPLATE_Module.tex             # Module M01..MNN skeleton with standard macros
├── scripts/
│   ├── compile_module.ps1              # Compile standalone module PDFs (+ Overfull check)
│   ├── build_book.ps1                  # Stitch Front Matter + Modules + Back Matter into Book PDF
│   ├── fetch_assets.py                 # Download Wikimedia Commons diagrams & update ATTRIBUTION.md
│   └── pdf_secure.py                   # PyMuPDF AES-256 permissions & branding engine
├── reference_organizers/               # Legacy third-party organizer PDFs (git-ignored; reference only)
└── 7th SEM/
    ├── 01. HS-HU701 - Principles of Management/
    │   ├── assets/
    │   │   ├── ATTRIBUTION.md
    │   │   ├── generate_diagrams.py
    │   │   └── module1/ ... module4/
    │   ├── front_back_page/
    │   ├── modules/
    │   └── Principles_of_Management_HS-HU701_ReOrganizer.pdf
    ├── 03. PE-EC701B - Satellite Communication/
    │   ├── assets/
    │   │   ├── ATTRIBUTION.md
    │   │   ├── generate_diagrams.py
    │   │   └── module1/ ... module6/
    │   ├── front_back_page/
    │   ├── modules/
    │   └── Satellite_Communication_PE-EC701B_ReOrganizer.pdf
    ├── 06. PE-EC702B - Digital Image and Video Processing/
    │   ├── assets/
    │   │   ├── ATTRIBUTION.md          # Source URLs & licenses for every packed asset
    │   │   ├── generate_diagrams.py    # 300-DPI Matplotlib technical diagram generator (M1-M8)
    │   │   └── module1/ ... module8/   # Packed PNG/PDF diagram assets per module
    │   ├── front_back_page/
    │   │   ├── PE-EC702B_Front_Matter.tex   # Front Cover, Edition Notice & Blueprint
    │   │   └── PE-EC702B_Back_Matter.tex    # 4-Pillar Study Ecosystem & Branded Back Cover
    │   ├── README.md                        # Per-subject guide, PYQ inventory & typo notes
    │   ├── modules/
    │   │   └── PE-EC702B_M01_<Slug>.tex / .pdf ... PE-EC702B_M08_<Slug>.tex / .pdf
    │   └── Digital_Image_and_Video_Processing_PE-EC702B_ReOrganizer.pdf
    └── 12. OE-EC704C - Entrepreneurship/
        ├── assets/
        │   ├── ATTRIBUTION.md
        │   ├── generate_diagrams.py
        │   └── module1/ ... module4/
        ├── front_back_page/
        ├── modules/
        ├── README.md
        └── Entrepreneurship_OE-EC704C_ReOrganizer.pdf
```

---

## Naming Conventions

- **Subject Folder:** `<NN>. <CODE> - <Subject Name>/` (e.g. `06. PE-EC702B - Digital Image and Video Processing/`)
- **Module File (Unchanged):** `<CODE>_M<NN>_<Module_Title_Slug>.tex` (zero-padded `M01`..`M08`)
- **Asset Subfolder:** `assets/module<N>/` with filenames `fig_m<N>_<short_slug>.png`
- **Book Wrapper (auto-generated):** `<CODE>_<Subject_Name>_ReOrganizer_Book.tex` (git-ignored; never hand-edit)
- **Final Subject Book Output (Name-First Rule):** `<Subject_Name>_<CODE>_ReOrganizer.pdf` (places subject name first for rapid scanning while keeping module filenames code-first)

---

## Build & Verification Rules

1. **Compile a single module:**
   ```powershell
   .\scripts\compile_module.ps1 -Module "7th SEM\06. PE-EC702B - Digital Image and Video Processing\modules\PE-EC702B_M01_Digital_Image_Fundamentals.tex"
   ```
2. **Build Preview / Full Subject Book:**
   ```powershell
   .\scripts\build_book.ps1 -Subject "PE-EC702B" -Preview   # Preview available modules + cover
   .\scripts\build_book.ps1 -Subject "PE-EC702B"            # Full Book
   ```
3. **Strict LaTeX, Cross-Reference & Visual Checks:**
   - **Zero `Overfull \hbox`** warnings in tables or body; zero `??` unresolved cross-references.
   - Never load `amssymb` (conflicts with `unicode-math`). Never use lowercase `\needspace` (always `\Needspace` to prevent orphaned whitespace gaps).
   - **Flow-First Ordering Rule:** Never place a tall unbreakable `\PackedFigure` or large `tabular` immediately after `\QuickIntro` (`Opening:`) when modular numbered steps or bullets exist below it; place modular steps/bullets first (or Step 1 first) and the supporting figure/summary matrix after, eliminating >2.5-inch float-push whitespace gaps.
   - **Smart Long-Table Splitting Policy (`longtable` vs. `tabular`):** Break $\ge 5$-row independent catalog/specification tables cleanly across pages using `longtable` (with `\endfirsthead`, repeated `\endhead`, `\ReOrgTableContNote{N}` in `\endfoot`, `\\*` 2-row widow/orphan guards on Row 1 and second-to-last row, and `makaut_reorganizer.sty`'s `\reorg@addtoprule` Adobe border fix) whenever an unbreakable table strands $> 180\text{ pt}$ whitespace. Never break compact $\le 4$-row comparison matrices, coupled 2-col *Pros vs. Cons* contrasts, `\multirow` tables, or Front/Back Matter Blueprint/Ecosystem tables.
   - **Adobe Row-Color & `\ModuleOpener` Tagging Rules:** Keep `\rowcolor{tintnavy}` strictly on Row 1 (never on inner or total rows) so borders never vanish under cell fills. Inside `\ModuleOpener` boxes only, highlight syllabus and exam-focus lead-ins using `\OpenerTag{Official MAKAUT Syllabus:}` (`booknavy` underline) and `\OpenerTag[bookteal]{Guaranteed Exam Focus:}` (`bookteal` underline).
   - Keep `ANSWER` as a unified open-flow banner (`\QuickIntro` / `\AnswerDivider`)—never enclose `Opening:` inside a closed 4-sided rectangle, never end `\SubPart` with trailing `\noindent` (use trailing `\strut\par\nopagebreak`), keep `\QuestionHeader` `after skip=7pt`, and keep `\AnswerDivider` `\nointerlineskip`-anchored (`~5.5pt` above and `~5.5pt` below).
   - Never add negative `\vspace{-...}` overrides immediately beneath `\section` / `\section*` headings (preserves symmetric `~7–10pt` rule clearance above and `~9pt` below across Page `ii` and Page `iii`).
   - Convert dense multi-path / multi-case coordinate traces into structured `0.75pt`-bordered comparison tables + `\FinalAnswer` rather than multi-line inline prose walls.
   - Use **`\QuestionOR`** to segregate consolidated `OR` question variants onto separate lines; `\ExamDrawable` and `\VisualRef` automatically center on a dedicated new line and enforce `\par\nopagebreak\nobreak` non-breaking glue with `figurecard` (`\PackedFigure`).
   - Audit Blueprint tables so every paper column sums cleanly to `112M` and module `\stars{1..5}` follow the deterministic average formula (`5★ >= 22M`, `4★ = 12–21.9M`, `3★ = 6–11.9M`, `2★ = 2–5.9M`, `1★ < 2M`), with verbatim Official MAKAUT Syllabus scope in `\ModuleOpener`.
   - All figure/question cross-references must use dynamic labels (`\FigRef`, `\QRef`, `\QuestionRef`, `\QLabel`, `\FigAnchor`) so `(p. N)` page numbers update automatically and live inline links render with `\ReOrgDashLink` dashed underlines—never hardcode page numbers or plain-text module pointers.
   - All table columns must use budgeted widths (`\tblavail`, `\wA..\wF`, `M{}` headers, `L{}`/`B{}`/`C{}` body cells).
   - Every image must live in `assets/module<N>/`, be visually inspected before use, and be logged in `assets/ATTRIBUTION.md`.
   - Flag any MAKAUT paper misprints/truncations honestly with `\PrintNote{...}`.
4. **Never replicate legacy organizers verbatim.** Legacy files in `reference_organizers/` are solely for understanding exam format; all answers, tables, and structure must be freshly written to modern book quality.
5. **For every new subject, start from `templates/`** (`TEMPLATE_Front_Matter.tex`, `TEMPLATE_Back_Matter.tex`, `TEMPLATE_Module.tex`) and follow the 7-Step Playbook in [ReOrganizer_Build_Guide.md](ReOrganizer_Build_Guide.md). Every complete Book PDF must include both the standardized **Front Cover** and **Branded Back Cover**.
