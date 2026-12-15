#!/usr/bin/env python3
"""Generate 5 non-U.S. fictional international concept showcase demos under public/demos/."""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEMOS = ROOT / "public" / "demos"


def demo_shell(
    slug: str,
    title: str,
    desc: str,
    bar_label: str,
    cta_label: str,
    custom_css: str,
    body_html: str,
    footer_cta: str,
) -> str:
    return f"""<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="robots" content="noindex, follow">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <link rel="icon" type="image/svg+xml" href="/assets/logo.svg">
  <link rel="stylesheet" href="/demos/assets/demo-shell.css">
  <style>
{custom_css}
  </style>
</head>
<body>
  <header class="demo-bar" role="banner" aria-label="BOA Demo Preview Controls">
    <div class="demo-bar__left">
      <a class="demo-bar__back" href="/work/">&larr; Back to Work</a>
      <span class="demo-bar__tag">{bar_label}</span>
    </div>
    <div class="demo-bar__viewport" role="group" aria-label="Switch preview viewport">
      <button class="demo-vp-btn" type="button" data-demo-vp="desktop" aria-pressed="true">Desktop</button>
      <button class="demo-vp-btn" type="button" data-demo-vp="mobile" aria-pressed="false">Mobile (390px)</button>
    </div>
    <div class="demo-bar__right">
      <a class="demo-bar__cta" href="/contact/?demo={slug}">{cta_label}</a>
    </div>
  </header>

  <div class="demo-stage" data-demo-stage="desktop">
    <div class="demo-frame">
{body_html}
      <footer class="demo-footnote">
        <strong>Fictional International Concept Showcase</strong> &middot; <a href="https://blueprintofart.com/">Website Design &amp; Compliance by Blueprint Of Art</a> &middot; <a href="/contact/?demo={slug}">{footer_cta} &rarr;</a>
      </footer>
    </div>
  </div>

  <script src="/demos/assets/demo-shell.js" defer></script>
</body>
</html>
"""


def build_all() -> None:
    # 1. Kyoto, Japan — Kamo Roasters & Vessels (Restaurant & Roastery)
    kyoto_css = """    .kr { background: #FAF6F0; color: #1E1916; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; line-height: 1.65; }
    .kr-in { max-width: 1080px; margin: 0 auto; padding: 0 28px; }
    .kr-head { background: #1B1512; color: #FAF6F0; border-bottom: 1px solid rgba(250,246,240,0.12); }
    .kr-head__row { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 16px; padding: 18px 0; }
    .kr-brand { font-family: Georgia, serif; font-size: 16px; letter-spacing: 0.14em; text-transform: uppercase; color: #FAF6F0; text-decoration: none; font-weight: 700; }
    .kr-nav { display: flex; gap: 22px; font-size: 13px; }
    .kr-nav a { color: #E2D9CE; text-decoration: none; }
    .kr-nav a:hover { color: #FFFFFF; text-decoration: underline; }
    .kr-btn { display: inline-flex; align-items: center; justify-content: center; min-height: 44px; padding: 10px 22px; border-radius: 6px; background: #B8421B; color: #FFFFFF; font-size: 13px; font-weight: 700; text-decoration: none; border: 1.5px solid #B8421B; cursor: pointer; }
    .kr-btn:hover { background: #93330F; border-color: #93330F; }
    .kr-btn--ghost { background: transparent; color: #FAF6F0; border-color: rgba(250,246,240,0.45); }
    .kr-hero { background: linear-gradient(135deg, #1B1512 0%, #2C211C 100%); color: #FAF6F0; padding: 64px 0; }
    .kr-hero__grid { display: grid; gap: 36px; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); align-items: center; }
    .kr-kicker { font-size: 12px; letter-spacing: 0.12em; text-transform: uppercase; color: #F5B841; font-weight: 700; margin-bottom: 12px; }
    .kr-hero h1 { font-family: Georgia, serif; font-size: clamp(2rem, 3.8vw, 2.9rem); line-height: 1.15; margin: 0 0 16px; color: #FAF6F0; }
    .kr-hero p { color: #DDD2C5; margin: 0 0 24px; max-width: 52ch; }
    .kr-photo { border-radius: 12px; overflow: hidden; border: 1px solid rgba(250,246,240,0.16); }
    .kr-photo img { display: block; width: 100%; height: 320px; object-fit: cover; }
    .kr-sec { padding: 56px 0; }
    .kr-grid { display: grid; gap: 20px; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); }
    .kr-card { background: #FFFFFF; border: 1px solid #E5DDD2; border-radius: 10px; padding: 24px; }
    .kr-row { display: flex; justify-content: space-between; gap: 12px; padding: 12px 0; border-bottom: 1px solid #EFE9E0; font-size: 14px; }
    .kr-row:last-child { border-bottom: 0; }
    .kr-tag { display: inline-block; margin-left: 6px; padding: 1px 6px; border-radius: 4px; background: #EFE9E0; color: #4A3B32; font-size: 11px; font-weight: 700; }
    .kr-form { display: grid; gap: 12px; max-width: 540px; }
    .kr-form input, .kr-form select { width: 100%; min-height: 44px; padding: 10px 12px; border: 1px solid #C8BEB0; border-radius: 6px; font-size: 14px; background: #FFFFFF; color: #1E1916; }"""

    kyoto_body = """      <div class="kr">
        <header class="kr-head">
          <div class="kr-in kr-head__row">
            <a class="kr-brand" href="#menu">KAMO ROASTERS &middot; KYOTO</a>
            <nav class="kr-nav" aria-label="Kamo Roasters navigation">
              <a href="#menu">Seasonal Menu</a>
              <a href="#craft">Roastery &amp; Ceramics</a>
              <a href="#reserve">Reserve Counter</a>
            </nav>
            <a class="kr-btn" href="#reserve">Book Tasting Table</a>
          </div>
        </header>
        <main>
          <section class="kr-hero">
            <div class="kr-in kr-hero__grid">
              <div>
                <div class="kr-kicker">Nakagyo Ward, Kyoto, Japan &middot; Fictional Concept</div>
                <h1>Small-Batch Roasts, Warm Hearth Plates &amp; Hand-Thrown Vessels.</h1>
                <p>Built with real HTML menus instead of pinched PDF scans—guests read seasonal dishes, allergen labels, and Kyoto counter hours clearly on any phone.</p>
                <div style="display:flex;flex-wrap:wrap;gap:12px;">
                  <a class="kr-btn" href="#reserve">Reserve a Table</a>
                  <a class="kr-btn kr-btn--ghost" href="#menu">View Tonight&rsquo;s Menu</a>
                </div>
              </div>
              <div class="kr-photo">
                <img src="/demos/assets/restaurant-hero.jpg" alt="Warm evening counter dining table with seasonal plates and ceramic tableware">
              </div>
            </div>
          </section>
          <section id="menu" class="kr-sec">
            <div class="kr-in">
              <h2 style="font-family:Georgia,serif;margin:0 0 8px;">Evening Counter &amp; Pour-Over Menu</h2>
              <p style="color:#4A3B32;margin:0 0 24px;">Open Tue&ndash;Sun &middot; 11:00&ndash;21:30 JST &middot; Karasuma Oike Station, Exit 5</p>
              <div class="kr-grid">
                <article class="kr-card">
                  <h3 style="margin:0 0 10px;font-family:Georgia,serif;">Hearth Kitchen</h3>
                  <div class="kr-row"><span><strong>Charred Sea Bream &amp; Yuzu Broth</strong><span class="kr-tag">GF</span></span><strong>&yen;2,800</strong></div>
                  <div class="kr-row"><span><strong>Kyoto Wild Mushroom Buckwheat Noodles</strong><span class="kr-tag">V</span></span><strong>&yen;1,950</strong></div>
                  <div class="kr-row"><span><strong>Smoked Tofu &amp; Roasted Sesame Greens</strong><span class="kr-tag">VG</span></span><strong>&yen;1,400</strong></div>
                </article>
                <article id="craft" class="kr-card">
                  <h3 style="margin:0 0 10px;font-family:Georgia,serif;">Single-Origin Pour-Over</h3>
                  <div class="kr-row"><span><strong>Washed Ethiopia Guji</strong> &middot; Jasmine, Bergamot</span><strong>&yen;850</strong></div>
                  <div class="kr-row"><span><strong>Hojicha &amp; Oat Draft</strong> &middot; Uji First Harvest</span><strong>&yen;780</strong></div>
                  <div class="kr-row"><span><strong>Shigaraki Clay Tasting Cup</strong> &middot; Studio Edition</span><strong>&yen;4,600</strong></div>
                </article>
              </div>
            </div>
          </section>
          <section id="reserve" class="kr-sec" style="background:#F2ECE3;">
            <div class="kr-in">
              <h2 style="font-family:Georgia,serif;margin:0 0 8px;">Reserve the Kyoto Counter</h2>
              <p style="color:#4A3B32;margin:0 0 20px;">Fictional reservation preview for concept inspection only.</p>
              <form class="kr-form" onsubmit="event.preventDefault(); this.querySelector('[data-out]').hidden=false;">
                <input type="text" placeholder="Guest Name (e.g., Kenji Sato)" aria-label="Guest Name" required>
                <select aria-label="Party size"><option>2 Guests · Counter Seating</option><option>4 Guests · Courtyard Table</option></select>
                <button class="kr-btn" type="submit">Preview Reservation Confirmation</button>
                <p data-out hidden style="margin:0;padding:10px 14px;background:#EDF7F5;border:1px solid #B5E0D7;border-radius:6px;color:#0B635A;font-size:13px;font-weight:600;">Demo confirmation displayed. No booking was transmitted.</p>
              </form>
            </div>
          </section>
        </main>
      </div>"""

    (DEMOS / "restaurant" / "index.html").write_text(
        demo_shell(
            "restaurant",
            "Kamo Roasters Kyoto — Hospitality Website Concept | Blueprint Of Art",
            "Fictional international website concept for a Kyoto roastery and seasonal kitchen with accessible HTML menus and fast mobile booking.",
            "Concept Showcase · Kyoto, Japan",
            "Request Similar Website",
            kyoto_css,
            kyoto_body,
            "Request a Hospitality Website Demo",
        ),
        encoding="utf-8",
    )

    # 2. Zürich, Switzerland — Vogel & Partner Architektur (NEW 6th Demo)
    zurich_css = """    .zh-st { background: #F6F5F1; color: #141413; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; line-height: 1.62; }
    .zh-in { max-width: 1100px; margin: 0 auto; padding: 0 28px; }
    .zh-top { border-top: 5px solid #B84216; background: #FFFFFF; border-bottom: 1px solid #DFDDD6; }
    .zh-top__row { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 16px; padding: 18px 0; }
    .zh-brand { font-size: 14px; font-weight: 800; letter-spacing: 0.12em; text-transform: uppercase; color: #141413; text-decoration: none; }
    .zh-nav { display: flex; gap: 22px; font-size: 13px; }
    .zh-nav a { color: #3A3936; text-decoration: none; font-weight: 600; }
    .zh-nav a:hover { color: #B84216; }
    .zh-hero { padding: 64px 0 52px; background: #FFFFFF; border-bottom: 1px solid #DFDDD6; }
    .zh-hero__grid { display: grid; gap: 32px; grid-template-columns: minmax(0, 0.35fr) minmax(0, 1fr); align-items: start; }
    @media (max-width: 720px) { .zh-hero__grid { grid-template-columns: 1fr; } }
    .zh-hero h1 { font-size: clamp(2rem, 3.8vw, 3rem); line-height: 1.12; letter-spacing: -0.025em; margin: 0 0 18px; color: #141413; }
    .zh-btn { display: inline-flex; align-items: center; justify-content: center; min-height: 44px; padding: 10px 22px; background: #141413; color: #FFFFFF; text-decoration: none; font-size: 13px; font-weight: 700; border: 0; cursor: pointer; }
    .zh-btn:hover { background: #B84216; }
    .zh-sec { padding: 54px 0; }
    .zh-ledger { width: 100%; border-collapse: collapse; background: #FFFFFF; border: 1px solid #DFDDD6; font-size: 14px; }
    .zh-ledger th, .zh-ledger td { padding: 14px 16px; border-bottom: 1px solid #E9E7E0; text-align: left; }
    .zh-ledger th { background: #F6F5F1; font-size: 12px; letter-spacing: 0.08em; text-transform: uppercase; color: #4A4945; }"""

    zurich_body = """      <div class="zh-st">
        <header class="zh-top">
          <div class="zh-in zh-top__row">
            <a class="zh-brand" href="#projects">VOGEL &amp; PARTNER ARCHITEKTUR &middot; Z&Uuml;RICH</a>
            <nav class="zh-nav" aria-label="Studio navigation">
              <a href="#projects">Selected Works</a>
              <a href="#practice">Practice</a>
              <a href="#inquire">Commission Inquiry</a>
            </nav>
          </div>
        </header>
        <main>
          <section class="zh-hero">
            <div class="zh-in zh-hero__grid">
              <div style="font-size:12px;font-weight:700;letter-spacing:0.1em;text-transform:uppercase;color:#B84216;">Z&uuml;rich, Switzerland<br><span style="color:#52504A;font-weight:500;">SIA &middot; Timber &amp; Civic Reuse<br>Fictional Concept</span></div>
              <div>
                <h1>Quiet Civic Timber, Adaptive Reuse &amp; Spatial Clarity.</h1>
                <p style="font-family:Georgia,serif;font-size:18px;color:#343330;max-width:54ch;margin:0 0 24px;">Vogel &amp; Partner designs public libraries, cultural pavilions, and residential adaptive-reuse buildings across German- and French-speaking Switzerland.</p>
                <a class="zh-btn" href="#inquire">Schedule Studio Briefing &rarr;</a>
              </div>
            </div>
          </section>
          <section id="projects" class="zh-sec">
            <div class="zh-in">
              <h2 style="margin:0 0 18px;font-size:22px;">Selected Project Archive (2023&ndash;2026)</h2>
              <div style="overflow-x:auto;">
                <table class="zh-ledger">
                  <thead><tr><th>Year</th><th>Project</th><th>Canton / City</th><th>Scope</th><th>Area</th></tr></thead>
                  <tbody>
                    <tr><td>2026</td><td><strong>Limmat Civic Reading Hall</strong></td><td>Z&uuml;rich</td><td>Adaptive Timber Reuse</td><td>2,450 m&sup2;</td></tr>
                    <tr><td>2025</td><td><strong>Basel Botanical Conservatory Wing</strong></td><td>Basel-Stadt</td><td>Passive Glass &amp; Stone</td><td>1,820 m&sup2;</td></tr>
                    <tr><td>2024</td><td><strong>Lake Zug Timber Housing Cooperative</strong></td><td>Zug</td><td>42-Unit Residential</td><td>5,100 m&sup2;</td></tr>
                    <tr><td>2023</td><td><strong>Kunsthalle Winterthur Annex</strong></td><td>Winterthur</td><td>Exhibition Gallery</td><td>1,340 m&sup2;</td></tr>
                  </tbody>
                </table>
              </div>
            </div>
          </section>
          <section id="inquire" class="zh-sec" style="background:#FFFFFF;border-top:1px solid #DFDDD6;">
            <div class="zh-in" id="practice" style="display:grid;gap:28px;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));align-items:start;">
              <div>
                <h2 style="margin:0 0 10px;">Commission &amp; Competition Desk</h2>
                <p style="color:#3A3936;">Talstrasse 84, 8001 Z&uuml;rich &middot; DE / EN / FR briefing documents accepted.</p>
              </div>
              <form style="display:grid;gap:10px;" onsubmit="event.preventDefault(); this.querySelector('[data-out]').hidden=false;">
                <input type="text" placeholder="Your Name or Municipality" aria-label="Your Name" style="min-height:44px;padding:10px 12px;border:1px solid #C6C3BA;font-size:14px;" required>
                <input type="email" placeholder="name@studio-example.ch" aria-label="Email" style="min-height:44px;padding:10px 12px;border:1px solid #C6C3BA;font-size:14px;" required>
                <button class="zh-btn" type="submit">Preview Studio Briefing Request</button>
                <p data-out hidden style="margin:0;padding:10px;background:#EDF7F5;color:#0B635A;font-size:13px;font-weight:600;">Demo preview confirmed. No inquiry was sent.</p>
              </form>
            </div>
          </section>
        </main>
      </div>"""

    (DEMOS / "architecture").mkdir(parents=True, exist_ok=True)
    (DEMOS / "architecture" / "index.html").write_text(
        demo_shell(
            "architecture",
            "Vogel & Partner Zürich — Swiss Architecture Website Concept | BOA",
            "Fictional Swiss architectural studio website concept featuring asymmetric typography, structured project archives, and high-contrast clarity.",
            "Concept Showcase · Zürich, Switzerland",
            "Request Similar Website",
            zurich_css,
            zurich_body,
            "Request a Studio Website Demo",
        ),
        encoding="utf-8",
    )

    # 3. London, UK — Alder & Finch Solicitors
    uk_css = """    .uk { background: #F2F4F8; color: #111C2D; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; line-height: 1.64; }
    .uk-in { max-width: 1080px; margin: 0 auto; padding: 0 28px; }
    .uk-head { background: #111C2D; color: #FFFFFF; border-bottom: 3px solid #8A6B38; }
    .uk-head__row { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 16px; padding: 18px 0; }
    .uk-brand { font-family: Georgia, serif; font-size: 16px; letter-spacing: 0.08em; color: #FFFFFF; text-decoration: none; font-weight: 700; }
    .uk-nav { display: flex; gap: 22px; font-size: 13px; }
    .uk-nav a { color: #D7E1EE; text-decoration: none; }
    .uk-nav a:hover { color: #FFFFFF; text-decoration: underline; }
    .uk-hero { background: #FFFFFF; padding: 58px 0; border-bottom: 1px solid #D5DCE6; }
    .uk-grid { display: grid; gap: 28px; grid-template-columns: repeat(auto-fit, minmax(290px, 1fr)); align-items: center; }
    .uk-hero h1 { font-family: Georgia, serif; font-size: clamp(1.95rem, 3.6vw, 2.75rem); line-height: 1.18; margin: 0 0 14px; color: #111C2D; }
    .uk-btn { display: inline-flex; align-items: center; justify-content: center; min-height: 44px; padding: 10px 22px; background: #111C2D; color: #FFFFFF; border: 0; border-left: 4px solid #8A6B38; font-size: 13px; font-weight: 700; text-decoration: none; cursor: pointer; }
    .uk-btn:hover { background: #1D2E49; }
    .uk-card { background: #FFFFFF; border: 1px solid #D5DCE6; border-top: 3px solid #111C2D; padding: 24px; }"""

    uk_body = """      <div class="uk">
        <header class="uk-head">
          <div class="uk-in uk-head__row">
            <a class="uk-brand" href="#practice">ALDER &amp; FINCH SOLICITORS &middot; LONDON</a>
            <nav class="uk-nav" aria-label="Solicitors navigation">
              <a href="#practice">Practice Areas</a>
              <a href="#credentials">Bar &amp; Courts</a>
              <a href="#intake">Matter Screening</a>
            </nav>
            <a class="uk-btn" style="background:#8A6B38;border-left:0;" href="#intake">Initial Conflict Check</a>
          </div>
        </header>
        <main>
          <section class="uk-hero">
            <div class="uk-in uk-grid">
              <div>
                <div style="font-size:12px;font-weight:700;letter-spacing:0.1em;text-transform:uppercase;color:#6F5328;margin-bottom:10px;">Temple &amp; Moorgate, London, UK &middot; Fictional Concept</div>
                <h1>Commercial Counsel &amp; Cross-Border Dispute Resolution.</h1>
                <p style="color:#34445B;margin:0 0 22px;">Clear practice routing, partner credentials, and structured conflict-check intake built to WCAG 2.1 AA standards for institutional and multilingual clients.</p>
                <a class="uk-btn" href="#intake">Start Matter Screening &rarr;</a>
              </div>
              <div style="border-radius:8px;overflow:hidden;border:1px solid #D5DCE6;">
                <img src="/demos/assets/law-firm-hero.jpg" alt="Quiet wood-paneled legal conference room" style="display:block;width:100%;height:300px;object-fit:cover;">
              </div>
            </div>
          </section>
          <section id="practice" style="padding:52px 0;">
            <div class="uk-in">
              <h2 style="font-family:Georgia,serif;margin:0 0 20px;">Core Practice Groups</h2>
              <div class="uk-grid" id="credentials">
                <article class="uk-card"><h3 style="margin:0 0 8px;">Commercial Contracts &amp; M&amp;A</h3><p style="margin:0;color:#34445B;font-size:14px;">Cross-border acquisitions, joint ventures, and commercial supply agreements across the UK and EU.</p></article>
                <article class="uk-card"><h3 style="margin:0 0 8px;">Arbitration &amp; High Court Disputes</h3><p style="margin:0;color:#34445B;font-size:14px;">LCIA commercial arbitration, shareholder disputes, and international enforcement proceedings.</p></article>
                <article class="uk-card"><h3 style="margin:0 0 8px;">Commercial Property &amp; Estates</h3><p style="margin:0;color:#34445B;font-size:14px;">Central London office leases, development finance, and private cross-border estate structuring.</p></article>
              </div>
            </div>
          </section>
          <section id="intake" style="padding:48px 0;background:#FFFFFF;border-top:1px solid #D5DCE6;">
            <div class="uk-in" style="max-width:600px;">
              <h2 style="font-family:Georgia,serif;margin:0 0 8px;">Confidential Conflict-Check Preview</h2>
              <p style="color:#475569;font-size:14px;margin:0 0 18px;">Fictional legal intake interface. Submitting does not create a solicitor-client relationship.</p>
              <form style="display:grid;gap:12px;" onsubmit="event.preventDefault(); this.querySelector('[data-out]').hidden=false;">
                <input type="text" placeholder="Full Name" aria-label="Full Name" style="min-height:44px;padding:10px 12px;border:1px solid #B8C4D4;font-size:14px;" required>
                <select aria-label="Practice Area" style="min-height:44px;padding:10px 12px;border:1px solid #B8C4D4;font-size:14px;"><option>Commercial Contracts &amp; M&amp;A</option><option>Arbitration &amp; Disputes</option><option>Commercial Property</option></select>
                <button class="uk-btn" type="submit">Preview Screening Submission</button>
                <p data-out hidden style="margin:0;padding:10px 14px;background:#EDF7F5;color:#0B635A;font-size:13px;font-weight:600;">Demo confirmation shown. No confidential details were sent.</p>
              </form>
            </div>
          </section>
        </main>
      </div>"""

    (DEMOS / "law-firm" / "index.html").write_text(
        demo_shell(
            "law-firm",
            "Alder & Finch London — Law Firm Website Concept | Blueprint Of Art",
            "Fictional UK commercial law firm website concept with structured practice routing, multilingual intake, and WCAG 2.1 AA compliance.",
            "Concept Showcase · London, United Kingdom",
            "Request Similar Website",
            uk_css,
            uk_body,
            "Request a Law Firm Website Demo",
        ),
        encoding="utf-8",
    )

    # 4. Singapore — Orchard Lumina Clinic (Clinical Dermatology & MedSpa)
    sg_css = """    .sg { background: #F5F1EB; color: #382C26; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; line-height: 1.66; }
    .sg-in { max-width: 1060px; margin: 0 auto; padding: 0 28px; }
    .sg-head { background: #FAF7F2; border-bottom: 1px solid #DDD2C3; }
    .sg-head__row { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 16px; padding: 18px 0; }
    .sg-brand { font-size: 13px; font-weight: 700; letter-spacing: 0.16em; text-transform: uppercase; color: #382C26; text-decoration: none; }
    .sg-btn { display: inline-flex; align-items: center; justify-content: center; min-height: 44px; padding: 10px 22px; background: #382C26; color: #FAF7F2; border-radius: 6px; font-size: 13px; font-weight: 700; text-decoration: none; border: 0; cursor: pointer; }
    .sg-btn:hover { background: #524038; }
    .sg-hero { padding: 58px 0; }
    .sg-grid { display: grid; gap: 32px; grid-template-columns: repeat(auto-fit, minmax(290px, 1fr)); align-items: center; }
    .sg-hero h1 { font-family: Georgia, serif; font-size: clamp(2rem, 3.6vw, 2.8rem); line-height: 1.16; margin: 0 0 14px; color: #382C26; }
    .sg-ledger { background: #FFFFFF; border: 1px solid #DFD4C4; border-radius: 10px; padding: 24px; }
    .sg-row { display: flex; justify-content: space-between; gap: 12px; padding: 13px 0; border-bottom: 1px solid #EFE8DF; font-size: 14px; }
    .sg-row:last-child { border-bottom: 0; }"""

    sg_body = """      <div class="sg">
        <header class="sg-head">
          <div class="sg-in sg-head__row">
            <a class="sg-brand" href="#fees">ORCHARD LUMINA CLINIC &middot; SINGAPORE</a>
            <div style="display:flex;gap:20px;align-items:center;font-size:13px;">
              <a href="#fees" style="color:#524038;text-decoration:none;">Treatment Fees</a>
              <a href="#book" class="sg-btn">Private Consultation</a>
            </div>
          </div>
        </header>
        <main>
          <section class="sg-hero">
            <div class="sg-in sg-grid">
              <div>
                <div style="font-size:12px;font-weight:700;letter-spacing:0.12em;text-transform:uppercase;color:#745E52;margin-bottom:10px;">Orchard Road, Singapore &middot; Fictional Concept</div>
                <h1>Physician-Led Dermatology with Transparent Fees &amp; Recovery Notes.</h1>
                <p style="color:#524038;margin:0 0 22px;">Calm clinical presentation with upfront treatment schedules in S$, expected downtime, and zero aggressive coupon pop-ups.</p>
                <a class="sg-btn" href="#book">Book Physician Assessment</a>
              </div>
              <div style="border-radius:12px;overflow:hidden;border:1px solid #DDD2C3;">
                <img src="/demos/assets/medspa-hero.jpg" alt="Calm natural-lit clinical consultation room" style="display:block;width:100%;height:310px;object-fit:cover;">
              </div>
            </div>
          </section>
          <section id="fees" style="padding:12px 0 56px;">
            <div class="sg-in">
              <div class="sg-ledger">
                <h2 style="font-family:Georgia,serif;margin:0 0 12px;">Published Fee Schedule (SGD)</h2>
                <div class="sg-row"><span><strong>Doctor Skin Assessment &amp; Digital Imaging</strong> &middot; 35 min, no downtime</span><strong>S$160</strong></div>
                <div class="sg-row"><span><strong>Non-Ablative Fractional Laser</strong> &middot; 24&ndash;48 hr mild redness</span><strong>From S$580</strong></div>
                <div class="sg-row"><span><strong>Targeted Pigment Therapy</strong> &middot; Customized 3-session protocol</span><strong>From S$420</strong></div>
              </div>
            </div>
          </section>
          <section id="book" style="padding:48px 0;background:#FAF7F2;border-top:1px solid #DDD2C3;">
            <div class="sg-in" style="max-width:560px;">
              <h2 style="font-family:Georgia,serif;margin:0 0 8px;">Request a Private Consultation</h2>
              <p style="color:#524038;font-size:14px;margin:0 0 16px;">Fictional Singapore clinic demo for layout evaluation.</p>
              <form style="display:grid;gap:12px;" onsubmit="event.preventDefault(); this.querySelector('[data-out]').hidden=false;">
                <input type="text" placeholder="Patient Name" aria-label="Patient Name" style="min-height:44px;padding:10px 12px;border:1px solid #CBBFAE;border-radius:6px;font-size:14px;" required>
                <select aria-label="Consultation type" style="min-height:44px;padding:10px 12px;border:1px solid #CBBFAE;border-radius:6px;font-size:14px;"><option>Doctor Skin Assessment (S$160)</option><option>Laser &amp; Pigment Review</option></select>
                <button class="sg-btn" type="submit">Preview Booking Request</button>
                <p data-out hidden style="margin:0;padding:10px 14px;background:#EDF7F5;color:#0B635A;font-size:13px;font-weight:600;">Demo confirmation displayed. No booking was recorded.</p>
              </form>
            </div>
          </section>
        </main>
      </div>"""

    (DEMOS / "medspa" / "index.html").write_text(
        demo_shell(
            "medspa",
            "Orchard Lumina Singapore — Clinical MedSpa Concept | Blueprint Of Art",
            "Fictional Singapore dermatology and aesthetic medicine website concept with transparent S$ fee tables and calm high-trust layout.",
            "Concept Showcase · Singapore",
            "Request Similar Website",
            sg_css,
            sg_body,
            "Request a Clinic Website Demo",
        ),
        encoding="utf-8",
    )

    # 5. Toronto, Canada — Harbourfront Vet Specialists
    ca_css = """    .ca { background: #F5FAF8; color: #163E34; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; line-height: 1.64; }
    .ca-in { max-width: 1080px; margin: 0 auto; padding: 0 28px; }
    .ca-head { background: #164A3E; color: #FFFFFF; }
    .ca-head__row { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 14px; padding: 16px 0; }
    .ca-urgent { background: #FEF3C7; color: #78350F; border-bottom: 1px solid #F59E0B; padding: 10px 0; font-size: 13px; font-weight: 700; }
    .ca-hero { padding: 54px 0; background: #FFFFFF; border-bottom: 1px solid #CBE4DB; }
    .ca-grid { display: grid; gap: 28px; grid-template-columns: repeat(auto-fit, minmax(290px, 1fr)); align-items: center; }
    .ca-btn { display: inline-flex; align-items: center; justify-content: center; min-height: 44px; padding: 10px 22px; background: #164A3E; color: #FFFFFF; border-radius: 8px; font-size: 13px; font-weight: 700; text-decoration: none; border: 0; cursor: pointer; }
    .ca-btn:hover { background: #0E352C; }
    .ca-box { background: #FFFFFF; border: 1px solid #CBE4DB; border-radius: 12px; padding: 24px; }"""

    ca_body = """      <div class="ca">
        <div class="ca-urgent">
          <div class="ca-in">Same-Day Urgent Care Open Until 22:00 EST &middot; Queens Quay West, Toronto, ON &middot; Fictional Demo Line: (416) 555-0194</div>
        </div>
        <header class="ca-head">
          <div class="ca-in ca-head__row">
            <a href="#triage" style="color:#FFFFFF;text-decoration:none;font-weight:800;letter-spacing:0.04em;">HARBOURFRONT VET SPECIALISTS &middot; TORONTO</a>
            <a class="ca-btn" style="background:#FFFFFF;color:#164A3E;" href="#book">Book Wellness Visit</a>
          </div>
        </header>
        <main>
          <section class="ca-hero">
            <div class="ca-in ca-grid">
              <div>
                <div style="font-size:12px;font-weight:700;letter-spacing:0.1em;text-transform:uppercase;color:#0B635A;margin-bottom:10px;">Toronto, Ontario, Canada &middot; Fictional Concept</div>
                <h1 style="font-size:clamp(1.95rem,3.6vw,2.75rem);line-height:1.15;margin:0 0 14px;color:#163E34;">Calm Routine Care &amp; Clear Same-Day Urgent Triage.</h1>
                <p style="color:#2D5248;margin:0 0 22px;">Designed so worried pet owners immediately separate routine vaccines from urgent nurse triage without hunting through nested menus.</p>
                <div style="display:flex;flex-wrap:wrap;gap:12px;">
                  <a class="ca-btn" href="#book">Schedule Wellness Exam</a>
                  <a class="ca-btn" style="background:#FEF3C7;color:#78350F;border:1px solid #F59E0B;" href="#triage">Check Urgent Wait Info</a>
                </div>
              </div>
              <div style="border-radius:12px;overflow:hidden;border:1px solid #CBE4DB;">
                <img src="/demos/assets/vet-clinic-hero.jpg" alt="Bright veterinary clinic exam area with friendly care setting" style="display:block;width:100%;height:300px;object-fit:cover;">
              </div>
            </div>
          </section>
          <section id="triage" style="padding:52px 0;">
            <div class="ca-in ca-grid">
              <article class="ca-box">
                <h2 style="margin:0 0 8px;font-size:20px;">Routine Wellness &amp; Dental</h2>
                <p style="color:#2D5248;font-size:14px;margin:0;">Annual exams (C$95), vaccinations, senior bloodwork, and preventive dental care with clear upfront estimates.</p>
              </article>
              <article class="ca-box" style="background:#FFFBEB;border-color:#F59E0B;">
                <h2 style="margin:0 0 8px;font-size:20px;color:#78350F;">Same-Day Urgent Care</h2>
                <p style="color:#78350F;font-size:14px;margin:0;">Direct nurse triage line for sudden illness, minor wounds, or ingestion concerns—walk-in slots updated daily.</p>
              </article>
            </div>
          </section>
          <section id="book" style="padding:48px 0;background:#FFFFFF;border-top:1px solid #CBE4DB;">
            <div class="ca-in" style="max-width:560px;">
              <h2 style="margin:0 0 8px;">Request a Wellness Appointment</h2>
              <p style="color:#2D5248;font-size:14px;margin:0 0 16px;">Fictional Canadian veterinary demo for preview only.</p>
              <form style="display:grid;gap:12px;" onsubmit="event.preventDefault(); this.querySelector('[data-out]').hidden=false;">
                <input type="text" placeholder="Pet &amp; Owner Name" aria-label="Pet and Owner Name" style="min-height:44px;padding:10px 12px;border:1px solid #9FC7BA;border-radius:8px;font-size:14px;" required>
                <select aria-label="Visit type" style="min-height:44px;padding:10px 12px;border:1px solid #9FC7BA;border-radius:8px;font-size:14px;"><option>Annual Wellness Exam (C$95)</option><option>Same-Day Urgent Triage</option></select>
                <button class="ca-btn" type="submit">Preview Appointment Request</button>
                <p data-out hidden style="margin:0;padding:10px 14px;background:#EDF7F5;color:#0B635A;font-size:13px;font-weight:600;">Demo confirmation shown. No appointment was submitted.</p>
              </form>
            </div>
          </section>
        </main>
      </div>"""

    (DEMOS / "vet-clinic" / "index.html").write_text(
        demo_shell(
            "vet-clinic",
            "Harbourfront Vet Toronto — Veterinary Website Concept | Blueprint Of Art",
            "Fictional Toronto veterinary hospital website concept separating routine wellness and same-day urgent care with clear mobile triage.",
            "Concept Showcase · Toronto, Canada",
            "Request Similar Website",
            ca_css,
            ca_body,
            "Request a Veterinary Website Demo",
        ),
        encoding="utf-8",
    )

    print("Generated 5 non-U.S. international concept demos under public/demos/")


if __name__ == "__main__":
    build_all()
