# Blueprint Of Art (blueprintofart.com) Master Refactoring Specification & Copy Pack

---

# PART 1: 重构任务规范书（Architecture & Engineering Rules）

## 0. 项目目标与底线要求
- 将现有单页站点重构为**顶级美国 B2B 工程与政府合规建站机构**标准的多页静态网站（部署于 Cloudflare Pages，确保所有正式路由均为真实静态 HTML，严禁把正文隐藏在客户端 JS 中）。
- **设计美学**：现代建筑蓝图与瑞士网格风（Architectural Blueprint / Swiss Grid）——高对比度、大留白、清晰排版层级、克制微动效，自身达到 Google Lighthouse Performance / Accessibility / Best Practices / SEO 四项 98+ 分及 WCAG 2.1 AA 零报错。
- **绝对清理项（必须彻底删除）**：
  1. 删除页面中所有重复渲染的副标题、价格锁定声明、政府职责段落和带引号重复句子。
  2. 删除 Hero 区的 `Replay Logo Animation` 按钮；删除顶栏多余的防御性提示弹窗（Reading Aids 若保留，请精简为页脚极简无障碍辅助入口，不要占满首屏顶部视觉焦点）。
  3. 删除 10 种非核心语言，**全站仅保留 3 种语言：`EN | ES | 中文`**，导航右上角使用极简胶囊切换器。
  4. 严禁在主页面各处散落 `(English version controls.)`、`(business tier)` 等防御性括注，统一收口到 `/terms` 页面与定价区底部的轻量细则抽屉中。
  5. **将 5 个行业作品预览（MedSpa、Law Firm、Vet Clinic、Restaurant、Special District）彻底从首页 DOM 剥离**，迁移至独立 `/demos/*` 路由，避免其假文案污染首页 SEO 权重。

## 1. 目标目录与多页路由结构
```text
public/
├── robots.txt              # 已就绪
├── sitemap.xml             # 已就绪
├── llms.txt                # 已就绪
├── index.html              # 首页（核心定位 + 双轨分流：Commercial vs Government）
├── services/index.html     # 4合1工程细节 + "代码级修复 vs 无效悬浮插件"对比表 + 月报脱敏样本卡片
├── government/index.html   # 美国特区与地方政府专区（ADA Title II 2028倒计时、FL §189.069、法定公告托管流、能力说明书打印/下载版）
├── pricing/index.html      # 双 Tab 切换（Commercial Business / Government & Special Districts）+ 精简交互式费用估算器
├── work/index.html         # 作品展厅（网格卡片，展示行业痛点与工程亮点，点击打开独立 /demos/*）
├── faq/index.html          # 完整 16 题双栏吸顶、可按分类筛选的 FAQ 中心（带 FAQPage JSON-LD）
├── insights/index.html     # 合规与 GEO 专栏列表页（预留首批 4 篇长文路由）
├── about/index.html        # 工程哲学、Cloudflare 边缘安全架构、100% 资产归属说明
├── accessibility/index.html# BOA 官网自身 WCAG 2.1 AA 合规声明与公开自审日志（最强自证页）
├── contact/index.html      # 智能分流询盘表单 + 响应 SLA + 官方部门邮箱
├── privacy/index.html      # 隐私政策
├── terms/index.html        # 服务条款（含英文版本管辖说明）
├── es/                     # 西班牙语镜像（index, services, government, pricing, work, faq, contact）
├── zh/                     # 简体中文镜像（index, services, government, pricing, work, faq, contact）
└── demos/                  # 独立全屏演示站（全部加 <meta name="robots" content="noindex, follow">）
    ├── medspa/index.html
    ├── law-firm/index.html
    ├── vet-clinic/index.html
    ├── restaurant/index.html
    └── special-district/index.html
```

## 2. 关键模块重构规范
1. **全局导航与页脚**：
   - 顶栏精简为 6 项：`Services`、`For Government`、`Pricing`、`Work`、`FAQ`、`Insights` + 右侧 `EN | ES | 中文` 切换 + 主按钮 `Request Free Demo`。
   - 页脚采用 4 栏专业机构布局：品牌与官方邮箱 / 核心页面 / 政府与合规（含 `/accessibility` 自证日志入口） / 法律与条款（`/privacy`、`/terms`）。
2. **双栏美化 FAQ 模块（首页精选 6 题，`/faq` 完整 16 题）**：
   - 桌面端左 35% Sticky 固定区：标题 + 分类胶囊筛选（`All` / `Ownership & Pricing` / `ADA & Gov` / `GEO & AI Search` / `Workflow`）+ 轻量人工邮件入口卡。
   - 桌面端右 65%：原生 `<details>`/`<summary>` 语义化手风琴（满足键盘 Tab/Enter/Space 导航与 ARIA 规范），平滑展开动效，`+` 号旋转 45° 变 `×`。
   - 每条回答前 40 词直给客观结论（GEO 友好），方便 AI 引擎直接摘录。
3. **定价页商业/政府解耦**：
   - 顶部提供双轨道切换 Tab：**Commercial Business（Basic $599 / Plus $999 / Pro $1,999）** 与 **Government & Special Districts（Super from $4,999）**，避免低价商业档位稀释政府采购信任感。
4. **独立 `/demos/*` 预览壳子**：
   - 每个演示页拥有独立 HTML，顶部仅悬浮一条 40px 极细预览控制条（返回 `/work`、切换 Desktop / Mobile 390px 视口、预约同款演示按钮）。
   - `<head>` 必须声明 `<meta name="robots" content="noindex, follow">`。
5. **SEO / GEO 技术规范**：
   - 每个正式页面拥有唯一 `<title>`、`<meta name="description">`、`<link rel="canonical">`、Open Graph 标签，以及指向 `en`、`es`、`zh-Hans`、`x-default` 的完整 `hreflang` 标签。
   - 首页注入 `Organization + WebSite + ProfessionalService` JSON-LD；`/faq` 注入 `FAQPage` JSON-LD；所有内页注入 `BreadcrumbList` JSON-LD。

## 3. 上线前强制验收清单
- [ ] 全站任意页面运行 Lighthouse，Performance / Accessibility / Best Practices / SEO 均 >= 95（Accessibility 目标 100）。
- [ ] 首页源代码搜索不到 "Tokyo"、"Ginza"、"Request Case Evaluation" 等演示站残留文本。
- [ ] `/robots.txt`、`/sitemap.xml`、`/llms.txt` 本地与线上均返回 HTTP 200 及正确 MIME 类型。
- [ ] 键盘仅用 `Tab`、`Enter`、`Esc` 可完整操作导航、定价 Tab、FAQ 筛选与表单提交。
- [ ] 三语切换跳转至真实子目录路由且保留当前所在页面上下文（例如从 `/pricing` 切到 `/zh/pricing`）。

---

# PART 2: 首页全站互联 JSON-LD（嵌入 `/` 首页 `<head>`）

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "Organization",
      "@id": "https://blueprintofart.com/#organization",
      "name": "Blueprint Of Art",
      "alternateName": "BOA",
      "url": "https://blueprintofart.com/",
      "logo": {
        "@type": "ImageObject",
        "url": "https://blueprintofart.com/assets/logo.svg"
      },
      "description": "Web engineering, code-level WCAG 2.1 AA accessibility compliance, Generative Engine Optimization (GEO), and statutory managed document publishing for U.S. businesses and special districts.",
      "email": "hello@blueprintofart.com",
      "areaServed": {
        "@type": "Country",
        "name": "United States"
      },
      "knowsLanguage": [
        "en",
        "es",
        "zh-Hans"
      ],
      "contactPoint": [
        {
          "@type": "ContactPoint",
          "contactType": "sales",
          "email": "hello@blueprintofart.com",
          "availableLanguage": [
            "English",
            "Spanish",
            "Chinese"
          ]
        },
        {
          "@type": "ContactPoint",
          "contactType": "customer support",
          "email": "support@blueprintofart.com"
        }
      ],
      "sameAs": [
        "https://github.com/blueprintofart"
      ]
    },
    {
      "@type": "WebSite",
      "@id": "https://blueprintofart.com/#website",
      "url": "https://blueprintofart.com/",
      "name": "Blueprint Of Art (BOA) — Web Engineering, ADA WCAG 2.1 AA & GEO",
      "publisher": {
        "@id": "https://blueprintofart.com/#organization"
      },
      "inLanguage": "en-US"
    },
    {
      "@type": "ProfessionalService",
      "@id": "https://blueprintofart.com/#service",
      "name": "Blueprint Of Art (BOA) Web & Compliance Engineering",
      "provider": {
        "@id": "https://blueprintofart.com/#organization"
      },
      "serviceType": [
        "Website Design and Development",
        "WCAG 2.1 AA Accessibility Remediation",
        "ADA Title II Compliance for Special Districts",
        "Generative Engine Optimization (GEO)",
        "Managed Statutory Document Publishing"
      ],
      "areaServed": "United States",
      "hasOfferCatalog": {
        "@type": "OfferCatalog",
        "name": "BOA Managed Web & Compliance Plans",
        "itemListElement": [
          {
            "@type": "Offer",
            "name": "Basic Entry Showcase Site",
            "price": "599",
            "priceCurrency": "USD",
            "description": "3-5 responsive showcase pages, baseline WCAG 2.1 AA scan, analytics, plus $59/month care."
          },
          {
            "@type": "Offer",
            "name": "Plus Showcase + Core Maintenance",
            "price": "999",
            "priceCurrency": "USD",
            "description": "6-10 responsive pages, WCAG 2.1 AA code remediation and alt-text log, schema markup, monthly data report, plus $99/month care."
          },
          {
            "@type": "Offer",
            "name": "Pro Full 4-in-1 Program",
            "price": "1999",
            "priceCurrency": "USD",
            "description": "Up to 20 custom pages, multilingual switching, full WCAG 2.1 AA remediation logs and re-audits, full GEO with AI citation reports, plus $199/month care."
          },
          {
            "@type": "Offer",
            "name": "Super Government & Special District Fully Managed",
            "price": "4999",
            "priceCurrency": "USD",
            "description": "Multi-department portal, ADA Title II WCAG 2.1 AA compliance, statutory managed publishing for up to 10 newly issued accessible documents per month, plus $499/month care."
          }
        ]
      }
    }
  ]
}
</script>
```

---

# PART 3: 首页（`/`）完整高转化英文正文

## SEO Meta Tags
- **Title:** `Blueprint Of Art (BOA) | Web Engineering, ADA WCAG 2.1 AA & GEO Agency`
- **Meta Description:** `Documented web engineering, code-level WCAG 2.1 AA accessibility, AI-search visibility (GEO), and monthly reporting for U.S. businesses and special districts. 100% client ownership. Price locked at signing.`

## Hero Section
- **Eyebrow:** `U.S. WEB ENGINEERING · WCAG 2.1 AA · AI-SEARCH VISIBILITY (GEO)`
- **H1:** `Websites Engineered to Rank, Comply, and Convert.`
- **Subheadline:** `We build and maintain high-speed websites backed by code-level ADA accessibility, AI-search optimization, and documented monthly reporting — with 100% client ownership and zero renewal hikes.`
- **Primary CTA:** `Request a Free Live Demo` -> `/contact`
- **Secondary CTA:** `Special Districts & Gov Track` -> `/government`
- **Trust Strip (4 Items):**
  - `100% Client-Owned` — Domain, code, and content exportable anytime
  - `WCAG 2.1 AA Standard` — Code-level remediation, never overlay widgets
  - `Price Locked at Signing` — Transparent setup and fixed monthly care
  - `Global Edge Hosting` — Static-first speed and security on Cloudflare

## Section 01: Dual-Track Entry
- **Section Label:** `TWO DEDICATED TRACKS`
- **H2:** `Built for Your Exact Operational Reality`
- **Card 1 — Commercial Businesses (`Basic $599` · `Plus $999` · `Pro $1,999`)**
  - **Headline:** `Grow Visibility & Earn High-Intent Inquiries`
  - **Body:** `For medical practices, law firms, clinics, hospitality brands, and local service companies that need a credible digital storefront, clean Google & AI search presence, and hands-off monthly maintenance.`
  - **Link:** `Explore Commercial Plans →` (`/pricing#commercial`)
- **Card 2 — Special Districts & Local Government (`Super from $4,999`)**
  - **Headline:** `Meet ADA Title II & Statutory Publishing Deadlines`
  - **Body:** `For water, fire, parks, and community special districts preparing for the April 26, 2028 WCAG 2.1 AA compliance mandate, with managed accessible conversion for agendas, minutes, budgets, and audits.`
  - **Link:** `Explore Government Compliance →` (`/government`)

## Section 02: The 4-in-1 Engineering Program
- **Section Label:** `WHAT WE DELIVER`
- **H2:** `Concrete Engineering Deliverables. Never Vague Promises.`
- **01 / Website Architecture & Care:** `Responsive, static-first websites engineered for sub-second loading, clear conversion paths, edge-level security, and scheduled monthly content updates.`
- **02 / Code-Level ADA Accessibility:** `Automated and manual WCAG 2.1 AA audits, direct source-code remediation, dated compliance logs (your evidence chain), and recurring re-audits — without third-party overlay scripts.`
- **03 / GEO (AI-Search Visibility):** `Interconnected JSON-LD schema graphs, machine-readable llms.txt indexing, answer-first content architecture, entity alignment, and monthly AI citation tracking across ChatGPT, Perplexity, and Google AI.`
- **04 / Monthly Executive Reporting:** `Clean analytics integration, verified lead-form routing tests, and concise monthly summaries covering traffic, inquiries, accessibility status, and publishing logs.`

## Section 03: Why BOA Comparison Table
- **Section Label:** `THE BOA STANDARD`
- **H2:** `Why Technical Buyers Choose Engineering Over Templates`

| Evaluation Criteria | Typical Template Agencies | Blueprint Of Art (BOA) |
| :--- | :--- | :--- |
| **Accessibility Approach** | Installs $49/mo JavaScript overlay widgets that fail DOJ scrutiny | Remediates semantic HTML, ARIA, contrast, and keyboard navigation at the code level |
| **Asset Ownership** | Locks design and content inside proprietary builders | 100% client-owned domain, source files, and content — exportable on demand |
| **AI Search Readiness** | Unstructured pages ignored by AI answer engines | Full JSON-LD entity graph, `/llms.txt`, and citation-ready Q&A architecture |
| **Pricing & Accountability** | Annual fee hikes and undocumented "maintenance" | Price locked at signing with dated monthly audit and performance logs |

## Section 04: Selected Work Teaser (Cards linking to `/demos/*`)
- **Section Label:** `INDUSTRY DEMONSTRATIONS`
- **H2:** `Tailored Design Systems Across Five Sectors`
- **Subtext:** `Inspect our unbranded interactive demonstrations in desktop and mobile viewports before committing to a build.`
- **5 Cards:**
  1. `Aesthetic Medicine & MedSpa` (`/demos/medspa`) — Serene editorial pacing, transparent treatment architecture, discreet consultation intake.
  2. `Litigation & Counsel Law Firm` (`/demos/law-firm`) — 3-second practice-area routing, bar admission clarity, structured conflict-check intake.
  3. `Veterinary & Specialty Clinic` (`/demos/vet-clinic`) — Calm visual hierarchy, urgent care triage cues, frictionless appointment requests.
  4. `Independent Hospitality & Dining` (`/demos/restaurant`) — Instant menu readability, mobile-first reservation flow, local schema signals.
  5. `Civic & Special District Portal` (`/demos/special-district`) — WCAG 2.1 AA document repository, 7-day statutory agenda layout, public notice clarity.
- **CTA Link:** `Browse Full Portfolio & Engineering Notes →` (`/work`)

## Section 05: How We Work
- **Section Label:** `FOUR-STEP WORKFLOW`
- **H2:** `From Discovery to Documented Monthly Operations`
- **01. Share Your Scope:** `Send your current URL, service overview, or district publishing requirements. We review everything and respond within one business day.`
- **02. Preview Your Free Demo:** `Before signing a build contract, evaluate a clear visual direction and written technical scope tailored to your sector.`
- **03. Engineer & Remediate:** `We build the production site, resolve WCAG 2.1 AA criteria in source code, configure SEO/GEO schema, and verify form delivery.`
- **04. Launch & Monthly Proof:** `We connect your client-owned domain, go live on global edge infrastructure, and deliver dated accessibility, data, and publishing logs every month.`

## Section 06: Featured FAQ Preview
- **Section Label:** `COMMON QUESTIONS`
- **H2:** `Direct Answers Before You Commit`
- Display the 6 questions marked `[Homepage Featured]` from PART 5.
- **Link:** `Read All 16 Questions in the FAQ Center →` (`/faq`)

## Section 07: Bottom Conversion Band
- **H2:** `Ready for a Website No Auditor or Client Can Fault?`
- **Subtext:** `Request a free unbranded demo or a written compliance and pricing scope. No sales pressure, no vendor lock-in.`
- **Primary CTA:** `Request Your Free Demo` -> `/contact`
- **Direct Contact Line:** `Or email our engineering desk directly at hello@blueprintofart.com`

---

# PART 4: 美国特区与地方政府专区（`/government`）完整英文正文

## SEO Meta Tags
- **Title:** `ADA Title II Websites & Statutory Publishing for Special Districts | Blueprint Of Art`
- **Meta Description:** `WCAG 2.1 AA compliant websites and managed accessible PDF publishing for U.S. special districts ahead of the April 26, 2028 ADA Title II deadline. Transparent pricing from $4,999.`

## Hero Section
- **Eyebrow:** `FOR U.S. SPECIAL DISTRICTS & LOCAL GOVERNMENT ENTITIES`
- **H1:** `ADA Title II Compliance and Statutory Document Publishing — Managed End to End.`
- **Subheadline:** `We engineer WCAG 2.1 AA civic portals and handle ongoing accessible conversion for board agendas, minutes, budgets, and audits — giving district managers documented compliance without overburdening staff.`
- **Primary CTA:** `Request a District Scope & Demo` -> `/contact?track=government`
- **Secondary CTA:** `View Super Tier Pricing` -> `#gov-pricing`

## Section 01: Regulatory Deadlines & Why Overlays Fail
- **Section Label:** `STATUTORY COMPLIANCE BENCHMARK`
- **H2:** `Built for Federal Rulemaking and State Transparency Laws`
- **3 Metric Cards:**
  - **`WCAG 2.1 AA`** — *Federal ADA Title II Technical Standard.* The mandatory web and document accessibility benchmark finalized by the U.S. Department of Justice for state and local government entities.
  - **`April 26, 2028`** — *Primary Special District Deadline.* The federal compliance deadline for most special districts and local public entities serving populations under 50,000.
  - **`7 Days Advance`** — *State Statutory Posting Rules.* Engineered for strict public-notice calendars, including Florida Statutes §189.069 requiring special district meeting agendas to be posted at least 7 days prior to public meetings.
- **Engineering Callout (`Why We Never Sell Accessibility Overlay Widgets`):**
  > Third-party JavaScript overlay toolbars do not make underlying HTML or PDF documents compliant with WCAG 2.1 AA. BOA remediates templates, navigation structures, form labels, color contrast, and newly issued public documents directly — producing a verifiable audit trail your board can present with confidence.

## Section 02: Managed Statutory Publishing Workflow
- **Section Label:** `DOCUMENT PUBLISHING OPERATIONS`
- **H2:** `Send the Source Document. We Handle Accessibility, Posting, and Logging.`
- **4-Step Operational Flow:**
  1. **District Submits Source File:** `Email or upload your approved agenda, minutes, budget, audit, or rate schedule to support@blueprintofart.com.`
  2. **Accessible Conversion:** `We convert the newly issued document into a properly tagged, screen-reader-ready accessible format (HTML or remediated PDF/UA structure).`
  3. **On-Time Statutory Posting:** `We publish the document to the designated public archive ahead of its statutory deadline and verify live rendering across desktop and mobile.`
  4. **Timestamped Publish Log:** `Every posting is recorded in your monthly compliance ledger, establishing continuous evidence of timely public notice and accessibility maintenance.`
- **Clear Division of Responsibility:**
  - **District Responsibility:** `Content accuracy, legal approval of public records, and timely delivery of source documents prior to statutory posting windows.`
  - **BOA Responsibility:** `Fidelity to the approved source file, WCAG 2.1 AA formatting quality, punctual posting, structured archiving, and monthly audit log delivery.`

## Section 03: What Your Board Receives Every Month
- **H2:** `Audit-Ready Documentation for Every Board Packet`
- `Monthly Statutory Publish Log` — Itemized dates, document titles, and live archive URLs.
- `WCAG 2.1 AA Remediation & Scan Report` — Automated and manual verification records across core templates.
- `Public Inquiry & Uptime Summary` — Verification that resident contact forms and public-record links are operating without error.
- `Zero Internal Data Exposure` — Only board-approved public documents are published; private operational files never leave district custody.

## Section 04: Dedicated Government Track Pricing (`#gov-pricing`)
- **Section Label:** `SUPER TIER — FULLY MANAGED GOVERNMENT TRACK`
- **H2:** `Predictable Annual Budgeting With Locked Rates`
- **One-Time Portal Build:** `From $4,999`
- **Ongoing Managed Compliance & Publishing:** `$499 / month` *(Price locked at signing — no surprise renewal escalations)*
- **Included Scope:**
  - Multi-department civic portal engineered to WCAG 2.1 AA
  - Dedicated public document library (Agendas, Minutes, Budgets, Audits, Notices)
  - Accessible conversion & statutory publishing for **up to 10 newly issued documents per month**
  - Monthly WCAG re-audits, remediation logs, and timestamped publish logs
  - Full GEO structured data so residents find accurate board dates and service info via Google and AI search
  - Optional resident Q&A assistant with **Client BYOK (Bring Your Own API Key)** supported at zero agency compute markup
- **Historical Archive Note:** `Government service volume is measured by monthly document publishing cycles rather than commercial website edits. Remediation of pre-existing multi-year historical PDF archives is scoped and quoted transparently as a separate project.`
- **CTA:** `Request Written Board Proposal` -> `/contact?track=government`

---

# PART 5: `/faq` 完整 16 条 GEO 友好型美化英文 FAQ

## Category 1: Ownership, Pricing & Hosting (`ownership`)

**Q1. Do I really own my domain, website code, and content?** `[Homepage Featured]`
Yes — you retain 100% ownership of your domain name, website source code, and all published content at all times. We connect directly to your client-owned registrar and never trap your assets inside proprietary page builders. If you ever choose to transition away, we provide a complete, clean export of your site files with zero exit fees.

**Q2. What does "Price Locked at Signing" guarantee?** `[Homepage Featured]`
Price Locked at Signing means your agreed monthly care rate will never increase due to annual renewals or inflation hikes for the defined scope of your signed agreement. As long as your plan tier remains active, your recurring fee stays fixed, making multi-year budgeting predictable for both businesses and public boards.

**Q3. Where is my website hosted, and how is security handled?**
All BOA websites are deployed on global edge infrastructure powered by Cloudflare Pages using a static-first architecture. Eliminating traditional database-heavy CMS plugins drastically reduces attack surfaces, prevents common vulnerabilities, and delivers consistent sub-second load times with automated SSL encryption.

**Q4. Are there hidden fees for AI features or historical document archives?**
No — every boundary is itemized before you sign. In the Pro tier, the optional AI Q&A assistant includes a 1,000-query monthly cap (with an optional $29/month +1,000-query pack). In the Super tier, Client BYOK (Bring Your Own API Key) is supported with zero agency markup, and multi-year historical PDF archive remediation beyond the 10 newly issued documents/month allowance is quoted separately up front.

## Category 2: ADA Accessibility & Special Districts (`accessibility`)

**Q5. Why isn't an accessibility overlay widget enough for ADA compliance?** `[Homepage Featured]`
Accessibility overlay widgets cannot fix underlying HTML structure, broken keyboard navigation, unlabeled forms, or inaccessible PDF documents, and they are widely criticized in DOJ guidance and legal challenges. BOA performs code-level WCAG 2.1 AA remediation directly in your source code and maintains dated remediation logs that serve as a real compliance evidence chain.

**Q6. When is the ADA Title II WCAG 2.1 AA deadline for U.S. special districts?** `[Homepage Featured]`
Under the U.S. Department of Justice ADA Title II final rule, most special districts and local public entities serving populations under 50,000 must meet WCAG 2.1 AA compliance by April 26, 2028. Larger jurisdictions serving 50,000 or more residents face the earlier April 24, 2026 compliance milestone. Starting early avoids rushed archive remediation and budget spikes.

**Q7. How does Managed Statutory Publishing work for board agendas and PDFs?**
Your district staff simply sends approved source files — such as meeting agendas, minutes, budgets, or annual audits — to our publishing desk. We convert each newly issued document into an accessible format, publish it ahead of your state's statutory deadline (such as Florida §189.069's 7-day advance agenda rule), archive it cleanly, and record the timestamp in your monthly publish log.

**Q8. Does BOA verify content accuracy for government public records?**
No — legal accuracy and board approval of public records always remain the responsibility of the district. BOA is accountable for exact fidelity to the approved source file you submit, WCAG 2.1 AA conversion quality, punctual statutory posting, structured archiving, and maintaining your monthly audit trail.

## Category 3: GEO & AI-Search Visibility (`geo`)

**Q9. What is GEO (Generative Engine Optimization), and how does it differ from SEO?** `[Homepage Featured]`
Traditional SEO focuses on ranking links in Google search results, while GEO optimizes your website so AI answer engines — including ChatGPT, Perplexity, Claude, and Google AI Overviews — accurately understand, trust, and cite your organization. BOA implements both simultaneously so you capture classic search clicks and AI-generated recommendations.

**Q10. What concrete GEO deliverables do we receive?**
We engineer four verifiable layers into your site: interconnected JSON-LD structured data (`Organization`, `Service`, `FAQPage`), a root-level `/llms.txt` machine-readable site index, answer-first semantic Q&A blocks, and consistent cross-platform entity profiles. Pro and Super clients also receive monthly AI citation monitoring reports tracking how answer engines describe their brand.

**Q11. Why did you streamline multilingual support to English, Spanish, and Simplified Chinese?**
Serving U.S. businesses and public districts effectively requires native-grade accuracy rather than machine-translated dropdowns across a dozen unrelated languages. We focus on English, Spanish, and Simplified Chinese using dedicated crawlable URL subdirectories (`/`, `/es/`, `/zh/`) and proper `hreflang` tags, maximizing real audience trust and search rankings.

**Q12. Can BOA guarantee #1 rankings in Google or AI answers?**
No reputable engineering firm can guarantee algorithmic placements owned by Google or OpenAI. Instead, BOA sells verifiable technical execution: clean crawlability, zero-error static HTML, complete structured data graphs, authoritative content architecture, and transparent monthly analytics showing real visibility trends.

## Category 4: Process, Demos & Ongoing Support (`workflow`)

**Q13. Can we see a live demo before signing a contract?** `[Homepage Featured]`
Yes — you can inspect our unbranded industry demonstrations right now in the portfolio showcase, or request a tailored free demo and written project scope tailored to your business or district before making any financial commitment. We respond to all inquiries within one business day.

**Q14. How long does it take to design, remediate, and launch a new website?**
Standard commercial builds (Basic and Plus) typically launch within 1 to 2 weeks once your materials are received. Full 4-in-1 Pro builds take 2 to 3 weeks, and multi-department Super government portals with document library migration typically launch in 3 to 5 weeks depending on board review timelines.

**Q15. How do monthly updates work for businesses vs. government districts?**
Commercial tiers include scheduled routine content updates measured per month (1 edit in Basic, up to 3 in Plus, up to 5 in Pro) for text, image, service, or team changes. The Super government track is measured by statutory document publishing cycles rather than commercial edits, covering accessible conversion and posting for up to 10 newly issued public documents per month.

**Q16. How do we start a project or request a free compliance check?**
Submit your domain and goals through our Contact page or email `hello@blueprintofart.com`. If you already have an active website, we can include a high-level WCAG 2.1 AA and AI-search readiness snapshot alongside your written proposal so you can see exactly where current gaps exist.

---

# PART 6: `/faq` 专属完整 `FAQPage` JSON-LD（嵌入 `/faq/index.html` `<head>`）

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Do I really own my domain, website code, and content?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Yes — you retain 100% ownership of your domain name, website source code, and all published content at all times. We connect directly to your client-owned registrar and never trap your assets inside proprietary page builders. If you ever choose to transition away, we provide a complete, clean export of your site files with zero exit fees."
      }
    },
    {
      "@type": "Question",
      "name": "What does Price Locked at Signing guarantee?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Price Locked at Signing means your agreed monthly care rate will never increase due to annual renewals or inflation hikes for the defined scope of your signed agreement. As long as your plan tier remains active, your recurring fee stays fixed, making multi-year budgeting predictable for both businesses and public boards."
      }
    },
    {
      "@type": "Question",
      "name": "Where is my website hosted, and how is security handled?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "All BOA websites are deployed on global edge infrastructure powered by Cloudflare Pages using a static-first architecture. Eliminating traditional database-heavy CMS plugins drastically reduces attack surfaces, prevents common vulnerabilities, and delivers consistent sub-second load times with automated SSL encryption."
      }
    },
    {
      "@type": "Question",
      "name": "Are there hidden fees for AI features or historical document archives?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "No — every boundary is itemized before you sign. In the Pro tier, the optional AI Q&A assistant includes a 1,000-query monthly cap with an optional $29/month +1,000-query pack. In the Super tier, Client BYOK (Bring Your Own API Key) is supported with zero agency markup, and multi-year historical PDF archive remediation beyond the 10 newly issued documents/month allowance is quoted separately up front."
      }
    },
    {
      "@type": "Question",
      "name": "Why isn't an accessibility overlay widget enough for ADA compliance?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Accessibility overlay widgets cannot fix underlying HTML structure, broken keyboard navigation, unlabeled forms, or inaccessible PDF documents, and they are widely criticized in DOJ guidance and legal challenges. BOA performs code-level WCAG 2.1 AA remediation directly in your source code and maintains dated remediation logs that serve as a real compliance evidence chain."
      }
    },
    {
      "@type": "Question",
      "name": "When is the ADA Title II WCAG 2.1 AA deadline for U.S. special districts?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Under the U.S. Department of Justice ADA Title II final rule, most special districts and local public entities serving populations under 50,000 must meet WCAG 2.1 AA compliance by April 26, 2028. Larger jurisdictions serving 50,000 or more residents face the earlier April 24, 2026 compliance milestone."
      }
    },
    {
      "@type": "Question",
      "name": "How does Managed Statutory Publishing work for board agendas and PDFs?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Your district staff sends approved source files — such as meeting agendas, minutes, budgets, or annual audits — to our publishing desk. We convert each newly issued document into an accessible format, publish it ahead of your state's statutory deadline such as Florida §189.069's 7-day advance agenda rule, archive it cleanly, and record the timestamp in your monthly publish log."
      }
    },
    {
      "@type": "Question",
      "name": "Does BOA verify content accuracy for government public records?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "No — legal accuracy and board approval of public records always remain the responsibility of the district. BOA is accountable for exact fidelity to the approved source file you submit, WCAG 2.1 AA conversion quality, punctual statutory posting, structured archiving, and maintaining your monthly audit trail."
      }
    },
    {
      "@type": "Question",
      "name": "What is GEO (Generative Engine Optimization), and how does it differ from SEO?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Traditional SEO focuses on ranking links in Google search results, while GEO optimizes your website so AI answer engines — including ChatGPT, Perplexity, Claude, and Google AI Overviews — accurately understand, trust, and cite your organization. BOA implements both simultaneously so you capture classic search clicks and AI-generated recommendations."
      }
    },
    {
      "@type": "Question",
      "name": "What concrete GEO deliverables do we receive?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "We engineer four verifiable layers into your site: interconnected JSON-LD structured data, a root-level /llms.txt machine-readable site index, answer-first semantic Q&A blocks, and consistent cross-platform entity profiles. Pro and Super clients also receive monthly AI citation monitoring reports tracking how answer engines describe their brand."
      }
    },
    {
      "@type": "Question",
      "name": "Why did you streamline multilingual support to English, Spanish, and Simplified Chinese?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Serving U.S. businesses and public districts effectively requires native-grade accuracy rather than machine-translated dropdowns across a dozen unrelated languages. We focus on English, Spanish, and Simplified Chinese using dedicated crawlable URL subdirectories and proper hreflang tags, maximizing real audience trust and search rankings."
      }
    },
    {
      "@type": "Question",
      "name": "Can BOA guarantee #1 rankings in Google or AI answers?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "No reputable engineering firm can guarantee algorithmic placements owned by Google or OpenAI. Instead, BOA sells verifiable technical execution: clean crawlability, zero-error static HTML, complete structured data graphs, authoritative content architecture, and transparent monthly analytics showing real visibility trends."
      }
    },
    {
      "@type": "Question",
      "name": "Can we see a live demo before signing a contract?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Yes — you can inspect our unbranded industry demonstrations in the portfolio showcase, or request a tailored free demo and written project scope for your business or district before making any financial commitment. We respond to all inquiries within one business day."
      }
    },
    {
      "@type": "Question",
      "name": "How long does it take to design, remediate, and launch a new website?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Standard commercial builds typically launch within 1 to 2 weeks once your materials are received. Full 4-in-1 Pro builds take 2 to 3 weeks, and multi-department Super government portals with document library migration typically launch in 3 to 5 weeks depending on board review timelines."
      }
    },
    {
      "@type": "Question",
      "name": "How do monthly updates work for businesses vs. government districts?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Commercial tiers include scheduled routine content updates measured per month (1 edit in Basic, up to 3 in Plus, up to 5 in Pro) for text, image, service, or team changes. The Super government track is measured by statutory document publishing cycles, covering accessible conversion and posting for up to 10 newly issued public documents per month."
      }
    },
    {
      "@type": "Question",
      "name": "How do we start a project or request a free compliance check?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Submit your domain and goals through our Contact page or email hello@blueprintofart.com. If you already have an active website, we can include a high-level WCAG 2.1 AA and AI-search readiness snapshot alongside your written proposal."
      }
    }
  ]
}
</script>
```
