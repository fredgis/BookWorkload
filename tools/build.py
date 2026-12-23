"""Build the offline reader and the print edition from the two Markdown sources."""

import argparse
import base64
import hashlib
import os
import shutil
import subprocess
import tempfile
from copy import deepcopy
from html import escape
from io import BytesIO
from pathlib import Path
from string import Template
from urllib.parse import urlsplit
from xml.etree import ElementTree

from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright
from pypdf import PdfReader, PdfWriter
from pypdf.generic import NameObject, TextStringObject

TOOLS = Path(__file__).resolve().parent
ROOT = TOOLS.parent
BOOK = "Building Production-Ready Workloads for Microsoft Fabric"
PARTS = ("Understand", "Develop", "Go to production", "Distribute", "Appendices")
SOURCE = ROOT / "guide.md"
OUTLINE = ROOT / "outline.md"
STAMP = TOOLS / "edition.sha256"
REPOSITORY = "https://github.com/fredgis/BookWorkload/blob/main/"


def data_uri(path, media_type):
    data = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:{media_type};base64,{data}"


def read_markdown(path, prefix):
    html = subprocess.check_output(
        [
            "pandoc",
            "-f",
            "gfm",
            "-t",
            "html5",
            "--wrap=none",
            f"--id-prefix={prefix}-",
            path,
        ],
        encoding="utf-8",
    )
    doc = BeautifulSoup(html, "html.parser")
    if doc.h1.get_text() != BOOK:
        raise ValueError(f"Unexpected title in {path.name}")
    subtitle = doc.h1.find_next_sibling("p").extract().get_text()
    doc.h1.decompose()
    # GitHub uses the handwritten contents. The reader builds its own from headings.
    for node in [doc.h2, *doc.h2.find_next_siblings()]:
        last = node.name == "hr"
        node.decompose()
        if last:
            break
    for table in doc.select("table"):
        table.wrap(doc.new_tag("div", attrs={"class": "table-scroll"}))
        if len(table.select("thead th")) >= 5:
            table["class"] = "wide"
    # A PDF or downloaded reader has no adjacent source tree.
    for anchor in doc.select("a[href]"):
        href = anchor["href"]
        if not href.startswith("#") and not urlsplit(href).scheme:
            anchor["href"] = REPOSITORY + href
    for image in doc.select("img"):
        image["src"] = data_uri(ROOT / image["src"], "image/png")
        figure = image.parent
        figure.name = "figure"
        caption = figure.find_next_sibling("p").extract()
        caption.name = "figcaption"
        figure.append(caption)
    return doc, subtitle


def diagrams(guide, outline, browser_path, tmp):
    cli = shutil.which("mmdc")
    if not cli:
        raise SystemExit("Mermaid CLI (mmdc) is required. See CONTRIBUTING.md.")
    subprocess.run(
        [
            cli,
            "-q",
            "-i",
            SOURCE,
            "-o",
            tmp / "figure.svg",
            "-b",
            "transparent",
            "-c",
            TOOLS / "mermaid.json",
        ],
        env={**os.environ, "PUPPETEER_EXECUTABLE_PATH": browser_path},
        check=True,
    )
    for n, block in enumerate(guide.select("pre.mermaid"), 1):
        path = tmp / f"figure-{n}.svg"
        figure = guide.new_tag("div", attrs={"class": "diagram"})
        alt = ElementTree.parse(path).findtext("{*}desc")
        if not alt:
            raise ValueError(f"Diagram {n} needs a Mermaid accDescr")
        figure.append(
            guide.new_tag("img", src=data_uri(path, "image/svg+xml"), alt=alt)
        )
        chapter = block.find_previous("h3")
        if chapter:
            target = outline.find(id="o-" + chapter["id"][2:])
            target.find_next(["h2", "h3"]).insert_before(deepcopy(figure))
        else:
            intro = outline.select_one("pre.mermaid")
            if intro.text != block.text:
                raise ValueError("The overview diagrams disagree")
            intro.parent.replace_with(deepcopy(figure))
        block.parent.replace_with(figure)


def link(heading, label=None):
    return f'<a href="#{heading["id"]}">{label or escape(heading.get_text())}</a>'


def panel(doc, name, subtitle):
    contents = ['<nav class="toc" aria-label="Contents"><h2>Contents</h2>']
    intro = []
    for heading in doc.select("h2"):
        group = doc.new_tag("section")
        heading.insert_before(group)
        for node in [heading, *heading.find_next_siblings()]:
            if node is not heading and node.name == "h2":
                break
            group.append(node.extract())

        title = heading.get_text()
        if title not in PARTS or not group.h3:
            intro.append(link(heading))
            intro.extend(link(h) for h in group.select("h3"))
            continue

        part = f"part-{PARTS.index(title) + 1}"
        group["class"] = part
        contents.append(f'<div class="movement {part}"><div>{link(heading)}</div><ul>')
        for section in group.select("h3"):
            number, _, text = section.get_text().partition(". ")
            label = f"<span>{number}</span>{escape(text)}" if number.isdigit() else None
            contents.append(f"<li>{link(section, label)}")
            if number.isdigit():
                subs = []
                for sub in section.find_next_siblings(["h3", "h4"]):
                    if sub.name == "h3":
                        break
                    subs.append(f"<li>{link(sub)}</li>")
                if subs:
                    contents.append(f"<ul>{''.join(subs)}</ul>")
            contents.append("</li>")
        contents.append("</ul></div>")
    contents.insert(1, f'<div class="intro">{"".join(intro)}</div><div class="parts">')
    contents.append("</div></nav>")

    if name == "outline":
        for heading in doc.select("h2,h3"):
            anchor = doc.new_tag("a", href="#f-" + heading["id"][2:])
            anchor.string = heading.get_text()
            heading.clear()
            heading.append(anchor)

    return f"""<section id="panel-{name}" role="tabpanel" aria-labelledby="tab-{name}">
<header><div>Microsoft Fabric · Extensibility Toolkit</div>
<h1>{BOOK}</h1><p>{escape(subtitle)}</p></header>
{"".join(contents)}
<div class="body" id="{name}-text">{doc}</div>
</section>"""


def bookmarks(parent):
    entry = parent.get("/First")
    while entry:
        node = entry.get_object()
        yield node
        yield from bookmarks(node)
        entry = node.get("/Next")


def print_book(browser, html, dom):
    page = browser.new_page()
    page.goto(html.as_uri())
    page.emulate_media(media="print")
    page.evaluate("Promise.all(Array.from(document.images, img => img.decode()))")
    page.evaluate("document.fonts.ready")
    data = page.pdf(
        prefer_css_page_size=True, print_background=True, tagged=True, outline=True
    )
    page.close()
    reader = PdfReader(BytesIO(data))
    writer = PdfWriter(clone_from=reader)
    writer.pdf_header = reader.pdf_header
    # Chromium can repeat heading text at page breaks. Keep its exact destinations.
    titles = dom.select(".cover h1, #panel-manuscript :is(h2,h3,h4)")
    for node, title in zip(
        bookmarks(writer.root_object["/Outlines"]), titles, strict=True
    ):
        node[NameObject("/Title")] = TextStringObject(title.get_text(" ", strip=True))
    writer.add_metadata(
        {
            "/Title": BOOK,
            "/Author": "BookWorkload contributors",
            "/Subject": "A field guide to the Microsoft Fabric Extensibility Toolkit",
            "/Keywords": "Microsoft Fabric, Extensibility Toolkit, workloads, ISV",
        }
    )
    target = html.with_name("guide.pdf")
    writer.write(target)
    print(f"{target.name}: {len(reader.pages)} pages")
    return target


def edition_files():
    return [
        SOURCE,
        OUTLINE,
        TOOLS / "build.py",
        TOOLS / "mermaid.json",
        TOOLS / "reader.css",
        TOOLS / "reader.html",
        TOOLS / "requirements.txt",
        *sorted((ROOT / "assets").glob("*.png")),
        ROOT / "index.html",
        ROOT / "guide.pdf",
    ]


def checksums():
    lines = []
    for path in edition_files():
        data = path.read_bytes()
        if path.suffix not in (".png", ".pdf"):
            data = data.replace(b"\r\n", b"\n")
        digest = hashlib.sha256(data).hexdigest()
        lines.append(f"{digest}  {path.relative_to(ROOT).as_posix()}\n")
    return "".join(lines)


def build(check=False):
    guide, subtitle = read_markdown(SOURCE, "f")
    outline, _ = read_markdown(OUTLINE, "o")
    edition = guide.blockquote.get_text(strip=True).split(".")[0]
    with tempfile.TemporaryDirectory() as directory, sync_playwright() as pw:
        tmp = Path(directory)
        browser = pw.chromium.launch()
        diagrams(guide, outline, pw.chromium.executable_path, tmp)
        template = Template((TOOLS / "reader.html").read_text(encoding="utf-8"))
        html = template.substitute(
            title=BOOK,
            subtitle=escape(subtitle),
            edition=escape(edition),
            css=(TOOLS / "reader.css").read_text(encoding="utf-8"),
            guide=panel(guide, "manuscript", subtitle),
            outline=panel(outline, "outline", subtitle),
        )
        dom = BeautifulSoup(html, "html.parser")
        ids = [node["id"] for node in dom.select("[id]")]
        missing = {a["href"][1:] for a in dom.select('a[href^="#"]')} - set(ids)
        if missing or len(ids) != len(set(ids)):
            raise ValueError(f"Duplicate IDs or broken internal links: {missing}")
        book = tmp / "index.html"
        book.write_text(html, encoding="utf-8", newline="\n")
        pdf = print_book(browser, book, dom)
        browser.close()
        if check:
            if not STAMP.exists() or checksums() != STAMP.read_text(encoding="utf-8"):
                raise SystemExit(
                    "Stale edition. Run python tools/build.py and commit the outputs."
                )
            # SVG geometry and PDF pagination vary by browser and available fonts.
            published = BeautifulSoup((ROOT / "index.html").read_bytes(), "html.parser")
            if published.get_text() != dom.get_text():
                raise SystemExit("Published text differs from the rebuilt guide.")
            print("Checked the published sources, HTML and PDF without rewriting them.")
            return
        shutil.copyfile(book, ROOT / "index.html")
        shutil.copyfile(pdf, ROOT / pdf.name)
        STAMP.write_text(checksums(), encoding="utf-8", newline="\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="Rebuild in a temporary directory and verify the committed edition",
    )
    build(check=parser.parse_args().check)
