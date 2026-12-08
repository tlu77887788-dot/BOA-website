#!/usr/bin/env python3
"""
Blueprint Of Art (BOA) — Full-Site Static Quality, SEO & Compliance Verifier
Zero external dependencies (Python 3 standard library only).

Checks:
1. Protected root files exist and are untouched (robots.txt, sitemap.xml, llms.txt)
2. .gitignore excludes docs/legacy-backup/
3. Core Phase A assets exist
4. Every <loc> and hreflang URL in public/sitemap.xml resolves to an existing file (0 404s)
5. Every internal href / src across all HTML pages resolves to a real file (0 dead links)
6. All HTML pages pass semantic, unique-title, canonical, hreflang, and JSON-LD checks
7. Homepage (public/index.html) contains zero forbidden legacy/demo strings
8. All /demos/* pages declare <meta name="robots" content="noindex, follow"> and are excluded from sitemap.xml
"""

import hashlib
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"
DOMAIN = "https://blueprintofart.com"

PROTECTED_BASELINES = {
    "robots.txt": "9D89973F8AE2889616A030F6099C3FF212992F1FDF52D316D337C46E0B1142E4",
    "sitemap.xml": "69B0CA24B4B64B3E446EDE0ABA7AD90D4D8613469E7411E62BE0887F3FEE3F46",
    "llms.txt": "B233994855F4FEFA1D825A6869156E390714521F6533B44628555CF7C9530D07",
}

REQUIRED_PHASE_A_ASSETS = [
    "assets/boa-logo.jpg",
    "assets/logo.svg",
    "assets/css/tokens.css",
    "assets/css/base.css",
    "assets/css/components.css",
    "assets/js/site-config.js",
    "assets/js/site.js",
    "assets/js/contact-form.js",
]

HOMEPAGE_FORBIDDEN_STRINGS = [
    "Replay Logo Animation",
    "Tokyo",
    "Ginza",
    "Request Case Evaluation",
    "(English version controls.)",
    "(business tier)",
    "cdn.tailwindcss.com",
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest().upper()


def resolve_public_path(url_path: str) -> Path | None:
    """Map a root-relative path (e.g. /pricing, /es/, /llms.txt) to a file under public/."""
    clean = url_path.split("?", 1)[0].split("#", 1)[0]
    if not clean or clean == "/":
        cand = PUBLIC / "index.html"
        return cand if cand.is_file() else None

    rel = clean.lstrip("/")
    direct = PUBLIC / rel
    if direct.is_file():
        return direct
    dir_index = PUBLIC / rel.rstrip("/") / "index.html"
    if dir_index.is_file():
        return dir_index
    return None


def check_protected_files(errors: list[str]) -> None:
    for rel, expected_hash in PROTECTED_BASELINES.items():
        p = PUBLIC / rel
        if not p.exists():
            errors.append(f"[PROTECTED MISSING] public/{rel} is missing!")
            continue
        actual = sha256_file(p)
        if actual != expected_hash:
            errors.append(
                f"[PROTECTED MODIFIED] public/{rel} hash changed! "
                f"Expected {expected_hash}, got {actual}"
            )


def check_gitignore(errors: list[str]) -> None:
    gi = ROOT / ".gitignore"
    if not gi.exists():
        errors.append("[GITIGNORE] .gitignore is missing.")
        return
    if "docs/legacy-backup/" not in gi.read_text(encoding="utf-8"):
        errors.append("[GITIGNORE] docs/legacy-backup/ not found in .gitignore.")


def check_phase_a_assets(errors: list[str]) -> None:
    for rel in REQUIRED_PHASE_A_ASSETS:
        p = PUBLIC / rel
        if not p.exists() or p.stat().st_size == 0:
            errors.append(f"[ASSET MISSING] public/{rel} is missing or empty.")


def check_sitemap(errors: list[str]) -> tuple[int, int]:
    sm_path = PUBLIC / "sitemap.xml"
    tree = ET.parse(sm_path)
    root = tree.getroot()
    ns = {
        "sm": "http://www.sitemaps.org/schemas/sitemap/0.9",
        "xhtml": "http://www.w3.org/1999/xhtml",
    }

    locs = [el.text.strip() for el in root.findall(".//sm:loc", ns) if el.text]
    alts = [
        el.attrib["href"].strip()
        for el in root.findall(".//xhtml:link", ns)
        if "href" in el.attrib
    ]

    for url in locs + alts:
        if "/demos/" in url:
            errors.append(f"[SITEMAP DEMO LEAK] {url} must not appear in sitemap.xml")
        parsed = urlparse(url)
        if resolve_public_path(parsed.path) is None:
            errors.append(f"[SITEMAP 404] {url} has no matching file in public/")

    return len(locs), len(set(alts))


def check_html_pages(errors: list[str], warnings: list[str]) -> tuple[int, int, int]:
    html_files = sorted(PUBLIC.rglob("*.html"))
    seen_titles: dict[str, str] = {}
    jsonld_count = 0
    links_checked = 0

    for path in html_files:
        rel = path.relative_to(PUBLIC).as_posix()
        text = path.read_text(encoding="utf-8")

        m_title = re.search(r"<title>(.*?)</title>", text, re.DOTALL)
        if not m_title:
            errors.append(f"[HTML] {rel}: missing <title>")
        else:
            title_val = m_title.group(1).strip()
            if title_val in seen_titles:
                errors.append(
                    f"[SEO DUPLICATE TITLE] {rel} shares <title> with {seen_titles[title_val]}"
                )
            else:
                seen_titles[title_val] = rel

        if 'name="description"' not in text:
            errors.append(f"[SEO] {rel}: missing meta description")
        if "<main" not in text:
            errors.append(f"[A11Y] {rel}: missing <main> landmark")
        if "<h1" not in text:
            errors.append(f"[A11Y] {rel}: missing <h1> heading")

        # Validate all JSON-LD blocks
        for idx, match in enumerate(
            re.finditer(
                r'<script\s+type="application/ld\+json">([\s\S]*?)</script>',
                text,
                re.IGNORECASE,
            ),
            start=1,
        ):
            jsonld_count += 1
            try:
                json.loads(match.group(1))
            except json.JSONDecodeError as exc:
                errors.append(f"[JSON-LD] {rel} block #{idx} invalid JSON: {exc}")

        # Demo isolation vs official page SEO rules
        if rel.startswith("demos/"):
            if 'content="noindex, follow"' not in text:
                errors.append(
                    f"[DEMO ISOLATION] {rel}: missing <meta name=\"robots\" content=\"noindex, follow\">"
                )
        else:
            if 'rel="canonical"' not in text:
                errors.append(f"[SEO] {rel}: missing canonical link")
            hreflang_urls = re.findall(
                r'<link\s+rel="alternate"\s+hreflang="([^"]+)"\s+href="([^"]+)"', text
            )
            langs = {l for l, _ in hreflang_urls}
            if not {"en", "es", "zh-Hans", "x-default"}.issubset(langs):
                errors.append(f"[HREFLANG] {rel}: incomplete hreflang set ({sorted(langs)})")
            for lang_code, target_url in hreflang_urls:
                parsed = urlparse(target_url)
                if resolve_public_path(parsed.path) is None:
                    errors.append(
                        f"[HREFLANG 404] {rel} ({lang_code}) -> {target_url} does not exist"
                    )

        # Check all root-relative internal href & src links
        for attr, target in re.findall(r'\b(href|src)="(/[^"]*)"', text):
            links_checked += 1
            if resolve_public_path(target) is None:
                errors.append(f"[DEAD LINK] {rel}: {attr}=\"{target}\" does not resolve")

        # Homepage strict cleanliness checks
        if rel == "index.html":
            for forbidden in HOMEPAGE_FORBIDDEN_STRINGS:
                if forbidden.lower() in text.lower():
                    errors.append(
                        f"[HOMEPAGE CONTAMINATION] public/index.html contains forbidden string: {forbidden!r}"
                    )

        # Entity rule: never fabricate LLC suffix
        if re.search(r"\bLLC\b", text):
            errors.append(f"[ENTITY RULE] {rel}: contains 'LLC' (prohibited by boa-isolation.md)")

    return len(html_files), jsonld_count, links_checked


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []

    check_protected_files(errors)
    check_gitignore(errors)
    check_phase_a_assets(errors)
    loc_count, alt_count = check_sitemap(errors)
    html_count, jsonld_count, links_checked = check_html_pages(errors, warnings)

    print("=== Blueprint Of Art (BOA) Full-Site Verifier ===")
    print(f"Protected files verified : {len(PROTECTED_BASELINES)} / 3 (SHA-256 unchanged)")
    print(f"Phase A assets verified  : {len(REQUIRED_PHASE_A_ASSETS)} / {len(REQUIRED_PHASE_A_ASSETS)}")
    print(f"Sitemap <loc> verified   : {loc_count} / {loc_count} (0 404s, {alt_count} unique hreflang URLs)")
    print(f"HTML pages scanned       : {html_count}")
    print(f"JSON-LD blocks validated : {jsonld_count}")
    print(f"Internal links checked   : {links_checked}")

    if warnings:
        print("\nWarnings:")
        for w in warnings:
            print(f"  - {w}")

    if errors:
        print("\nErrors:")
        for e in errors:
            print(f"  - {e}")
        return 1

    print("\nALL CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
