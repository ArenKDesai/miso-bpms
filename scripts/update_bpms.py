#!/usr/bin/env python3
"""Download the newest MISO Business Practices Manuals (BPMs) and convert them to Markdown.

MISO publishes each BPM as a ZIP on
https://www.misoenergy.org/legal/rules-manuals-and-agreements/business-practice-manuals/
Each ZIP bundles the current revision *and* the previous one, in CLEAN and REDLINES
form, plus any companion documents (e.g. the MS-OP settlement calculation guides
inside BPM-005). This script keeps only the newest CLEAN revision of every document,
stores the PDF, and writes an LLM-friendly Markdown conversion next to it.

Unchanged PDFs (same SHA-256 as last run) are not re-converted.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import datetime as dt
import hashlib
import html
import io
import json
import os
import re
import sys
import time
import zipfile
from collections import Counter
from pathlib import Path
from urllib.parse import unquote, urlsplit

import requests

PAGE_URL = "https://www.misoenergy.org/legal/rules-manuals-and-agreements/business-practice-manuals/"
USER_AGENT = "Mozilla/5.0 (compatible; miso-bpm-mirror/1.0)"
MIN_EXPECTED_BPMS = 20  # sanity check: abort rather than wipe the mirror if the page layout changes

ROOT = Path(__file__).resolve().parent.parent
MD_DIR = ROOT / "markdown"
PDF_DIR = ROOT / "pdf"
MANIFEST = ROOT / "manifest.json"
INDEX = ROOT / "INDEX.md"
CHANGELOG = ROOT / "CHANGELOG.md"

DOC_RE = re.compile(r"^(?P<doc>[A-Z]{2,}(?:-[A-Z]{2,})*-\d{2,3}[A-Z]?)(?:-r(?P<rev>\d+))?", re.I)
MONTHS = {m: i for i, m in enumerate(
    ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"], 1)}


def log(msg: str) -> None:
    print(msg, flush=True)


# --------------------------------------------------------------------------- HTTP

def make_session() -> requests.Session:
    s = requests.Session()
    s.headers["User-Agent"] = USER_AGENT
    return s


def get(session: requests.Session, url: str, attempts: int = 4) -> bytes:
    for i in range(1, attempts + 1):
        try:
            r = session.get(url, timeout=180)
            r.raise_for_status()
            return r.content
        except requests.RequestException as e:
            if i == attempts:
                raise
            wait = 5 * 2 ** i
            log(f"  retry {i}/{attempts - 1} for {url} in {wait}s ({e})")
            time.sleep(wait)
    raise AssertionError("unreachable")


# --------------------------------------------------------------------------- page parsing

def clean_text(fragment: str) -> str:
    text = re.sub(r"<[^>]+>", " ", fragment)
    return re.sub(r"\s+", " ", html.unescape(text)).strip()


def parse_listing(page: str) -> list[dict]:
    """Return one entry per BPM accordion panel on the MISO page."""
    entries: dict[str, dict] = {}
    for panel in page.split('class="panel panel-default"')[1:]:
        title_m = re.search(r'<h4[^>]*panel-title[^>]*>(.*?)</h4>', panel, re.S)
        if not title_m:
            continue
        title = clean_text(title_m.group(1))
        num_m = re.match(r"BPM\s*-?\s*(\d{2,3})\b", title, re.I)
        if not num_m:
            continue
        bpm_id = f"BPM-{int(num_m.group(1)):03d}"

        url = None
        for href in re.findall(r'href="(https?://cdn\.misoenergy\.org/[^"]+)"', panel):
            name = unquote(urlsplit(href).path.rsplit("/", 1)[-1])
            if re.match(rf"BPM-0*{int(num_m.group(1))}\b", name, re.I) and re.search(r"\.(zip|pdf)$", name, re.I):
                url = html.unescape(href)
                break
        if not url:
            log(f"WARNING: no download link found for {title}")
            continue

        eff = None
        eff_m = re.search(r"Effective Date:\s*(\d{1,2})/(\d{1,2})/(\d{4})", clean_text(panel))
        if eff_m:
            mo, day, yr = map(int, eff_m.groups())
            eff = f"{yr:04d}-{mo:02d}-{day:02d}"

        body = panel.split('class="panel-body"', 1)[-1]
        paras = [clean_text(p) for p in re.findall(r"<p>(.*?)</p>", body, re.S)]
        desc = next((p for p in paras if p and not p.startswith(("Download", "Effective Date"))
                     and not p.lower().startswith("this bpm benefits")), "")
        questions = [clean_text(li) for li in re.findall(r"<li>(.*?)</li>", body.split("</ul>", 1)[0], re.S)] \
            if "<ul>" in body else []

        entries[bpm_id] = {
            "bpm_id": bpm_id,
            "title": re.sub(r"^BPM\s*-?\s*\d+\s*-\s*", "", title),
            "url": url,
            "page_effective_date": eff,
            "description": desc,
            "questions": questions,
        }
    return [entries[k] for k in sorted(entries)]


# --------------------------------------------------------------------------- document selection

def parse_name(filename: str) -> tuple[str | None, int | None]:
    m = DOC_RE.match(Path(filename).name)
    if not m:
        return None, None
    return m.group("doc").upper(), int(m.group("rev")) if m.group("rev") else None


def slugify(text: str) -> str:
    text = re.sub(r"[^A-Za-z0-9]+", "_", text)
    return re.sub(r"_+", "_", text).strip("_")


def output_stem(bpm_id: str, filename: str) -> str:
    """Stable, revision-free file name, e.g. BPM-002_Attachment_A or BPM-005_MS-OP-029_Market_Settlements_..."""
    stem = Path(filename).stem
    doc, _ = parse_name(stem)
    rest = (DOC_RE.sub("", stem) if doc else stem).replace("_", " ")
    rest = re.sub(r"\b(CLEAN|FINAL|Original)\b", " ", rest, flags=re.I)
    rest = re.sub(r"\bBPM\b", " ", rest)
    rest = slugify(rest)
    doc = doc or bpm_id
    prefix = doc if doc == bpm_id else f"{bpm_id}_{doc}"
    return f"{prefix}_{rest}" if rest else prefix


def select_latest(members: dict[str, bytes]) -> dict[str, bytes]:
    """From a ZIP's PDFs, keep the CLEAN copy of the highest revision of each document."""
    pdfs = {n: b for n, b in members.items()
            if n.lower().endswith(".pdf") and "redline" not in n.lower()}
    best_rev: dict[str, int] = {}
    for name in pdfs:
        doc, rev = parse_name(name)
        key = doc or Path(name).stem
        best_rev[key] = max(best_rev.get(key, -1), rev if rev is not None else -1)
    chosen = {}
    for name, data in pdfs.items():
        doc, rev = parse_name(name)
        key = doc or Path(name).stem
        if (rev if rev is not None else -1) == best_rev[key]:
            chosen[name] = data
    return chosen


def fetch_bpm(session: requests.Session, entry: dict) -> dict[str, bytes]:
    data = get(session, entry["url"])
    name = unquote(urlsplit(entry["url"]).path.rsplit("/", 1)[-1])
    if name.lower().endswith(".pdf"):
        return {re.sub(r"\d{4,}(?=\.pdf$)", "", name, flags=re.I): data}
    with zipfile.ZipFile(io.BytesIO(data)) as zf:
        members = {Path(i.filename).name: zf.read(i) for i in zf.infolist()
                   if not i.is_dir() and not Path(i.filename).name.startswith(".")}
    skipped = [n for n in members if not n.lower().endswith(".pdf")]
    if skipped:
        log(f"  note: ignoring non-PDF files in {name}: {skipped}")
    return select_latest(members)


# --------------------------------------------------------------------------- conversion

def strip_boilerplate(md: str, doc_rev: str) -> str:
    """Remove running page headers (title + revision + effective date) repeated on every page."""
    lines = md.splitlines()

    def norm(s: str) -> str:
        return re.sub(r"[#*_`\s]+", " ", s).strip()

    counts = Counter(norm(l) for l in lines if norm(l))
    key = doc_rev.lower()
    boiler = {n for n, c in counts.items()
              if c >= 5 and len(n) < 250 and not n.startswith(("|", "-"))
              and ((key and key in n.lower()) or re.fullmatch(r"Effective Date:?\s*[A-Za-z0-9/ ,-]{6,20}", n))}
    boiler |= {n for n, c in counts.items()
               if c >= 5 and len(n) >= 8 and not n.startswith(("|", "-")) and any(n in b for b in boiler)}

    out, seen = [], set()
    for line in lines:
        n = norm(line)
        if n in boiler:
            if n in seen:
                continue
            seen.add(n)
        out.append(line.rstrip())
    text = "\n".join(out)
    return re.sub(r"\n{3,}", "\n\n", text).strip() + "\n"


def find_effective_date(md: str) -> str | None:
    m = re.search(r"Effective\s+Date:?\s*\**\s*([A-Z]{3})-(\d{1,2})-(\d{4})", md, re.I)
    if m and m.group(1).upper() in MONTHS:
        return f"{int(m.group(3)):04d}-{MONTHS[m.group(1).upper()]:02d}-{int(m.group(2)):02d}"
    return None


def convert_pdf(pdf_path: str) -> tuple[str, int]:
    import pymupdf
    import pymupdf4llm

    with pymupdf.open(pdf_path) as doc:
        pages = doc.page_count
    md = pymupdf4llm.to_markdown(pdf_path, header=False, footer=False, use_ocr=False, show_progress=False)
    return md, pages


# --------------------------------------------------------------------------- outputs

def front_matter(meta: dict) -> str:
    fields = ["title", "bpm", "bpm_title", "document", "revision", "effective_date", "pages",
              "source_file", "source_url", "sha256", "retrieved"]
    lines = ["---"]
    for f in fields:
        v = meta.get(f)
        if v is None:
            continue
        lines.append(f"{f}: {json.dumps(v, ensure_ascii=False)}")
    lines.append("---\n")
    lines.append(f"> Automated Markdown conversion of MISO's official PDF ({meta['source_file']}). "
                 "Figures and some complex tables may not convert perfectly; the original PDF is in "
                 f"`pdf/{meta['stem']}.pdf` in this repository. MISO's Tariff governs over any BPM.\n")
    return "\n".join(lines) + "\n"


def write_index(entries: list[dict], docs: dict[str, dict], checked: str) -> None:
    out = [
        "# MISO Business Practices Manuals — Index",
        "",
        f"Newest CLEAN revisions mirrored from [MISO]({PAGE_URL}). Last checked: **{checked}**.",
        "",
        "| BPM | Document | Revision | Effective | Pages | Markdown |",
        "|---|---|---|---|---|---|",
    ]
    for e in entries:
        for stem, d in sorted(docs.items()):
            if d["bpm"] != e["bpm_id"]:
                continue
            out.append(f"| {e['bpm_id']} | {d['title']} | {d['revision'] or '—'} | {d['effective_date'] or '—'} "
                       f"| {d['pages']} | [{stem}.md](markdown/{stem}.md) |")
    out += ["", "## What each BPM covers", ""]
    for e in entries:
        out.append(f"### {e['bpm_id']} — {e['title']}")
        out.append("")
        if e["page_effective_date"]:
            out.append(f"*Effective date listed by MISO: {e['page_effective_date']}*")
            out.append("")
        if e["description"]:
            out.append(e["description"])
            out.append("")
        if e["questions"]:
            out.append("Answers questions such as:")
            out += [f"- {q}" for q in e["questions"]]
            out.append("")
    INDEX.write_text("\n".join(out).rstrip() + "\n", encoding="utf-8")


def update_changelog(added: list[str], updated: list[str], removed: list[str], today: str) -> None:
    if not (added or updated or removed):
        return
    entry = [f"## {today}", ""]
    entry += [f"- Added: {x}" for x in added]
    entry += [f"- Updated: {x}" for x in updated]
    entry += [f"- Removed: {x}" for x in removed]
    header = "# Changelog\n\nRevisions detected by the monthly sync (newest first).\n\n"
    old = CHANGELOG.read_text(encoding="utf-8") if CHANGELOG.exists() else header
    body = old[len(header):] if old.startswith(header) else old
    CHANGELOG.write_text(header + "\n".join(entry) + "\n\n" + body.lstrip(), encoding="utf-8")


# --------------------------------------------------------------------------- main

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--force", action="store_true", help="re-convert every PDF even if unchanged")
    ap.add_argument("--only", nargs="*", metavar="BPM-XXX", help="limit to these BPM ids (for testing)")
    ap.add_argument("--workers", type=int, default=os.cpu_count() or 2)
    args = ap.parse_args()

    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    today = dt.date.today().isoformat()
    session = make_session()

    log(f"Fetching {PAGE_URL}")
    entries = parse_listing(get(session, PAGE_URL).decode("utf-8", "replace"))
    log(f"Found {len(entries)} BPMs on the page")
    if args.only:
        wanted = {x.upper() for x in args.only}
        entries = [e for e in entries if e["bpm_id"] in wanted]
    elif len(entries) < MIN_EXPECTED_BPMS:
        log(f"ERROR: expected at least {MIN_EXPECTED_BPMS} BPMs; the MISO page layout may have changed. Aborting.")
        return 1

    old = json.loads(MANIFEST.read_text(encoding="utf-8")) if MANIFEST.exists() else {}
    old_docs: dict[str, dict] = old.get("documents", {})

    MD_DIR.mkdir(exist_ok=True)
    PDF_DIR.mkdir(exist_ok=True)
    docs: dict[str, dict] = {}
    to_convert: list[str] = []
    failures: list[str] = []

    for e in entries:
        log(f"Downloading {e['bpm_id']} — {e['title']}")
        try:
            files = fetch_bpm(session, e)
        except Exception as ex:  # keep the previous copy of this BPM if MISO's download fails
            log(f"  ERROR: {ex}")
            failures.append(e["bpm_id"])
            for stem, d in old_docs.items():
                if d["bpm"] == e["bpm_id"]:
                    docs[stem] = d
            continue
        if not files:
            log("  WARNING: no CLEAN PDFs found")
            failures.append(e["bpm_id"])
            continue
        for fname, data in sorted(files.items()):
            stem = output_stem(e["bpm_id"], fname)
            while stem in docs:  # two files mapping to one name: keep both
                stem += "_2"
            doc, rev = parse_name(fname)
            sha = hashlib.sha256(data).hexdigest()
            prev = old_docs.get(stem, {})
            (PDF_DIR / f"{stem}.pdf").write_bytes(data)
            meta = {
                "stem": stem,
                "title": stem.replace("_", " "),
                "bpm": e["bpm_id"],
                "bpm_title": e["title"],
                "document": doc or e["bpm_id"],
                "revision": f"r{rev}" if rev is not None else None,
                "effective_date": prev.get("effective_date") if prev.get("sha256") == sha else None,
                "pages": prev.get("pages"),
                "source_file": fname,
                "source_url": e["url"],
                "sha256": sha,
                "retrieved": prev.get("retrieved") if prev.get("sha256") == sha else today,
            }
            docs[stem] = meta
            unchanged = prev.get("sha256") == sha and (MD_DIR / f"{stem}.md").exists()
            if args.force or not unchanged:
                to_convert.append(stem)
            log(f"  {stem}  ({meta['revision'] or 'no rev'}{', unchanged' if unchanged else ''})")

    if to_convert:
        log(f"Converting {len(to_convert)} PDF(s) to Markdown with {args.workers} worker(s)…")
        with concurrent.futures.ProcessPoolExecutor(max_workers=args.workers) as pool:
            futs = {pool.submit(convert_pdf, str(PDF_DIR / f"{s}.pdf")): s for s in to_convert}
            for fut in concurrent.futures.as_completed(futs):
                stem = futs[fut]
                meta = docs[stem]
                try:
                    md, pages = fut.result()
                except Exception as ex:
                    log(f"  ERROR converting {stem}: {ex}")
                    failures.append(stem)
                    # Keep the previous record (or blank the hash) so the next run retries this file.
                    docs[stem] = dict(old_docs[stem]) if stem in old_docs else {**meta, "sha256": None}
                    continue
                doc_rev = f"{meta['document']}-{meta['revision']}" if meta["revision"] else meta["document"]
                meta["pages"] = pages
                meta["effective_date"] = find_effective_date(md) or (
                    next(x["page_effective_date"] for x in entries if x["bpm_id"] == meta["bpm"])
                    if meta["document"] == meta["bpm"] else None)
                md = strip_boilerplate(md, doc_rev)
                (MD_DIR / f"{stem}.md").write_text(front_matter(meta) + md, encoding="utf-8")
                log(f"  converted {stem} ({pages} pages)")

    # Drop documents that are no longer published (only when the run covered every BPM).
    if not args.only:
        keep = set(docs)
        for folder, ext in ((MD_DIR, ".md"), (PDF_DIR, ".pdf")):
            for f in folder.glob(f"*{ext}"):
                if f.stem not in keep:
                    log(f"Removing stale {f.relative_to(ROOT)}")
                    f.unlink()
    else:
        docs = {**{k: v for k, v in old_docs.items() if v["bpm"] not in {e["bpm_id"] for e in entries}}, **docs}

    def label(d: dict) -> str:
        return f"{d['stem']} ({d['revision'] or 'unrevisioned'})"

    added = [label(d) for s, d in sorted(docs.items()) if s not in old_docs]
    updated = [label(d) for s, d in sorted(docs.items()) if s in old_docs and old_docs[s]["sha256"] != d["sha256"]]
    removed = [label(d) for s, d in sorted(old_docs.items()) if s not in docs]

    MANIFEST.write_text(json.dumps({
        "source": PAGE_URL,
        "last_checked": today,
        "bpms": entries,
        "documents": dict(sorted(docs.items())),
    }, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    write_index(entries, docs, today)
    if old_docs:
        update_changelog(added, updated, removed, today)
    else:
        update_changelog([f"initial mirror of {len(docs)} documents"], [], [], today)

    summary = [f"Checked {len(entries)} BPMs on {today}: {len(added)} added, {len(updated)} updated, "
               f"{len(removed)} removed."]
    summary += [f"- Added: {x}" for x in added] + [f"- Updated: {x}" for x in updated] + \
               [f"- Removed: {x}" for x in removed]
    if failures:
        summary.append(f"- Failures (previous copies kept where possible): {', '.join(failures)}")
    log("\n".join(summary))
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as fh:
            fh.write("\n".join(summary) + "\n")
    (ROOT / ".commit_msg").write_text(
        (f"Update MISO BPMs: {', '.join(x.split(' ')[0] for x in added + updated)}" if added or updated
         else f"Monthly MISO BPM check {today}: no new revisions") + "\n\n" + "\n".join(summary[1:]) + "\n",
        encoding="utf-8")
    # Exit 3 on partial failure so CI can commit what succeeded and still flag the run.
    return 3 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
