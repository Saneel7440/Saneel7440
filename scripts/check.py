"""Validate local portfolio assets and inline Markdown destinations."""
import argparse
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]


def svg(path):
    root = ET.parse(path).getroot()
    ns = "{http://www.w3.org/2000/svg}"
    if root.tag != ns + "svg" or not root.get("viewBox") or not root.findtext(ns + "title"):
        raise ValueError(f"Missing accessible SVG structure in {path}")
    for node in root.iter():
        if node.tag.split("}")[-1] in {"script", "foreignObject"} or any(
            k.split("}")[-1].lower().startswith("on") for k in node.attrib
        ):
            raise ValueError(f"Active content in {path}")
    if "@keyframes" in path.read_text(encoding="utf8") and "prefers-reduced-motion" not in path.read_text(encoding="utf8"):
        raise ValueError(f"Missing motion preference in {path}")


def links(path):
    for href in re.findall(r"\]\(([^)]*)\)", path.read_text(encoding="utf8")):
        url = urlsplit(href)
        if url.scheme == "mailto" and "@" in url.path:
            continue
        target = (path.parent / unquote(url.path)).resolve()
        if url.scheme or url.netloc or not target.is_relative_to(ROOT) or not target.is_file():
            raise ValueError(f"Invalid local link in {path}: {href}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=["svg", "links"])
    if parser.parse_args().mode == "svg":
        paths = list(ROOT.glob("assets/*.svg"))
        for name in ("banner", "data-pipeline", "technology-map", "engineering-dashboard"):
            if ROOT / f"assets/{name}.svg" not in paths:
                raise FileNotFoundError(name)
        for file in paths:
            svg(file)
    else:
        paths = [ROOT / "README.md", *ROOT.glob("docs/*.md")]
        for file in paths:
            links(file)
    print(f"Checked {len(paths)} files")
