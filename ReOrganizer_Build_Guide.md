# ReOrganizer Build Guide — Authoritative Specification

> **Project:** ECE MAKAUT ReOrganizer (Reimagined Exam-Ready Question Bank Series)  
> **Author:** Biraj Sarkar (CGEC, B.Tech ECE 2023–27)  
> **Target Scope:** Rolling **Latest 5-Year Max** Post-Pandemic Window (currently **4 available years: 2022–23 to 2025–26** | **2027 Exam Edition — Version 1.0**)

---

## 1. Core Philosophy (How This Differs From Legacy Organizers)

Legacy university organizers suffer from outdated pre-2019 syllabi, cramped layouts, unformatted text walls, typos, and blurry diagrams. **ECE MAKAUT ReOrganizer** fixes every defect with a **structured, book-grade pedagogical architecture**:

1. **Question Card & Color-Coded Badges (`\QuestionHeader`, `\VSAItem`):** Exact verbatim MAKAUT question(s) with distinct **Question ID** (burgundy/navy), **Year tag** (teal pill), and **Marks** pill. Recurring questions are consolidated with all years shown.
2. **Unified Open-Flow `ANSWER` Visual Segregation & Spacing Symmetry (`\QuickIntro`, `\AnswerDivider`, `\SubPart`):**
   - An explicit **`[ANSWER] ─────`** pill + vertically centered horizontal rule (`\leaders\vrule height 3.1pt depth -2.45pt`) visually separates Question Prompts and Print Notes from the **entire** solution block.
   - To eliminate inflated gaps caused by global `\parskip = 4.5pt`, `\SubPart` ends with `\strut\par\nopagebreak` (no trailing `\noindent`, uniform descender baseline across all letters), `\QuestionHeader` uses `after skip=7pt`, `\AnswerDivider` uses `\nointerlineskip\vskip-\parskip\vskip 3.0pt` above and `\vskip-\parskip\vskip 4.5pt\nobreak` below (producing an exact **`~5.48pt` top / `~5.48pt` bottom** gap around `[ANSWER] ───`), and whenever `\AnswerDivider` precedes a matrix/table without `\QuickIntro`, place `\Needspace{3.5cm}` **before** `\AnswerDivider` and use `{\centering ... \par}` (never `\begin{center}`, which injects breakable `trivlist` glue) so `[ANSWER]` never orphans at a page bottom.
   - When `Opening:` is used (`\QuickIntro`), it sits directly beneath `\AnswerDivider` as an open-bottom/open-right **left-accented strip (`borderline west` + `tintteal` wash)** so `Opening:` flows naturally into the structured body (`after=\par\vspace{2pt}`).
3. **Question-Dependent List Lead-In (Signposting Stem) & Structured Core:** Whenever a question asks for properties, types, factors, stages, or steps, write a short natural 1-line transitional lead-in stem (e.g., *"Its core properties are:"*) between `Opening:` and the bullets/list—never drop abrupt bullets out of nowhere. Keep pure step-by-step numericals direct (`Step 1:`, `Step 2:`). Never compress multi-branch coordinate/graph/path traces into dense inline prose walls or wrap text in backticks (`\texttt{...}` only if needed); convert multi-case path/state evaluations into a compact `0.75pt`-bordered comparison table + crisp bullets + `\FinalAnswer`. Pair derivations with stacked top-to-bottom algebra ($\le 2$ equals per line).
4. **Two-Tier Verified Diagrams (`\PackedFigure` + `\ExamDrawable` / `\VisualRef`):**
   - **`[EXAM-DRAWABLE (Draw in Exam)]`:** Minimal, clean schematic diagrams centered on a dedicated new line below the caption (`\ExamDrawable`), designed so a student can draw them accurately with a pen in 2–3 minutes in the exam hall. Never clutter exam-drawable diagrams with excessive clinical/3D detail.
   - **`[VISUAL REFERENCE ONLY (For Understanding)]`:** Richer perceptual illusions, real filter outputs, or reference matrices centered on a dedicated new line (`\VisualRef`) and used strictly for conceptual intuition.
5. **Memory Hooks, Audit-Backed Star Formula & Print Alerts (`\ExaminerTip`, `\stars{N}`, `\PrintNote`):**
   - **Transparent Star Formula (No Arbitrary Stars):** Module star counts (`1–5`) MUST be calculated deterministically from each module's multi-year offered-marks average (`5★ Critical >= 22M`, `4★ High = 12–21.9M`, `3★ Medium = 6–11.9M`, `2★ Selective = 2–5.9M`, `1★ Rare < 2M`), with every paper year column summing cleanly to `112M` in the Blueprint (`Total` row) and exact verbatim `Official MAKAUT Syllabus` wording cited inside every `\ModuleOpener`.
   - Include mnemonics, common exam traps, and `\PrintNote` alerts whenever an official MAKAUT paper contained a typo or truncation.
6. **Rule-Based Dynamic Page Cross-References (`\FigRef`, `\QRef`, `\QuestionRef`):** Never hardcode page numbers or relative hints like *"see above/below"*. Every figure is auto-anchored by `\PackedFigure` (or `\FigAnchor{Fig. X.Y}` inside custom `figurecard` blocks) and cited via `\FigRef[sub]{Fig. X.Y}` $\to$ `Fig. X.Y (p. N)`. Every reused question or sub-part is anchored via `\QLabel{q:id}` (or `\SubPart[q:id]{...}`) and cited via inline `\QRef{q:id}{Q.X}` or Case-C3 pill `\QuestionRef{q:id}{Q.X}`. All three macros use `etoolbox`'s `\ifcsdef` so standalone module PDFs safely fall back to `(Book Edition)` for cross-module targets without printing `(p. ??)`, while stitched Book PDFs dynamically resolve exact `(p. N)` page numbers.
7. **Cover Page Versioning Standard:** Every cover page must show both the target exam edition (e.g., `2027 EXAM EDITION`) and release version (`VERSION 1.0`).

---

## 2. Rule-Based Typography, Fonts & Color System (`styles/makaut_reorganizer.sty`)

- **Compiler:** **XeLaTeX only** (never pdfLaTeX or LuaLaTeX).
- **Open-Source Fonts (SIL OFL):**
  - **Body Serif:** `Libertinus Serif`
  - **Headings / Badges / Table Headers Sans:** `IBM Plex Sans`
  - **Monospace / Code / Bitstrings:** `IBM Plex Mono` (scaled `0.86`)
  - **Mathematics:** `Libertinus Math`
- **Bottom-Up Typographic Scale (Body = 11pt Fixed):**
  - **Body Text (`\normalsize`):** `11pt` Libertinus Serif (`\setstretch{1.22}`, `baselineskip ≈ 13.4pt`)
  - **Level 3 / Sub-Part (`\subsubsection`, `\SubPart`):** `12pt` (`Body + 1pt`, `baselineskip = 15.5pt`) IBM Plex Sans Bold
  - **Level 2 / Part Banner (`\subsection`, `\PartHeader`):** `13.5pt` (`Body + 2.5pt`, `baselineskip = 17pt`) IBM Plex Sans Bold
  - **Level 1 / Section (`\section`):** `15pt` (`Body + 4pt`, `baselineskip = 19pt`) IBM Plex Sans Bold
  - **Module Opener Title (`\ModuleOpener`):** `18pt` (`Level 1 + 3pt`, `baselineskip = 22pt`) IBM Plex Sans Bold
  - **Standalone Module Subject Title (`\StandaloneModuleHeader`):** `20pt` (`baselineskip = 25pt`) IBM Plex Sans Bold, with `10pt` burgundy series pill (`+10pt` gap), `11pt` teal metadata strip (`+8pt` gap above / `+5pt` below), and `10pt` credit line (`+6pt` gap to divider rule)
  - **Book Cover Title:** `28pt` (`baselineskip = 34pt`) IBM Plex Sans Bold
  - **Secondary Metadata / Anchors / Captions (`\small` / `\footnotesize`):** `10pt` / `9pt` (never shrink table body cells below `11pt`)
- **Page Geometry & Header/Footer Rules (`makaut_reorganizer.sty v1.4`):**
  - Margins: `a4paper`, `left=0.75in`, `right=0.75in`, `top=0.85in`, `bottom=0.82in`.
  - Vertical Header/Footer Clearance: `headheight=24pt`, `headsep=25pt` (`~24.9pt` / `8.8mm` clear gap from top `hrule` to the tightest first body line; `~10.8pt` from header text to top `hrule`), and `footskip=30pt` (`~9.6–16.5pt` minimum clear gap from last body line to bottom `hrule` on full pages; `~5.3pt` from bottom `hrule` to footer text).
  - Answer Banner Spacing Symmetry: `\QuestionHeader` uses `after skip=7pt`, `\SubPart` ends with `\strut\par\nopagebreak`, and `\AnswerDivider` uses `\nointerlineskip\vskip-\parskip\vskip 3.0pt` (top) and `\vskip-\parskip\vskip 4.5pt` (bottom) so `[ANSWER] ───` keeps a measured **`5.48pt` top / `5.48pt` bottom** gap under `\QuestionHeader` (`~6.1pt` from `\SubPart` descender) into `Opening:` / tables.
  - Running Header & Footer Rules: Both top running header and bottom running footer carry a crisp `0.55pt` horizontal rule in `tableborder` (`RGB(92, 106, 126)`).
  - Section Heading Underline Gap: `\titleformat{\section}` uses vertical-mode `\vspace{3pt}\titlerule[0.9pt]` (`\titlespacing*{\section}{0pt}{14pt}{6pt}`) and `\cftaftertoctitle` uses `\par\vspace{3pt}\nointerlineskip\hrule height 0.9pt` (`7.24pt` descender / `10.37pt` baseline clearance above the rule, `9.01–9.06pt` below). Never insert negative `\vspace{-...}` directly beneath `\section` / `\section*` headings (such as `About This Edition`)—that collapses the bottom clearance and makes Page `ii` inconsistent with Page `iii`.
- **Palette (Print & Screen High-Contrast):**
  - `booknavy` `RGB(20, 44, 84)` — Primary structural headers, module banners, definition frames
  - `bookburgundy` `RGB(165, 28, 48)` — Marks pills, question IDs, final answer boxes, print traps
  - `bookteal` `RGB(13, 110, 122)` — Subsections, year badges, `Exam Opening` accent, formula boxes
  - `bookochre` `RGB(175, 105, 10)` — Memory hooks, examiner tips, 5-star ratings
  - `tableborder` `RGB(92, 106, 126)` — Darker `0.75pt` table grids & `0.55pt` header/footer separation rules
  - `bookcharcoal` `RGB(32, 34, 42)` — Body ink

---

## 3. Mathematical Calculation Rule (Top-to-Bottom vs. Left-to-Right Balance)

- **Maximum 2 `=` Signs Per Line:** Never chain 3 or more equals signs horizontally on a single line (e.g., `a = b = c = d` is **prohibited**).
- **When Left-to-Right (1 Line) Is Good:** Simple 1-step definitions or direct variable substitutions with $\le 2$ equals signs (e.g., $L = 2^8 = 256$).
- **When Top-to-Bottom (`align*`) Is Mandatory:** Any calculation with $\ge 3$ steps, algebraic simplification, integration, or unit conversion must step **downward** in `align*` (`&= ...`), keeping each line clean and easy to copy in the exam hall without turning trivial single-line facts into bloated multi-line lists.

---

## 4. Folder & Naming Rules (Generalized Root + Semester-Wise Structure)

- **Root (`styles/`, `scripts/`, `templates/`, root docs & cover template):** Contains **only generalized, subject-agnostic** guides (`AGENTS.md`, `ReOrganizer_Build_Guide.md`), XeLaTeX styles (`styles/makaut_reorganizer.sty`), build/asset/security scripts (`scripts/`), reusable starter templates (`templates/`), and the standalone compilable root cover preview (`ReOrganizer_Front_Back_Cover_Template.tex` / `.pdf`).
- **Semester & Subject Folders (Per-Subject Personalized):** Organized strictly semester-wise (`<SEM>/<NN>. <CODE> - <Subject Name>/`):

```
<SEM>/
└── <NN>. <CODE> - <Subject Name>/
    ├── README.md                       # Per-subject guide, PYQ inventory & typo notes
    ├── assets/
    │   ├── ATTRIBUTION.md              # Source URLs, licenses, authors for every asset
    │   ├── generate_diagrams.py        # Subject-specific 300-DPI Matplotlib diagram script
    │   ├── common/                     # Subject-wide cover/shared graphics
    │   └── module<N>/                  # Packed PNG/PDF figures (`fig_m<N>_<slug>.png`)
    ├── front_back_page/
    │   ├── <CODE>_Front_Matter.tex     # Personalized Front Cover (v1.0), Edition Notice, Blueprint
    │   └── <CODE>_Back_Matter.tex      # Personalized 4-Pillar Study Ecosystem & Branded Back Cover
    ├── modules/
    │   └── <CODE>_M<NN>_<Slug>.tex     # Self-contained standalone module (.tex + .pdf)
    └── <Subject_Name>_<CODE>_ReOrganizer.pdf  # Final Complete Question Bank Book (Name-First)
```

### Naming Standards
- Final Subject Book PDF (Name-First Rule): `<Subject_Name>_<CODE>_ReOrganizer.pdf` (e.g., `Digital_Image_and_Video_Processing_PE-EC702B_ReOrganizer.pdf`).
- Module files (unchanged): zero-padded `M01`..`M08`, e.g., `PE-EC702B_M01_Digital_Image_Fundamentals.tex`.
- Asset files: `fig_m<N>_<short_slug>.png`, e.g., `fig_m1_human_eye.png`.
- Never commit `*_ReOrganizer_Book.tex`, `.aux/.log/.toc/.out`, `.env`, `*.local.md`, or `reference_organizers/`.

---

## 5. Table & Figure Rules

1. **Zero `Overfull \hbox`:** Always compute `\tblavail` explicitly for $N$ columns:
   `\setlength{\tblavail}{\dimexpr\linewidth - 2N\tabcolsep - (N+1)\arrayrulewidth\relax}`
2. Put `%` at the end of every `\setlength` line before `\noindent\begin{tabular}{...}` so no stray space token widens the line.
3. Use `\rowcolor{tintnavy}` **strictly on Row 1 (the header row)**, `M{\wA}` for centered bold sans-serif headers, `B{\wA}` for bold label columns, and `L{}` / `C{}` for body cells. Never apply `\rowcolor` to inner or bottom (`Total`) rows—instead use `\hline\hline` + bold `booknavy` text so `colortbl` cell fills never obscure horizontal borders in Adobe Acrobat. Table grid lines use `tableborder` at `0.75pt`, and `makaut_reorganizer.sty` automatically redraws the top and vertical header rules after cell fills.
4. **Two-Tier Asset & Clickable Cross-Reference Verification Rule:** Every downloaded or generated figure in `assets/module<N>/` must be visually inspected before inclusion, tagged as `\ExamDrawable` (clean, pen-sketchable for exam marks) or `\VisualRef` (conceptual/photo intuition), and documented in `assets/ATTRIBUTION.md`. Every figure is automatically anchor-labeled inside `\PackedFigure` (use `\FigAnchor{Fig. X.Y}` inside manual `figurecard` blocks) so all figure citations use `\FigRef[sub]{Fig. X.Y}`. Both **`\FigRef`** (Teal) and **`\QRef`** (Oxford Navy) automatically render via `\ReOrgDashLink` with a descender-safe (`-0.29em`, `\smash`), line-wrappable dashed underline whenever the target exists in the PDF (keeping outer parentheses/periods un-underlined and omitting dashes on unlinked `(Book Edition)` standalone fallbacks); never write hardcoded `Module X Q.Y` cross-references in prose.
5. **Orphan & Whitespace-Gap Prevention (`\Needspace` + Flow-First Ordering Rule):**
   - Never use lowercase `\needspace{...}` in `.sty` or `.tex` files—it injects `\penalty -100`, which overrides `\nopagebreak` and tempts TeX to abandon 2–4 inches of empty bottom space below `\QuestionHeader`. Always use uppercase **`\Needspace{...}`** (`7.0cm` before `\QuestionHeader`, `3.8cm` before `\SubPart`, `2.6cm` before `\VSAItem`) so headers stay glued to `ANSWER` while modular items flow cleanly. `\ExamDrawable`, `\VisualRef`, and `figurecard` enforce `\par\nopagebreak\nobreak` non-breaking glue so a diagram classification pill never detaches onto the preceding page while its figure jumps ahead.
   - **Flow-First Block Ordering (Modular Text Before Tall Unbreakable Floats/Tables):** Never place a tall unbreakable `\PackedFigure` or large multi-row `tabular` immediately beneath `\QuickIntro` (`Opening:`) when modular numbered steps, bullets, or parameter setups exist below it. Always sequence **`Opening:` $\to$ Lead-In + Modular Steps / Bullets (or Step 1) $\to$ `\PackedFigure` / Summary Matrix**. Otherwise, if the tall figure/table cannot fit in the remaining bottom 2–4 inches of the page, TeX pushes it *and* all subsequent steps onto the next page, leaving large blank whitespace gaps. On compact comparison tables placed under partial-page openings or figures, prefer `\renewcommand{\arraystretch}{1.15}` locally when needed so rows pack without stranding empty half-pages.
   - Check that every `\ModuleOpener` box highlights **`\OpenerTag{Official MAKAUT Syllabus:}`** (Oxford Navy underline) and **`\OpenerTag[bookteal]{Guaranteed Exam Focus:}`** (Teal underline)—strictly reserved for `\ModuleOpener` information boxes and never used inside Q\&A bodies.
6. **Smart Long-Table Splitting Policy (`longtable` vs. Unbreakable `tabular`):**
   - **When TO Break (`longtable` with Adobe-proof top border + repeated `\endhead`):** Apply `longtable` whenever an **independent multi-row catalog or specification table ($\ge 5$ rows**, e.g., L/S/C/X/Ku/Ka Frequency Bands, 6–8 image formats, instruction/pin tables) sits near a page boundary and keeping it unbreakable would strand `> 2.5 in (180 pt)` of blank whitespace. Always:
     - Define both `\endfirsthead` and `\endhead` (`Column (cont.)` header with `\rowcolor{tintnavy}`—`makaut_reorganizer.sty` automatically redraws the `0.75pt` top border after shading via `\reorg@addtoprule`);
     - Use `\hline\ReOrgTableContNote{N}` inside `\endfoot` (adds closing `\hline` + right-aligned `(Continued on next page ->)` cue) and bare `\hline` inside `\endlastfoot`;
     - Guard against 1-row widow/orphan fragments by ending Row 1 and the second-to-last row with `\\*` (`\nobreak` keeps $\ge 2$ rows together on both pages).
   - **When NOT to Break (Keep Unbreakable `tabular`):** Never split (a) compact **2–4 row matrices** (e.g., *Active vs. Passive*, *FDMA vs. TDMA vs. CDMA*, *GEO vs. Geosynchronous*), (b) tightly paired **2-column Advantages vs. Disadvantages contrasts**, (c) tables containing `\multirow` spans, or (d) single-page Front/Back Matter structural tables (*Paper Pattern*, *Weightage Blueprint*, *Study Ecosystem*). Breaking short comparisons or coupled pairs destroys side-by-side recall.

---

## 6. Build & Security Workflow

```powershell
# 1. Compile one module standalone
.\scripts\compile_module.ps1 -Module "7th SEM\06. PE-EC702B - Digital Image and Video Processing\modules\PE-EC702B_M01_Digital_Image_Fundamentals.tex"

# 2. Build Book Preview (Cover + Front Matter + completed modules)
.\scripts\build_book.ps1 -Subject "PE-EC702B" -Preview

# 3. Build Complete Subject Book (all modules + back matter)
.\scripts\build_book.ps1 -Subject "PE-EC702B"

# 4. Verify AES-256 permissions & academic metadata (when .env is configured)
python .\scripts\pdf_secure.py --check
```

---

## 7. Adding a New Subject (7-Step Rule-Based Playbook)

To scale consistently across all semesters and subjects without breaking style or build automation:

1. **Create Semester & Subject Folder:** `<SEM>/<NN>. <CODE> - <Subject Name>/` with `assets/`, `front_back_page/`, and `modules/` subfolders, plus a per-subject `README.md`. (Scripts auto-discover any folder matching `<NN>. <CODE> - <Subject Name>`.)
2. **Audit PYQs & Rolling 5-Year Weightage First:** Use a **rolling window of at most the latest 5 academic years** (minimum = whatever post-pandemic papers are verified and available; e.g., currently **4 years: 2022–23 to 2025–26**, sliding to **2023–24 to 2027–28** as newer papers arrive). Compile a module-wise marks matrix + out-of-5 star ratings.
3. **Copy Starter Skeletons from `templates/`:**
   - `templates/TEMPLATE_Front_Matter.tex` $\to$ `front_back_page/<CODE>_Front_Matter.tex`
   - `templates/TEMPLATE_Back_Matter.tex` $\to$ `front_back_page/<CODE>_Back_Matter.tex`
   - `templates/TEMPLATE_Module.tex` $\to$ `modules/<CODE>_M01_<Slug>.tex` .. `M<NN>` (tag reserves cleanly as `MAKAUT Syllabus Core` — never imply official endorsement).
4. **Stage Two-Tier Diagrams Under `assets/module<N>/`:** Generate clean `300 DPI` schematics (`[Exam-Drawable]`) via Python/Matplotlib or fetch open-license Wikimedia figures (`[Visual Reference]`) via `scripts/fetch_assets.py`. Inspect every image visually and log it in `assets/ATTRIBUTION.md`.
5. **Follow Strict Pedagogical Answer Flow:**
   - `\QuestionHeader` (verbatim + typo check via `\PrintNote`) $\to$ `[ANSWER] ───` + open-bottom `Opening:` (`\QuickIntro` or `\AnswerDivider`) $\to$ question-dependent **Lead-In Stem** $\to$ bullets / `0.75pt` tables / stacked `align*` ($\le 2$ equals/line) $\to$ dynamic refs (`\FigRef`, `\QRef`, `\QuestionRef`) $\to$ `\FinalAnswer` $\to$ `\ExaminerTip`.
6. **Build & Verify Module-by-Module:** Run `compile_module.ps1 -Subject "<CODE>"` and `build_book.ps1 -Subject "<CODE>"`; confirm **0 `Overfull \hbox`**, **0 `Missing character`**, zero `??` unresolved refs, zero unnatural >2.5-inch page gaps, and visually verify Cover, Blueprint, sample answers, and Back Cover PNGs.
7. **Update Subject Tracker:** Add the completed subject row to [README.md](README.md).

---

## 8. Question Consolidation & Multi-Year Overlap Rules (`C1–C6`)

Never merge arbitrarily and never copy-paste full 15-line answers verbatim across years. Classify every overlap deterministically:

| Rule ID | Condition | Card Format | Answer Format |
|---|---|---|---|
| **C1: Exact Repeat (`90–100%`)** | Same standalone `1M` or `5M` question across multiple years | **1 card**, all Year tags listed, variants separated on **new lines** using **`\QuestionOR`** (`1.4em`-indented `[OR]` badge, no horizontal rule, never inline `/`) | **1 complete master answer** |
| **C2: Partial Overlap (`~70%`)** | Two standalone questions share core concept, but one asks an extra sub-part (`+30%`) | **1 card**, both Year tags + marks range (e.g., `5M / 7M`) separated on **new lines** via **`\QuestionOR`** | **1 Modular Superset Answer:** `[Core — Common]` + clearly labeled `[Extra Requirement for <Year>]` |
| **C3: 15M Multi-Part `(a)(b)(c)` Sub-Part Match** | A sub-part of one 15M bundle matches a sub-part of another 15M bundle or standalone `5M` | **Keep BOTH 15M question cards verbatim intact** (never merge outer 15M cards) | Place **full superset answer ONCE** at the primary/highest-marks slot; at the matching sub-part, keep a 1–2 line **`Opening:`** + clickable `\QuestionRef{label}{Q.X}` pill (+ delta only if extra) |
| **C4: Theory vs. Numerical Trap** | Same topic, but one asks theory and the other gives a concrete matrix/dataset | **Keep SEPARATE** | Full theory answer vs. step-by-step numerical |
| **C5: Depth Scaling (`2M/4M` vs. `7M/8M`)** | Same topic asked briefly (`2–4M`) vs. full derivation (`7–8M`) | Keep separate if in different bundles | Put full derivation in higher-marks slot; keep concise summary + `\QuestionRef` in brief slot |
| **C6: MAKAUT Paper Misprints / Broken Grids** | Official paper has typos (`"HUV"/"HIS"`, illegal digit `8`, truncated matrix) | Quote question **verbatim** | Insert red `\PrintNote{...}` above `ANSWER` explaining the typo + standard textbook solution |
