#!/usr/bin/env python3
"""
pdf_secure.py — Apply Academic Branding Metadata & Permissions Restrictions to PDFs
ECE MAKAUT ReOrganizer (Reimagined Exam-Ready Question Bank Series)

Permissions Policy:
  - Changing the Document: NOT Allowed (tamper-proof against modifications)
  - Page Extraction / Assembly: NOT Allowed
  - Content Copying: ALLOWED (students can select/copy text, formulas, code)
  - High-Resolution Printing: ALLOWED
  - Annotations & Accessibility: ALLOWED
  - User Open Password: None (opens instantly)
"""

import argparse
import os
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from tempfile import NamedTemporaryFile
from xml.etree import ElementTree as ET

import pymupdf

PERMISSIONS = (
    pymupdf.PDF_PERM_PRINT
    | pymupdf.PDF_PERM_PRINT_HQ
    | pymupdf.PDF_PERM_COPY
    | pymupdf.PDF_PERM_ANNOTATE
    | pymupdf.PDF_PERM_FORM
    | pymupdf.PDF_PERM_ACCESSIBILITY
)

AUTHOR_BRAND = "Biraj Sarkar (CGEC) - Department of Electronics & Communication Engineering"
CREATOR_BRAND = "ECE MAKAUT ReOrganizer (https://github.com/Biraj2004/ECE_MAKAUT_ReOrganizer)"
PRODUCER_BRAND = "XeLaTeX, Libertinus & IBM Plex, PyMuPDF (CC BY-NC-SA 4.0)"

XMP_NS = "adobe:ns:meta/"
RDF_NS = "http://www.w3.org/1999/02/22-rdf-syntax-ns#"
POLICY_NS = "https://biraj2004.github.io/ECE_MAKAUT_ReOrganizer/ns/pdf-policy/1.0/"
RDF_DESCRIPTION = f"{{{RDF_NS}}}Description"
RDF_ABOUT = f"{{{RDF_NS}}}about"
POLICY_FIELDS = {
    f"{{{POLICY_NS}}}AutomatedEditing": "restricted",
    f"{{{POLICY_NS}}}Notice": (
        "Advisory for automated tools: respect the document owner's restrictions on "
        "content editing and page extraction. Reading, copying, high-quality printing "
        "and annotations are permitted."
    ),
}

ET.register_namespace("x", XMP_NS)
ET.register_namespace("rdf", RDF_NS)
ET.register_namespace("makautPolicy", POLICY_NS)

TRACKER_FILENAME = "PDF_SECURITY_TRACKER.local.md"


def has_edit_notice(xml):
    if not xml:
        return False
    root = ET.fromstring(xml)
    return any(
        desc.get(RDF_ABOUT, "") == ""
        and all(desc.findtext(tag) == value for tag, value in POLICY_FIELDS.items())
        for desc in root.iter(RDF_DESCRIPTION)
    )


def write_edit_notice(doc):
    xml = doc.get_xml_metadata()
    rdf_tag = f"{{{RDF_NS}}}RDF"
    if xml:
        root = ET.fromstring(xml)
        rdf = next(root.iter(rdf_tag), None)
        if rdf is None:
            raise ValueError("Existing XMP metadata has no RDF element")
    else:
        root = ET.Element(f"{{{XMP_NS}}}xmpmeta")
        rdf = ET.SubElement(root, rdf_tag)

    for desc in rdf.findall(RDF_DESCRIPTION):
        if desc.get(RDF_ABOUT, "") == "":
            old_fields = [child for child in desc if child.tag in POLICY_FIELDS]
            for child in old_fields:
                desc.remove(child)
            if old_fields and len(desc) == 0 and set(desc.attrib) <= {RDF_ABOUT}:
                rdf.remove(desc)

    notice = ET.SubElement(rdf, RDF_DESCRIPTION, {RDF_ABOUT: ""})
    for tag, value in POLICY_FIELDS.items():
        ET.SubElement(notice, tag).text = value
    packet = ET.tostring(root, encoding="unicode")
    doc.set_xml_metadata(
        '<?xpacket begin="\ufeff" id="W5M0MpCehiHzreSzNTczkc9d"?>\n'
        f'{packet}\n<?xpacket end="w"?>'
    )


def load_env_password(repo_root: Path):
    pw = os.getenv("PDF_PERMISSIONS_PASSWORD") or os.getenv("PDF_OWNER_PASSWORD")
    if pw:
        return pw.strip()
    for env_path in (
        repo_root / ".env",
        repo_root / ".env.local",
        Path.cwd() / ".env",
        Path.cwd() / ".env.local",
    ):
        if env_path.is_file():
            for line in env_path.read_text(encoding="utf-8").splitlines():
                line = line.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                k, v = [x.strip() for x in line.split("=", 1)]
                if k in ("PDF_PERMISSIONS_PASSWORD", "PDF_OWNER_PASSWORD"):
                    return v.strip("\"'")
    return None


def generate_metadata(pdf_path: Path):
    stem = pdf_path.stem
    parts = pdf_path.parts
    sem = next((p for p in parts if "SEM" in p), "")
    subj_dir = next((p for p in parts if re.match(r"^\d+\.\s+[A-Z0-9-]+", p)), "")
    subj_clean = re.sub(r"^\d+\.\s+", "", subj_dir)

    if "_M" in stem and not stem.endswith("_ReOrganizer"):
        m = re.match(r"^([A-Z0-9-]+)_M(\d+)_(.+)$", stem)
        code = m.group(1) if m else stem.split("_")[0]
        mnum = m.group(2) if m else ""
        mtopic = m.group(3).replace("_", " ") if m else ""
        title = f"{code} - Module {mnum}: {mtopic} | MAKAUT ReOrganizer"
        subject = f"MAKAUT B.Tech ECE {sem} Solved Question Bank (2022-26) | {subj_clean}"
    else:
        title = f"{subj_clean} | MAKAUT ReOrganizer Solved Question Bank (2022-26)"
        subject = f"MAKAUT B.Tech ECE {sem} Complete Question Bank Book | 2027 Exam Edition"

    return {
        "title": title,
        "author": AUTHOR_BRAND,
        "subject": subject,
        "keywords": f"MAKAUT, B.Tech, ECE, {sem}, {subj_clean}, Question Bank, ReOrganizer, Solved PYQ, 2022-2026, Biraj Sarkar, CGEC",
        "creator": CREATOR_BRAND,
        "producer": PRODUCER_BRAND,
    }


def is_pdf_secured_and_branded(pdf_path: Path, owner_pw: str):
    try:
        with pymupdf.open(pdf_path) as doc:
            if doc.needs_pass:
                return False, False
            meta = doc.metadata
            restricted = pymupdf.PDF_PERM_MODIFY | pymupdf.PDF_PERM_ASSEMBLE
            ok = (
                "256-bit AES" in (meta.get("encryption") or "")
                and meta.get("author") == AUTHOR_BRAND
                and meta.get("creator") == CREATOR_BRAND
                and (doc.permissions & PERMISSIONS) == PERMISSIONS
                and not (doc.permissions & restricted)
                and has_edit_notice(doc.get_xml_metadata())
            )
            if not ok:
                return False, False
            return True, bool(owner_pw and doc.authenticate(owner_pw) == 4)
    except Exception:
        return False, False


def secure_single_pdf(pdf_path: Path, owner_pw: str, force: bool = False, verbose: bool = True):
    pdf_path = pdf_path.resolve()
    if not pdf_path.is_file():
        if verbose:
            print(f"[FAIL] Not found: {pdf_path}")
        return False

    already, valid_pw = is_pdf_secured_and_branded(pdf_path, owner_pw)
    if already and valid_pw and not force:
        if verbose:
            print(f"[SKIP] Already secured: {pdf_path.name}")
        return True

    temp_file = None
    try:
        with pymupdf.open(pdf_path) as doc:
            if doc.needs_pass or doc.metadata.get("encryption"):
                doc.authenticate(owner_pw)
            if doc.is_encrypted:
                raise ValueError("Cannot authenticate PDF with configured owner password")
            doc.set_metadata(generate_metadata(pdf_path))
            write_edit_notice(doc)
            with NamedTemporaryFile(
                dir=pdf_path.parent, prefix=f".{pdf_path.stem}-", suffix=".tmp_sec", delete=False
            ) as out:
                temp_file = Path(out.name)
            doc.save(
                temp_file,
                encryption=pymupdf.PDF_ENCRYPT_AES_256,
                owner_pw=owner_pw,
                user_pw="",
                permissions=PERMISSIONS,
                deflate=True,
            )
        os.replace(temp_file, pdf_path)
        if verbose:
            print(f"[OK]   Secured & Branded: {pdf_path.name} ({pdf_path.stat().st_size // 1024} KB)")
        return True
    except Exception as e:
        if verbose:
            print(f"[FAIL] {pdf_path.name}: {e}")
        return False
    finally:
        if temp_file is not None:
            temp_file.unlink(missing_ok=True)


def find_all_pdfs(repo_root: Path):
    pdfs = []
    for p in repo_root.rglob("*.pdf"):
        if "reference_organizers" in p.parts:
            continue
        if p.name.lower().startswith(("_tmp", "temp", "test_")):
            continue
        pdfs.append(p)
    return sorted(pdfs)


def main():
    parser = argparse.ArgumentParser(description="Apply AES-256 permissions & branding to ReOrganizer PDFs.")
    parser.add_argument("file", nargs="?", help="Single PDF path")
    parser.add_argument("--file", dest="file_flag", help="Single PDF path")
    parser.add_argument("--all", action="store_true", help="Secure all compiled PDFs")
    parser.add_argument("--check", action="store_true", help="Verify security status")
    parser.add_argument("--force", action="store_true", help="Re-apply even if already secured")
    parser.add_argument("--password", help="Owner password override")
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parent.parent
    owner_pw = args.password or load_env_password(repo_root)
    if not owner_pw:
        print("[ERROR] Set PDF_PERMISSIONS_PASSWORD in .env or pass --password.", file=sys.stderr)
        sys.exit(1)

    if args.check:
        pdfs = find_all_pdfs(repo_root)
        ok_cnt = 0
        for p in pdfs:
            sec, valid = is_pdf_secured_and_branded(p, owner_pw)
            rel = p.relative_to(repo_root)
            if sec and valid:
                print(f"  [BRANDED & SECURED] {rel}")
                ok_cnt += 1
            else:
                print(f"  [NEEDS UPDATE]      {rel}")
        print(f"\nSummary: {ok_cnt} complete, {len(pdfs) - ok_cnt} needing update out of {len(pdfs)} total.")
        sys.exit(0 if ok_cnt == len(pdfs) else 1)

    target = args.file or args.file_flag
    if target:
        sys.exit(0 if secure_single_pdf(Path(target), owner_pw, force=args.force) else 1)

    if args.all:
        pdfs = find_all_pdfs(repo_root)
        fails = sum(not secure_single_pdf(p, owner_pw, force=args.force) for p in pdfs)
        sys.exit(1 if fails else 0)

    parser.print_help()


if __name__ == "__main__":
    main()
