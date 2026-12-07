#!/usr/bin/env python3
"""Collect the checked-in website files for GitHub Pages."""

from pathlib import Path
import shutil
import tempfile


ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "_site"
ROOT_FILES = ("index.html", "404.html", "feed.xml", "robots.txt", "sitemap.xml")


def main() -> None:
    # The checked-in HTML is authoritative. Jekyll source folders are intentionally
    # omitted because several of them publish to the same paths as these files.
    with tempfile.TemporaryDirectory(prefix=".site-build-", dir=ROOT) as temporary:
        stage = Path(temporary)
        for name in ROOT_FILES:
            source = ROOT / name
            if source.is_file():
                shutil.copy2(source, stage / name)

        for source in ROOT.iterdir():
            if not source.is_dir() or source.name.startswith((".", "_")):
                continue
            if source.name in {"assets", "blog", "books"} or (source / "index.html").is_file():
                shutil.copytree(source, stage / source.name)

        legacy_courses = ROOT / "_pages/courses/index.html"
        if legacy_courses.is_file():
            target = stage / "_pages/courses/index.html"
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(legacy_courses, target)

        # GitHub Pages must serve these generated HTML files without rebuilding them.
        (stage / ".nojekyll").touch()
        if OUTPUT.exists():
            if OUTPUT.is_symlink() or not OUTPUT.is_dir():
                raise RuntimeError(f"Refusing to replace unexpected output path: {OUTPUT}")
            shutil.rmtree(OUTPUT)
        shutil.copytree(stage, OUTPUT)

    print(f"Prepared static site at {OUTPUT}")


if __name__ == "__main__":
    main()
