# Contributing to ECE MAKAUT ReOrganizer

Thank you for helping improve **ECE MAKAUT ReOrganizer** for MAKAUT B.Tech ECE students!

## Ways to Contribute
1. **Report Paper Typos or Errata:** If a university paper in the active rolling window (at most the latest 5 available years) has a misprint, wrong unit, or broken matrix not yet flagged with `\PrintNote{...}`, open an issue with the paper year, question number, and screenshot/reference.
2. **Improve Exam-Drawable Diagrams:** If a complex schematic can be made cleaner or easier for a student to draw in 2–3 minutes during an exam, update the subject's `assets/generate_diagrams.py` (300 DPI) and log attribution in `assets/ATTRIBUTION.md`.
3. **Add a New Subject Book:**
   - Copy starter skeletons from `templates/` (`TEMPLATE_Front_Matter.tex`, `TEMPLATE_Back_Matter.tex`, `TEMPLATE_Module.tex`).
   - Follow every rule in [ReOrganizer_Build_Guide.md](ReOrganizer_Build_Guide.md) and [AGENTS.md](AGENTS.md) (including Flow-First ordering, `longtable` rules for $\ge 5$-row catalog tables, `\OpenerTag` underlines in `\ModuleOpener`, and live `\QRef`/`\FigRef` dashed links).
   - Verify **zero `Overfull \hbox`**, **zero `Missing character`**, **zero `??`** unresolved cross-references, and **zero `(Book Edition)`** fallbacks after compiling standalone modules (`.\scripts\compile_module.ps1`) and the full book (`.\scripts\build_book.ps1`).
   - Verify PDF encryption & metadata compliance with `python scripts\pdf_secure.py --check` (`0 needing update`), and **never** commit `.env` or secrets.
4. **Never Upload Commercial or Copyrighted Organizers:** Reference PDFs belong only in local git-ignored `reference_organizers/`. All published answers, tables, and diagrams must be original or properly attributed open-license material (`CC BY-NC-SA 4.0`).
