# MISO BPMs: Automated Mirror

This repo keeps a mirror of the newest **MISO Business Practices Manuals (BPMs)**, converted to Markdown so an LLM can read them. It's built for use as a Claude Project knowledge source.

A GitHub Action runs on the **1st of every month**. It downloads every BPM from
[MISO's Business Practice Manuals page](https://www.misoenergy.org/legal/rules-manuals-and-agreements/business-practice-manuals/),
keeps only the **newest CLEAN revision** of each document, converts it to Markdown and commits any changes.

## What's in here

| Path | Contents |
|---|---|
| [`INDEX.md`](INDEX.md) | One table of every document with its revision, effective date and page count, plus MISO's summary of what each BPM covers |
| [`markdown/`](markdown/) | One `.md` file per document, with YAML front matter (BPM, revision, effective date, source URL, SHA-256) |
| [`pdf/`](pdf/) | The original CLEAN PDFs, for figures and diagrams that don't survive text conversion |
| [`CHANGELOG.md`](CHANGELOG.md) | Revisions detected by each monthly run |
| [`manifest.json`](manifest.json) | Machine-readable metadata for every document, plus the date of the last check |

Notes:

- **Only the newest revision is kept.** MISO's ZIPs bundle the current *and* previous revision, as CLEAN and REDLINES copies. This mirror drops the older revision and all redlines. Git history keeps earlier revisions if you need a diff.
- **Companion documents are included.** For example, BPM-005 ships with the MS-OP-029/030/031 settlement calculation guides, and BPM-002 includes Attachments A–D.
- **File names don't change between revisions** (e.g. `BPM-002_Energy_and_Operating_Reserve_Markets.md`), so a Claude Project or a link keeps pointing at the newest version. The revision number lives in each file's front matter and in `INDEX.md`.
- Running page headers and footers are removed from the Markdown. Diagrams and images are not converted, so use the PDF for those.

## Using it in a Claude Project

1. In your Claude Project, open **Project knowledge → Add content → GitHub**, and pick this repository.
2. Select **`INDEX.md`** and the **`markdown/`** folder. Leave out `pdf/`, since the Markdown has the same text.
   - The full set is roughly 7 MB of text (about 4,300 pages). If you only need some topics, you can select just those BPMs. For example, settlements work needs only BPM-005 and the MS-OP guides.
3. After each monthly update, click **Sync** on the GitHub source in the project to pull the new revisions.

Suggested project instructions:

> You have the current MISO Business Practices Manuals as Markdown files. Start with `INDEX.md` to find the right BPM. Each file's front matter shows its revision and effective date. When you answer, cite the BPM number, revision and section number. If a question depends on a figure, say that the figure isn't in the text and point to the PDF. The MISO Tariff controls over any BPM.

## Running it yourself

```bash
pip install -r requirements.txt
python scripts/update_bpms.py             # download, then convert new or changed PDFs only
python scripts/update_bpms.py --force     # re-convert everything
python scripts/update_bpms.py --only BPM-005 BPM-034   # quick test on a subset
```

To run the update now instead of waiting for the 1st, go to **Actions → Update MISO BPMs → Run workflow**. Tick *force* to rebuild all the Markdown.

How it works:

1. Parses the MISO BPM page. The run stops if it finds fewer than 20 BPMs, so a site redesign can't wipe the mirror.
2. Downloads each BPM ZIP (or PDF), then keeps the CLEAN copy of the highest revision of each document.
3. Compares SHA-256 hashes with `manifest.json`, and converts only new or changed PDFs, using [PyMuPDF4LLM](https://github.com/pymupdf/pymupdf4llm).
4. Rewrites `INDEX.md`, `manifest.json` and `CHANGELOG.md`, removes documents MISO no longer publishes, and commits.

The workflow commits every month, even when nothing changed, because `manifest.json` records the date of the last check. GitHub disables scheduled workflows in repos with no activity for 60 days, and the monthly commit prevents that. If a single BPM fails to download or convert, the previous copy is kept and the run is marked failed, so GitHub emails you.

## Disclaimer

This is an unofficial mirror and isn't affiliated with or endorsed by MISO. The BPM content belongs to MISO, and the official versions are always on [misoenergy.org](https://www.misoenergy.org/legal/rules-manuals-and-agreements/business-practice-manuals/). The automated conversion can contain errors, so check the PDF or MISO's site before relying on a provision.
