"""Resolve repository links in the checkout, including links to the Pages reader."""

import argparse
import re
import subprocess
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import unquote, urldefrag, urlsplit

import requests
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parent.parent


def read_document(path):
    if path.suffix == ".md":
        html = subprocess.check_output(["pandoc", "-f", "gfm", "-t", "html5", path])
    else:
        html = path.read_bytes()
    return BeautifulSoup(html, "html.parser", from_encoding="utf-8")


def check_local(root):
    root = root.resolve()
    docs = {
        path: read_document(path)
        for path in [
            *root.glob("*.md"),
            *root.glob("examples/*/*.md"),
            root / "index.html",
        ]
    }
    ids = {path: {n["id"] for n in doc.select("[id]")} for path, doc in docs.items()}
    errors = []
    external = defaultdict(set)
    for path, doc in docs.items():
        for tag in doc.select("a[href],img[src]"):
            href = tag.get("href", tag.get("src"))
            if href.startswith("data:"):
                continue
            url = urlsplit(href)
            fragment = unquote(url.fragment)
            if href.startswith("https://fredgis.github.io/BookWorkload/"):
                target = root / (
                    unquote(url.path).removeprefix("/BookWorkload/") or "index.html"
                )
            elif href.startswith("https://github.com/fredgis/BookWorkload/blob/main/"):
                target = root / unquote(url.path).removeprefix(
                    "/fredgis/BookWorkload/blob/main/"
                )
            elif url.scheme in ("http", "https"):
                external[urldefrag(href).url].add(fragment)
                continue
            else:
                target = path.parent / unquote(url.path) if url.path else path
            target = target.resolve()
            if not target.is_relative_to(root) or not target.exists():
                errors.append(f"{path.name}: missing file {href}")
            elif fragment and fragment not in ids.get(target, set()):
                errors.append(f"{path.name}: missing anchor {href}")
    return errors, external


def check_external(entry):
    url, anchors = entry
    # Check the actual source file and cited line numbers, not the GitHub page shell.
    blob = re.fullmatch(
        r"https://github.com/([^/]+/[^/]+)/blob/([0-9a-f]{40})/(.+)", url
    )
    dest = (
        f"https://raw.githubusercontent.com/{'/'.join(blob.groups())}" if blob else url
    )
    try:
        with requests.get(dest, timeout=(8, 20)) as response:
            response.raise_for_status()
            if not any(anchors):
                return []
            if blob:
                count = len(response.content.splitlines())
                return [
                    f"{url}#{a}: only {count} lines"
                    for a in anchors
                    if re.fullmatch(r"L\d+(-L\d+)?", a)
                    and int(a.split("L")[-1]) > count
                ]
            doc = BeautifulSoup(response.content, "html.parser")
            return [
                f"{url}#{a}: missing anchor"
                for a in anchors
                if a and not doc.find(id=a)
            ]
    except requests.RequestException as error:
        return [f"{url}: {error}"]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--external", action="store_true", help="Also check public URLs"
    )
    args = parser.parse_args()
    errors, links = check_local(ROOT)
    if args.external:
        with ThreadPoolExecutor(max_workers=4) as pool:
            for failures in pool.map(check_external, links.items()):
                errors.extend(failures)
        print(f"Checked {len(links)} external URLs.")
    if errors:
        raise SystemExit("\n".join(sorted(set(errors))))
    print("Links OK.")
