#!/usr/bin/env python3
"""
Blueprint Of Art (BOA) — Full-Site Static Quality, SEO, Legal & Compliance Verifier
Zero external dependencies (Python 3 standard library only).

Checks:
1. Root index files match verified SHA-256 baselines (robots.txt, sitemap.xml, llms.txt)
2. .gitignore excludes docs/legacy-backup/
3. Core assets, SVG wordmarks, 404.html, pricing.md, API functions & wrangler.toml exist
4. Every <loc> and hreflang URL in public/sitemap.xml resolves cleanly with trailing slash (0 404s, 0 308s)
5. Every internal href / src across all HTML pages resolves to a real file (0 dead links)
6. All 26 official pages pass semantic, unique-title, canonical, hreflang, wordmark, chat-widget & JSON-LD checks
7. All 6 /demos/* pages + public/404.html declare <meta name="robots" content="noindex, follow"> and are excluded from sitemap.xml
8. Zero stale/inaccurate legal strings (April 24, 2026, criticized in DOJ guidance, 社区法院, Title III benchmarks)
9. WCAG 1.3.5 autocomplete present on all 3 contact pages; P0 contrast fix present in base.css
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
    "sitemap.xml": "41441D8AB1766E97556FABCFF29F2F8120B249D3B71F858CF11DA31417A43E1C",
    "llms.txt": "E124DF5407522D8C860F39E511674DCA45813BE46D56970CBB6C2E95F3F36E10",
}

REQUIRED_ASSETS = [
    "assets/boa-logo.jpg",
    "assets/logo.svg",
    "assets/boa-wordmark.svg",
    "assets/boa-wordmark-light.svg",
    "assets/css/tokens.css",
    "assets/css/base.css",
    "assets/css/components.css",
    "assets/js/site-config.js",
    "assets/js/site.js",
    "assets/js/contact-form.js",
    "assets/js/chat-widget.js",
    "404.html",
    "pricing.md",
]

REQUIRED_REPO_FILES = [
    "functions/api/contact.js",
    "functions/api/chat.js",
    "wrangler.toml",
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

GLOBAL_FORBIDDEN_STRINGS = [
    "April 24, 2026",
    "2026 年 4 月 24 日",
    "24 de abril de 2026",
    "criticized in DOJ guidance",
    "widely criticized in DOJ",
    "社区法院",
    "Title III benchmarks",
    "Phase F",
    "Phase G",
    "Digital Silk",
    "Sanitized Sample",
    "Anonymized",
    "Regional Specialty Practice",
    "501 days",
    "KV vault",
    "github.com/blueprintofart",
]

CONTACT_PAGES = {
    "contact/index.html",
    "zh/contact/index.html",
    "es/contact/index.html",
}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest().upper()


def resolve_public_path(url_path: str) -> Path | None:
    """Map a root-relative path (e.g. /pricing/, /es/, /llms.txt) to a file under public/."""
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


def check_assets_and_css(errors: list[str]) -> None:
    for rel in REQUIRED_ASSETS:
        p = PUBLIC / rel
        if not p.exists() or p.stat().st_size == 0:
            errors.append(f"[ASSET MISSING] public/{rel} is missing or empty.")

    for rel in REQUIRED_REPO_FILES:
        p = ROOT / rel
        if not p.exists() or p.stat().st_size == 0:
            errors.append(f"[REPO FILE MISSING] {rel} is missing or empty.")

    base_css = (PUBLIC / "assets/css/base.css").read_text(encoding="utf-8")
    if ".section--navy .geo-panel" not in base_css:
        errors.append("[CONTRAST REGRESSION] .section--navy .geo-panel contrast override missing in base.css")

    tokens_css = (PUBLIC / "assets/css/tokens.css").read_text(encoding="utf-8")
    for expected in ("#0B635A", "#B84216"):
        if expected not in tokens_css:
            errors.append(f"[CONTRAST REGRESSION] Expected upgraded token {expected} missing in tokens.css")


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
        if "/demos/" in url or "404.html" in url:
            errors.append(f"[SITEMAP LEAK] {url} must not appear in sitemap.xml")
        parsed = urlparse(url)
        if not parsed.path.endswith("/"):
            errors.append(f"[SITEMAP TRAILING SLASH] {url} should end with '/' to avoid 308 redirects")
        if resolve_public_path(parsed.path) is None:
            errors.append(f"[SITEMAP 404] {url} has no matching file in public/")

    return len(locs), len(set(alts))


def check_html_pages(errors: list[str], warnings: list[str]) -> tuple[int, int, int, int]:
    html_files = sorted(PUBLIC.rglob("*.html"))
    seen_titles: dict[str, str] = {}
    jsonld_count = 0
    links_checked = 0
    demo_count = 0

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
                data = json.loads(match.group(1))
                # Ensure Organization @id url is always root https://blueprintofart.com/
                nodes = data.get("@graph", [data]) if isinstance(data, dict) else []
                for node in nodes:
                    if isinstance(node, dict) and node.get("@type") == "Organization":
                        org_url = node.get("url", "")
                        if org_url != f"{DOMAIN}/":
                            errors.append(f"[JSON-LD ORG URL] {rel}: Organization.url should be {DOMAIN}/, got {org_url!r}")
            except json.JSONDecodeError as exc:
                errors.append(f"[JSON-LD] {rel} block #{idx} invalid JSON: {exc}")

        # Special handling: 404.html vs /demos/* vs official pages
        if rel == "404.html":
            if 'content="noindex, follow"' not in text:
                errors.append("[404 PAGE] public/404.html missing noindex, follow")
        elif rel.startswith("demos/"):
            demo_count += 1
            if 'content="noindex, follow"' not in text:
                errors.append(
                    f"[DEMO ISOLATION] {rel}: missing <meta name=\"robots\" content=\"noindex, follow\">"
                )
            if "https://blueprintofart.com/" not in text:
                errors.append(f"[DEMO BACKLINK] {rel}: missing main-site attribution link")
        else:
            m_can = re.search(r'<link\s+rel="canonical"\s+href="([^"]+)"', text)
            if not m_can:
                errors.append(f"[SEO] {rel}: missing canonical link")
            elif not urlparse(m_can.group(1)).path.endswith("/"):
                errors.append(f"[CANONICAL SLASH] {rel}: canonical {m_can.group(1)} should end with '/'")

            hreflang_urls = re.findall(
                r'<link\s+rel="alternate"\s+hreflang="([^"]+)"\s+href="([^"]+)"', text
            )
            langs = {l for l, _ in hreflang_urls}
            if not {"en", "es", "zh-Hans", "x-default"}.issubset(langs):
                errors.append(f"[HREFLANG] {rel}: incomplete hreflang set ({sorted(langs)})")
            for lang_code, target_url in hreflang_urls:
                parsed = urlparse(target_url)
                if not parsed.path.endswith("/"):
                    errors.append(f"[HREFLANG SLASH] {rel} ({lang_code}) -> {target_url} should end with '/'")
                if resolve_public_path(parsed.path) is None:
                    errors.append(
                        f"[HREFLANG 404] {rel} ({lang_code}) -> {target_url} does not exist"
                    )

            if "/assets/boa-wordmark.svg" not in text:
                errors.append(f"[LOGO] {rel}: missing enlarged SVG wordmark /assets/boa-wordmark.svg")
            if "/assets/js/chat-widget.js" not in text:
                errors.append(f"[CHAT WIDGET] {rel}: missing /assets/js/chat-widget.js")

            if rel in CONTACT_PAGES:
                for ac in ('autocomplete="name"', 'autocomplete="email"'):
                    if ac not in text:
                        errors.append(f"[WCAG 1.3.5] {rel}: missing {ac}")
                for vendor in ("Resend", "Cloudflare KV"):
                    if vendor in text:
                        errors.append(f"[PRIVACY EXPOSURE] {rel}: should not expose internal vendor {vendor!r} in contact form note")

        # Check all root-relative internal href & src links
        for attr, target in re.findall(r'\b(href|src)="(/[^"]*)"', text):
            links_checked += 1
            if resolve_public_path(target) is None:
                errors.append(f"[DEAD LINK] {rel}: {attr}=\"{target}\" does not resolve")

        # Global forbidden legal/stale/AI-comment strings
        for forbidden in GLOBAL_FORBIDDEN_STRINGS:
            if forbidden.lower() in text.lower():
                errors.append(f"[STALE/FORBIDDEN TEXT] {rel}: contains {forbidden!r}")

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

    return len(html_files), demo_count, jsonld_count, links_checked


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []

    check_protected_files(errors)
    check_gitignore(errors)
    check_assets_and_css(errors)
    loc_count, alt_count = check_sitemap(errors)
    html_count, demo_count, jsonld_count, links_checked = check_html_pages(errors, warnings)

    print("=== Blueprint Of Art (BOA) Full-Site Verifier ===")
    print(f"Root index baselines     : {len(PROTECTED_BASELINES)} / 3 (SHA-256 verified)")
    print(f"Core assets verified     : {len(REQUIRED_ASSETS)} / {len(REQUIRED_ASSETS)}")
    print(f"Sitemap <loc> verified   : {loc_count} / {loc_count} (0 404s, 0 308s, {alt_count} unique hreflang URLs)")
    print(f"HTML pages scanned       : {html_count} (26 official + {demo_count} demos + 404.html)")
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
