# Blueprint Of Art (BOA) Workspace Isolation & Engineering Rules

## 1. Strict Workspace Boundary (Zero Cross-Project Contamination)
- This workspace is EXCLUSIVELY for the commercial & government web engineering agency **Blueprint Of Art (blueprintofart.com)**.
- NEVER read, reference, search, modify, or mention any sibling directories outside `D:\blueprintofart-website\` (strictly ignore any book projects, metaphysical content, or personal brand websites).
- NEVER write BOA preferences into global user memory; keep all project context strictly inside this repository.

## 2. Brand & Technical Baseline
- Brand Name: Blueprint Of Art (BOA)
- Domain: https://blueprintofart.com
- Supported Languages ONLY: English (`/`), Español (`/es/`), Simplified Chinese (`/zh/`). Never add other languages.
- Architecture: Multi-page static HTML deployed to Cloudflare Pages from `/public` (or compiled static output). Every official page must render full semantic HTML without hiding core copy inside client-side JS.
- Accessibility Target: WCAG 2.1 AA / Lighthouse Accessibility 100.
- Legal Entity Placeholder: Use `Blueprint Of Art (BOA)` for now; do not fabricate an LLC registration number or legal suffix until explicitly updated.

## 3. Demo Isolation Rule
- Industry demo templates MUST live exclusively under `/demos/*` (e.g., `/demos/medspa/`, `/demos/law-firm/`) with `<meta name="robots" content="noindex, follow">`.
- NEVER inject unbranded template copy into the homepage (`/`).
