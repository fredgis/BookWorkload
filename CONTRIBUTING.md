# Contributing to the field guide

For a technical correction, [open an issue](https://github.com/fredgis/BookWorkload/issues/new) or send a pull request. Give the section number, the toolkit revision or SDK version, what you expected and what happened. A link to a Microsoft reference or a minimal example is more useful than a screenshot of a whole tenant. Remove account identifiers, tokens and customer data.

## Where to edit

- Edit the [guide](guide.md) in English. Keep the [outline](outline.md) in sync if the headings or substance change. Both use GitHub Markdown.
- Keep the runnable [GreenGrid example](examples/greengrid/README.md) here. Use relative links to its files in Markdown. The build turns those into BookWorkload links for readers of downloaded HTML and PDF files.
- Keep the title, subtitle, edition note and `Contents` before the first horizontal rule. Use `##` for parts, `###` for numbered chapters and `####` for their subsections. Match the chapter titles in both files so the outline links to the right section.
- Edit Mermaid diagrams in the guide. Include an `accDescr` line describing the diagram for screen readers. The reader includes each diagram in the corresponding outline chapter. The opening diagram appears in both Markdown files and must match.
- Put version-specific claims and source links in Appendix F. Say whether you inspected source, ran an example locally or tested in Fabric. If a published heading changes, keep its old link working in `tools/reader.html`.

## Build the editions

You don't need a Fabric tenant to render the book. The reference build uses Python 3.12, Pandoc 3.15, Node.js LTS, Mermaid CLI 11.16.0 and Playwright Chromium. Install Pandoc and Node.js first. From the repository root in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r tools/requirements.txt
python -m playwright install chromium
npm install --global --ignore-scripts @mermaid-js/mermaid-cli@11.16.0
python tools/build.py
```

In Bash, activate the environment with `source .venv/bin/activate`. Both `pandoc` and `mmdc` must be on `PATH`. The diagram renderer uses Playwright's Chromium. Font availability affects line breaks. The print edition uses Segoe UI and Consolas on Windows.

The build writes `index.html` and `guide.pdf`. Commit both with the generated `tools/edition.sha256` when you change the sources. Don't edit the generated files by hand. Open the HTML offline, follow a link from the outline into the guide and check the affected pages and bookmarks in the PDF.

## Check a contribution

```powershell
python tools/build.py --check
python -m unittest discover -s tools
python tools/check_links.py --external
```

`--check` rebuilds in a temporary directory, verifies the published files and inputs against the recorded checksums and compares the reader text. It doesn't compare freshly printed PDF bytes: timestamps and installed fonts vary between machines. For an offline link check, omit `--external`. Links to the Pages reader are checked against the local `index.html`, including `#f-` and `#o-` anchors.

The [workflow](.github/workflows/guide.yml) runs these checks and the [GreenGrid tests](examples/greengrid/README.md#reproduce-the-example-without-a-tenant). No live service or tenant credentials are required.

Contributions follow the [guide's reuse terms](README.md#reuse): CC BY 4.0 for original prose and diagrams, MIT for code. Only submit material you can publish on those terms.
