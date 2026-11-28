from argparse import ArgumentParser
from hashlib import sha256
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit
import json
import os
import re
import shutil
import subprocess
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]
TARGET_REPOSITORY = "auraofintelligence/missing-middle-infrastructure"
RECEIPT = "content/publication-manifest.json"
DIST = ROOT / "dist"
PAGES = (
    "index.html", "federation.html", "national-discovery.html", "installation.html",
    "learning.html", "workloads.html", "finance.html", "economics.html", "renewal.html",
    "law-and-stewardship.html", "component-briefs.html", "next-development.html",
    "sources.html", "connections.html", "downloads.html", "licence.html",
    "sitemap.html", "presentation.html", "404.html",
)
ROOT_FILES = ("robots.txt", "sitemap.xml", "llms.txt", "LICENCE.md", "RIGHTS.md", "favicon.ico")
CONTENT_FILES = ("content/plan.md", "content/sources.json", "content/artwork.json", "content/embedded-links.json")
BRIEFS = tuple("briefs/" + name + ".md" for name in (
    "delivery", "commercial", "programme", "current-direction", "site-brief",
))
DOWNLOADS = tuple("downloads/" + name for name in (
    "Installing-the-Missing-Middle-Plan.docx", "Installing-the-Missing-Middle-Plan.pdf",
    "Installing-the-Missing-Middle-Source-Pack.zip", "plan-version.json",
))
INPUT_FILES = (
    "content/plan.md", "content/sources.json", "content/artwork.json",
    "briefs/current-direction.md", "briefs/site-brief.md", "AGENTS.md", "LICENCE.md", "RIGHTS.md",
    "scripts/build.py", "scripts/finalise.py", "scripts/site_config.py", "scripts/stage_public.py",
    "requirements-publication.txt", ".python-version", "wrangler.jsonc",
    ".github/workflows/publication.yml",
)
GENERATED_REPORTS = ("content/build-report.json", "content/publication-status.json")
ASSET_EXTENSIONS = {".css", ".js", ".mjs", ".png", ".jpg", ".jpeg", ".webp", ".gif", ".svg", ".ico", ".woff", ".woff2", ".ttf", ".txt"}
PUBLIC_ORIGIN = "https://publication.invalid/"
RETIRED_NAMES = re.compile(r"\b(?:Megan|Meghan|Brad)\b", re.I)


def fail(message):
    raise ValueError(message)


def file_path(relative):
    path = Path(relative)
    if path.is_absolute() or ".." in path.parts or not path.parts:
        fail("Unsafe publication path: " + str(relative))
    full = ROOT / path
    current = full
    while current != ROOT:
        if current.is_symlink():
            fail("Symlinks are not publication inputs: " + str(relative))
        current = current.parent
    if not full.is_file() or not full.resolve().is_relative_to(ROOT):
        fail("Required publication file is missing: " + str(relative))
    return full


def digest(relative):
    return sha256(file_path(relative).read_bytes()).hexdigest()


def records():
    result = json.loads(file_path("content/sources.json").read_text(encoding="utf-8"))
    return result["documents"]


def originals():
    result = []
    for record in records():
        relative = record["path"]
        if Path(relative).parent.as_posix() != "documents/originals":
            fail("Source original must be inside documents/originals.")
        if not (ROOT / relative).exists():
            if record.get("available"):
                fail("A source marked available is missing: " + record["id"])
            continue
        if not re.fullmatch(r"D[0-9]{2}", record["id"]):
            fail("Invalid source reader identifier.")
        if not record.get("available"):
            fail("Update the source register before publishing a new original: " + record["id"])
        if digest(relative) != record["sha256"]:
            fail("An archived original changed: " + record["id"])
        result.append((record["id"], relative))
    return result


def asset_paths():
    result = []
    for path in sorted((ROOT / "assets").rglob("*")):
        if path.is_dir():
            continue
        relative = path.relative_to(ROOT).as_posix()
        if any(part.startswith(".") for part in path.relative_to(ROOT).parts):
            fail("Hidden files are not public assets: " + relative)
        if path.suffix.lower() not in ASSET_EXTENSIONS:
            fail("Review the new asset type before publishing: " + relative)
        file_path(relative)
        result.append(relative)
    if not result:
        fail("No public assets found.")
    return result


def publication_paths():
    result = list(PAGES + ROOT_FILES + CONTENT_FILES + BRIEFS + DOWNLOADS) + asset_paths()
    for ident, relative in originals():
        result.extend((relative, "documents/readers/" + ident + ".html"))
    for relative in result:
        file_path(relative)
    return sorted(set(result))


def source_hashes():
    paths = set(INPUT_FILES) | set(asset_paths()) | {path for _, path in originals()}
    return {path: digest(path) for path in sorted(paths)}


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.base = None
        self.links = []

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        if tag == "base":
            if self.base is not None:
                fail("A public page contains more than one base URL.")
            self.base = attrs.get("href", "")
            return
        for key in ("href", "src", "poster"):
            if attrs.get(key):
                self.links.append(attrs[key])
        if attrs.get("srcset"):
            self.links.extend(item.strip().split()[0] for item in attrs["srcset"].split(",") if item.strip())


def validate_links(paths):
    allowed = set(paths)
    for relative in paths:
        if not relative.endswith(".html"):
            continue
        parser = Links()
        text = file_path(relative).read_text(encoding="utf-8")
        parser.feed(text)
        page_url = urljoin(PUBLIC_ORIGIN, relative)
        base_url = urljoin(page_url, parser.base) if parser.base is not None else page_url
        if urlsplit(base_url).netloc != "publication.invalid":
            fail("External base URLs are not allowed: " + relative)
        for href in parser.links:
            target = urlsplit(urljoin(base_url, href))
            if target.scheme not in ("", "http", "https") or target.netloc != "publication.invalid":
                continue
            requested = unquote(target.path).lstrip("/")
            if not requested or requested.endswith("/"):
                requested += "index.html"
            choices = {requested, requested + ".html", requested.rstrip("/") + "/index.html"}
            if not choices.intersection(allowed):
                fail("Link is outside the staged publication: " + relative + " -> " + href)
    for relative in paths:
        if relative.endswith(".css"):
            text = file_path(relative).read_text(encoding="utf-8")
            for href in re.findall(r"url\(\s*['\"]?([^'\"\)]+)", text):
                target = urlsplit(urljoin(urljoin(PUBLIC_ORIGIN, relative), href.strip()))
                if target.scheme in ("http", "https") and target.netloc == "publication.invalid":
                    if unquote(target.path).lstrip("/") not in allowed:
                        fail("Missing staged stylesheet asset: " + relative + " -> " + href)


def validate_publication(paths):
    for relative in PAGES + BRIEFS + ("content/plan.md", "llms.txt"):
        text = file_path(relative).read_text(encoding="utf-8")
        if RETIRED_NAMES.search(text):
            fail("Current public content still names a retired collaborator: " + relative)
        if "missing-middle-command-centre" in text:
            fail("A private workspace address is present in public content: " + relative)
    validate_links(paths)
    plan_hash = digest("content/plan.md")
    report = json.loads(file_path("content/build-report.json").read_text(encoding="utf-8"))
    version = json.loads(file_path("downloads/plan-version.json").read_text(encoding="utf-8"))
    if report.get("errors") != [] or report.get("plan_sha256") != plan_hash:
        fail("The current manuscript needs a successful publication check.")
    if version.get("source_sha256") != plan_hash:
        fail("The downloadable editions do not match the current manuscript.")
    if not file_path(DOWNLOADS[1]).read_bytes().startswith(b"%PDF-"):
        fail("The PDF download is invalid.")
    with zipfile.ZipFile(file_path(DOWNLOADS[0])) as document:
        if document.testzip() is not None or "word/document.xml" not in document.namelist():
            fail("The Word download is invalid.")
    permitted = {"originals/" + Path(path).name: path for _, path in originals()}
    permitted.update({path: path for path in ("content/sources.json", "content/embedded-links.json", "content/artwork.json", "LICENCE.md", "RIGHTS.md")})
    with zipfile.ZipFile(file_path(DOWNLOADS[2])) as archive:
        if len(archive.namelist()) != len(set(archive.namelist())) or set(archive.namelist()) != set(permitted):
            fail("The source pack contains files outside its approved public inventory.")
        for name, relative in permitted.items():
            if sha256(archive.read(name)).hexdigest() != digest(relative):
                fail("The source pack contains an outdated source: " + name)


def stage(paths):
    if DIST.is_symlink():
        fail("The publication directory cannot be a symlink.")
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir()
    for relative in paths:
        destination = DIST / relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(file_path(relative), destination)
    print("Staged " + str(len(paths)) + " verified public files in dist/.")


def main():
    parser = ArgumentParser()
    parser.add_argument("--record", action="store_true")
    parser.add_argument("--git-add", action="store_true")
    args = parser.parse_args()
    paths = publication_paths()
    validate_publication(paths)
    inputs = source_hashes()
    outputs = {path: digest(path) for path in paths}
    site_url = os.environ.get("SITE_URL", "").strip().rstrip("/")
    if args.record:
        receipt = {
            "schema": "missing-middle-publication.v1", "repository": TARGET_REPOSITORY,
            "source_commit": os.environ.get("GITHUB_SHA", ""), "site_url": site_url,
            "inputs": inputs, "outputs": outputs,
        }
        (ROOT / RECEIPT).write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    else:
        receipt = json.loads(file_path(RECEIPT).read_text(encoding="utf-8"))
        if receipt.get("schema") != "missing-middle-publication.v1" or receipt.get("repository") != TARGET_REPOSITORY:
            fail("The publication manifest belongs to a different project.")
        if receipt.get("inputs") != inputs or receipt.get("outputs") != outputs:
            fail("Publication files are stale. Let the GitHub publication workflow rebuild this commit first.")
        if site_url and site_url != receipt.get("site_url"):
            fail("SITE_URL differs from the checked publication. Set the repository SITE_URL variable and rerun the publication workflow.")
    if args.git_add:
        if os.environ.get("GITHUB_REPOSITORY") != TARGET_REPOSITORY or os.environ.get("GITHUB_REF") != "refs/heads/main":
            fail("Generated publication commits are restricted to this repository's main branch.")
        subprocess.run(["git", "add", "--", *paths, *GENERATED_REPORTS, RECEIPT], cwd=ROOT, check=True)
    stage(paths)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, OSError, zipfile.BadZipFile) as error:
        print("Publication check failed: " + str(error), file=sys.stderr)
        sys.exit(1)
