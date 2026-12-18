#!/usr/bin/env python3
"""Generate 7 natural Simplified Chinese static HTML pages under public/zh/."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"
DOMAIN = "https://blueprintofart.com"

ZH_GOV_ENTITIES = (
    "水务、消防、公园与社区服务等美国特别区政府（Special District），"
    "以及中小型市县政府、市警察局、市政法院及其他地方公共机构"
)

ZH_FAQS = [
    ("ownership", "归属与定价", "我的域名、源码和网站内容真的完全属于我自己吗？",
     "是的。域名始终注册在您自己的账号下，整站采用干净标准的 HTML、CSS 与 JavaScript，不会把您绑定在封闭的建站后台里。哪怕以后更换团队，我们也会把全部代码和素材整理打包交给您，不收任何迁出费用。"),
    ("ownership", "归属与定价", "“签约锁价”具体是什么意思？",
     "在双方确认的服务范围内，您签约时定好的月度维护费不会因为续约或通胀悄悄涨价。只要合作继续，账单金额就保持不变，无论是私营企业还是需要年度批预算的公共机构董事会，都很好做长期规划。"),
    ("ownership", "归属与定价", "网站托管在哪里？平时安全和打开速度有保障吗？",
     "我们统一将站点部署在 Cloudflare Pages 全球边缘网络上。相比动辄装十几个插件、依赖后台数据库的传统 CMS，纯静态网站不容易被漏洞攻击，也不用天天担心插件更新把页面搞崩，日常访问轻快稳定，自带自动 SSL 证书。"),
    ("ownership", "归属与定价", "AI 问答或历史 PDF 文档整理会有隐藏收费吗？",
     "不会，每一项边界都会在签约前写进书面说明。Pro 方案里的可选站内问答每月包含 1,000 次额度，超出可按每增加 1,000 次 $29/月 灵活加购；政府 Super 方案支持机构使用自有 API Key（不收中间加价），超出每月 10 份新文档额度的多年存量 PDF 整理会按页数提前单独报价。"),
    ("accessibility", "无障碍与政务", "装一个市面上常见的无障碍悬浮小插件，能满足 ADA 合规要求吗？",
     "不能单靠它。根据美国司法部（DOJ）Subpart H 规定，网站底层页面、键盘焦点顺序、表单标签和公开 PDF 文档本身必须符合 WCAG 2.1 AA 标准，悬浮工具栏并不构成法定免责。2025 年 4 月，美国联邦贸易委员会（FTC，案号 C-4817）已对 accessiBe 处以 100 万美元罚款，禁止其宣称一键悬浮插件可自动达到 WCAG 合规。我们坚持在源代码层面逐项修复并留存清晰的核查记录。"),
    ("accessibility", "无障碍与政务", "美国地方政府与特别区政府的 ADA Title II 合规截止日期分别是哪天？",
     "根据美国司法部（DOJ）2026 年 4 月 20 日发布的临时最终规则（Federal Register 2026-07663）：所有美国特别区政府（Special District，不论人口规模）以及普查总人口不足 5 万人的地方政府实体，WCAG 2.1 AA 截止日期为 2028 年 4 月 26 日；普查总人口达到或超过 5 万人的州及地方政府（以及其下属的市警察局、市政法院等组成部门），截止日期为 2027 年 4 月 26 日。注：规则对特定存档和第三方内容设有例外，本答复仅作技术规划参考，不构成法律意见。"),
    ("accessibility", "无障碍与政务", "公共机构的会议议程和文件托管发布是怎么配合的？",
     "机构工作人员把审核定稿的会议议程、纪要、预算或审计文件发到 support@blueprintofart.com 即可。我们将其整理为无障碍 HTML 或带结构标签的 PDF/UA 文档，按您所在州的法定公告时限上线（例如佛罗里达州法规 §189.069 要求特别区会议议程须在会前至少 7 天发布并保留 1 年；加州 Brown Act 常规会议通常为 72 小时），并按月提供带发布时间的记录摘要。"),
    ("accessibility", "无障碍与政务", "BOA 会审核政府公开文件的法律内容吗？",
     "不会。文件的正文准确性、合法性审批始终由机构自身负责；我们负责严格忠实于您提交的定稿内容，做好无障碍排版转换、按时上线、分类归档并留存发布记录。"),
    ("geo", "搜索与 GEO", "除了 Google SEO，你们说的 GEO（AI 搜索优化）具体做什么？",
     "传统 SEO 帮您在 Google 搜索结果里获得清晰排名，GEO 则是让 ChatGPT、Perplexity、Gemini 和 Google AI Overviews 在回答用户提问时，能够准确读出您的营业时间、服务项目、透明价目或会议日期，而不是张冠李戴。我们把两件事在建站时一并打好底子。"),
    ("geo", "搜索与 GEO", "你们怎么保证 AI 搜索引擎能准确读懂我的网站？",
     "我们不玩虚的概念，只做四件可查验的基础功：手写规范的 Schema.org JSON-LD 结构化数据（Organization、Service、OfferCatalog、FAQPage）、在根目录维护机器可读的 /llms.txt 和 /pricing.md、用清晰易懂的 HTML 排版呈现核心信息（不把菜单或价目塞进模糊图片），并确保全站规范 URL 干净无跳转损耗。"),
    ("geo", "搜索与 GEO", "Pro 方案的多语种网站是怎么实现的？",
     "如果您的客户群同时覆盖英语、西班牙语、中文或其他语种，我们可以为每个语种建立独立可抓取的子目录与规范 hreflang 互指。访客在任意内页切换语言时都会停留在对应页面，不会突然被踢回首页，也不会出现生硬机翻。"),
    ("geo", "搜索与 GEO", "BOA 能承诺把我的网站做到 Google 第一名吗？",
     "任何负责任的团队都不会拍胸脯保证第三方算法排第一。我们能保证的是扎实的工程底子：干净的语义化静态代码、无死链与软 404 的站内结构、完整有效的 JSON-LD 数据以及持续可查的月度数据简报。"),
    ("workflow", "团队与合作", "你们的团队是怎么服务客户的？合作前可以先看效果吗？",
     "BOA 由经验丰富的资深工程师团队亲自接手设计和编码，不设层层传话的销售和外包环节。我们对技术细节极度较真，对客户沟通格外有耐心——无论您对配色、文案还是按钮位置有多少想法，我们都会耐心倾听、把您的项目当成自己的招牌反复打磨。签约前，您可以先浏览我们的多国概念案例库，也可以免费申请贴合您业务的演示方案。"),
    ("workflow", "团队与合作", "做一个网站大概需要多长时间？",
     "资料齐全后，Basic 轻量站约 5–7 个工作日，Plus 核心站约 1–2 周，Pro 全功能多语站约 2–3 周；涉及多部门协作与董事会审阅的政府 Super 门户一般需要 3–5 周。"),
    ("workflow", "团队与合作", "网站上线后的日常修改和维护怎么配合？",
     "商业方案按月包含常规更新额度（Basic 每月 1 次、Plus 最多 3 次、Pro 最多 5 次），想改文字、换图或调营业时间，发邮件到 support@blueprintofart.com 即可，1 个工作日内会有真人工程师跟进处理；政府 Super 方案则按月包含最多 10 份新公开文档的无障碍转换与上线。"),
    ("workflow", "团队与合作", "如果想聊需求或者给现有网站做个免费体检，怎么开始？",
     "直接在联系页留下您的网址和需求，或者点右下角在线助手选择“转人工”，也可以发邮件到 hello@blueprintofart.com。我们的工程师会在 1 个工作日内耐心回复，并附上针对您现状的实用建议。"),
]


def hreflang_urls(slug: str) -> tuple[str, str, str]:
    if slug == "home":
        return f"{DOMAIN}/", f"{DOMAIN}/es/", f"{DOMAIN}/zh/"
    return f"{DOMAIN}/{slug}/", f"{DOMAIN}/es/{slug}/", f"{DOMAIN}/zh/{slug}/"


def render_shell(slug: str, title: str, desc: str, ld_json: str, body_html: str, extra_scripts: str = "", extra_css: str = "") -> str:
    en_url, es_url, zh_url = hreflang_urls(slug)
    en_path = "/" if slug == "home" else f"/{slug}/"
    es_path = "/es/" if slug == "home" else f"/es/{slug}/"
    zh_path = "/zh/" if slug == "home" else f"/zh/{slug}/"

    work_curr = ' aria-current="page"' if slug == "work" else ""
    gov_curr = ' aria-current="page"' if slug == "government" else ""
    pri_curr = ' aria-current="page"' if slug == "pricing" else ""
    cta_curr = ' aria-current="page"' if slug == "contact" else ""

    breadcrumb_html = ""
    if slug != "home":
        crumb_labels = {
            "government": "美国政府与特别区合规",
            "services": "服务与技术标准",
            "pricing": "方案与报价",
            "work": "国际概念案例库",
            "faq": "常见问题",
            "contact": "预约演示与联系",
        }
        breadcrumb_html = f"""
  <nav class="breadcrumb" aria-label="页面路径">
    <div class="container">
      <ol class="breadcrumb__list">
        <li><a href="/zh/">首页</a></li>
        <li aria-current="page">{crumb_labels[slug]}</li>
      </ol>
    </div>
  </nav>"""

    style_block = f"\n  <style>{extra_css}\n  </style>" if extra_css else ""

    return f"""<!DOCTYPE html>
<html lang="zh-Hans" dir="ltr">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <link rel="canonical" href="{zh_url}">
  <link rel="alternate" hreflang="en" href="{en_url}">
  <link rel="alternate" hreflang="es" href="{es_url}">
  <link rel="alternate" hreflang="zh-Hans" href="{zh_url}">
  <link rel="alternate" hreflang="x-default" href="{en_url}">

  <link rel="icon" type="image/svg+xml" href="/assets/logo.svg">

  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap" media="print" onload="this.media='all'">
  <noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap"></noscript>

  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Blueprint Of Art (BOA)">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:url" content="{zh_url}">
  <meta property="og:image" content="{DOMAIN}/assets/boa-logo.jpg">
  <meta property="og:locale" content="zh_CN">
  <meta name="twitter:card" content="summary_large_image">

  <link rel="stylesheet" href="/assets/css/tokens.css">
  <link rel="stylesheet" href="/assets/css/base.css">
  <link rel="stylesheet" href="/assets/css/components.css">{style_block}

  <script type="application/ld+json">
{ld_json}
  </script>
</head>
<body>
  <a class="skip-link" href="#main-content">跳至主要内容</a>

  <header class="site-header">
    <div class="container site-header__inner">
      <a class="site-brand" href="/zh/" aria-label="Blueprint Of Art (BOA) 首页">
        <img class="site-brand__logo" src="/assets/boa-wordmark.svg" alt="Blueprint Of Art (BOA)" width="264" height="56">
      </a>

      <nav class="site-nav" aria-label="主导航">
        <div class="nav-dropdown">
          <button class="nav-dropdown__trigger" type="button" aria-expanded="false">
            <span>核心服务</span>
            <svg class="nav-chevron" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="m4 6 4 4 4-4"/></svg>
          </button>
          <div class="nav-dropdown__menu" role="menu">
            <a class="nav-dropdown__item" href="/zh/services/" role="menuitem"><span class="nav-dropdown__title">商业网站定制</span><span class="nav-dropdown__desc">静态高速架构与省心月度维护</span></a>
            <a class="nav-dropdown__item" href="/zh/services/" role="menuitem"><span class="nav-dropdown__title">源码级 WCAG 2.1 AA</span><span class="nav-dropdown__desc">底层无障碍修复，不靠悬浮插件</span></a>
            <a class="nav-dropdown__item" href="/zh/services/" role="menuitem"><span class="nav-dropdown__title">SEO 与 AI 搜索 (GEO)</span><span class="nav-dropdown__desc">规范 JSON-LD 与 /llms.txt 结构</span></a>
            <a class="nav-dropdown__item" href="/zh/services/" role="menuitem"><span class="nav-dropdown__title">月度维护与简报</span><span class="nav-dropdown__desc">稳定更新与清晰的访问记录</span></a>
          </div>
        </div>

        <a class="site-nav__link" href="/zh/work/"{work_curr}>概念案例</a>
        <a class="site-nav__link" href="/zh/government/"{gov_curr}>政府合规</a>
        <a class="site-nav__link" href="/zh/pricing/"{pri_curr}>方案与报价</a>

        <div class="nav-dropdown">
          <button class="nav-dropdown__trigger" type="button" aria-expanded="false">
            <span>关于我们</span>
            <svg class="nav-chevron" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="m4 6 4 4 4-4"/></svg>
          </button>
          <div class="nav-dropdown__menu" role="menu">
            <a class="nav-dropdown__item" href="/zh/faq/" role="menuitem"><span class="nav-dropdown__title">常见问题 (16 题)</span><span class="nav-dropdown__desc">关于归属、法规与合作流程</span></a>
            <a class="nav-dropdown__item" href="/about/" role="menuitem"><span class="nav-dropdown__title">关于 BOA（英文）</span><span class="nav-dropdown__desc">工程师团队理念与客户资产归属</span></a>
            <a class="nav-dropdown__item" href="/insights/" role="menuitem"><span class="nav-dropdown__title">合规与 GEO 专栏（英文）</span><span class="nav-dropdown__desc">ADA Title II 与搜索实用笔记</span></a>
            <a class="nav-dropdown__item" href="/accessibility/" role="menuitem"><span class="nav-dropdown__title">公开无障碍自查（英文）</span><span class="nav-dropdown__desc">本站实测配色与修复记录</span></a>
          </div>
        </div>
      </nav>

      <div class="site-header__actions">
        <div class="lang-switch" role="navigation" aria-label="语言切换">
          <a class="lang-switch__link" href="{en_path}" hreflang="en" data-locale="en">EN</a>
          <span aria-hidden="true" style="color: var(--boa-border-strong); font-size: 0.75rem;">&middot;</span>
          <a class="lang-switch__link" href="{es_path}" hreflang="es" data-locale="es">ES</a>
          <span aria-hidden="true" style="color: var(--boa-border-strong); font-size: 0.75rem;">&middot;</span>
          <a class="lang-switch__link" href="{zh_path}" hreflang="zh-Hans" data-locale="zh" aria-current="page">中文</a>
        </div>
        <a class="btn btn-primary btn-sm" href="/zh/contact/"{cta_curr}>预约演示</a>
      </div>

      <button class="nav-toggle" type="button" data-nav-toggle aria-expanded="false" aria-controls="mobile-nav-drawer">
        <span>菜单</span>
      </button>
    </div>

    <div id="mobile-nav-drawer" class="mobile-nav" data-mobile-nav hidden>
      <div class="container">
        <nav aria-label="移动端导航">
          <ul class="mobile-nav__list">
            <li><a class="mobile-nav__link" href="/zh/services/">核心服务</a></li>
            <li><a class="mobile-nav__link" href="/zh/work/"{work_curr}>概念案例</a></li>
            <li><a class="mobile-nav__link" href="/zh/government/"{gov_curr}>政府合规</a></li>
            <li><a class="mobile-nav__link" href="/zh/pricing/"{pri_curr}>方案与报价</a></li>
            <li><a class="mobile-nav__link" href="/zh/faq/">常见问题</a></li>
            <li><a class="mobile-nav__link" href="/about/">关于 BOA（英文）</a></li>
            <li><a class="mobile-nav__link" href="/accessibility/">公开无障碍自查（英文）</a></li>
          </ul>
        </nav>
        <div class="mobile-nav__footer">
          <div class="lang-switch" role="navigation" aria-label="移动端语言切换">
            <a class="lang-switch__link" href="{en_path}" hreflang="en" data-locale="en">EN</a>
            <a class="lang-switch__link" href="{es_path}" hreflang="es" data-locale="es">ES</a>
            <a class="lang-switch__link" href="{zh_path}" hreflang="zh-Hans" data-locale="zh" aria-current="page">中文</a>
          </div>
          <a class="btn btn-primary btn-sm" href="/zh/contact/"{cta_curr}>预约演示</a>
        </div>
      </div>
    </div>
  </header>{breadcrumb_html}

  <main id="main-content">
{body_html}
  </main>

  <footer class="site-footer">
    <div class="container">
      <div class="site-footer__grid">
        <div>
          <a class="site-footer__logo-badge" href="/zh/" aria-label="Blueprint Of Art (BOA) 首页">
            <img src="/assets/boa-wordmark-light.svg" alt="Blueprint Of Art (BOA)" width="232" height="49">
          </a>
          <p style="font-size: var(--text-sm); color: #DCE6F2; max-width: 34ch;">面向中小企业与美国地方公共机构的定制网站设计、源码级 WCAG 2.1 AA 无障碍修复、搜索优化与长期维护团队。</p>
          <ul class="site-footer__list" style="margin-top: var(--space-4);">
            <li><a href="mailto:hello@blueprintofart.com">商务与演示：hello@blueprintofart.com</a></li>
            <li><a href="mailto:support@blueprintofart.com">技术支持与发布：support@blueprintofart.com</a></li>
            <li><a href="mailto:billing@blueprintofart.com">账单与协议：billing@blueprintofart.com</a></li>
          </ul>
        </div>

        <div>
          <h2 class="site-footer__heading">网站导航</h2>
          <ul class="site-footer__list">
            <li><a href="/zh/services/">核心服务与标准</a></li>
            <li><a href="/zh/pricing/">方案与报价测算</a></li>
            <li><a href="/zh/work/">国际概念案例库</a></li>
            <li><a href="/zh/faq/">常见问题 (16 题)</a></li>
            <li><a href="/zh/contact/">预约演示与联系</a></li>
            <li><a href="/about/">关于 BOA（英文）</a></li>
          </ul>
        </div>

        <div>
          <h2 class="site-footer__heading">合规与索引</h2>
          <ul class="site-footer__list">
            <li><a href="/zh/government/">美国政府与特别区合规</a></li>
            <li><a href="/zh/government/#gov-pricing">Super 政务托管方案</a></li>
            <li><a href="/accessibility/">公开无障碍自查（英文）</a></li>
            <li><a href="/llms.txt">AI 机器索引 (/llms.txt)</a></li>
            <li><a href="/pricing.md">纯文本价目表 (.md)</a></li>
          </ul>
        </div>

        <div>
          <h2 class="site-footer__heading">条款与语言</h2>
          <ul class="site-footer__list">
            <li><a href="/privacy/">隐私政策（英文）</a></li>
            <li><a href="/terms/">服务条款（以英文版为准）</a></li>
            <li><a href="{en_path}" hreflang="en">English (US)</a></li>
            <li><a href="{es_path}" hreflang="es">Español</a></li>
            <li><a href="{zh_path}" hreflang="zh-Hans">简体中文</a></li>
          </ul>
        </div>
      </div>

      <div class="site-footer__bottom">
        <span>&copy; 2026 Blueprint Of Art (BOA). 保留所有权利 · 域名与源码完全归客户所有。</span>
        <div class="a11y-tools" role="group" aria-label="无障碍阅读辅助">
          <button class="a11y-btn" type="button" data-a11y-toggle="text-lg" aria-pressed="false">放大字号</button>
          <button class="a11y-btn" type="button" data-a11y-toggle="high-contrast" aria-pressed="false">高对比度</button>
        </div>
      </div>
    </div>
  </footer>

  <script src="/assets/js/site-config.js?v=20261216" defer></script>
  <script src="/assets/js/site.js" defer></script>
  <script src="/assets/js/chat-widget.js" defer></script>{extra_scripts}
</body>
</html>
"""


def breadcrumb_ld(name: str, url: str) -> str:
    return json.dumps({
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "首页", "item": f"{DOMAIN}/zh/"},
            {"@type": "ListItem", "position": 2, "name": name, "item": url},
        ],
    }, ensure_ascii=False, indent=2)


def write_page(rel: str, html: str) -> None:
    p = PUBLIC / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(html, encoding="utf-8")


def build_all() -> None:
    # Non-U.S. Fictional International Concept Demos + U.S. Civic Portal
    zh_dual_industries = f"""        <div class="industry-grid-2x2">
          <!-- 1. 日本京都 · 精品烘焙与餐饮（虚构概念） -->
          <article class="industry-card">
            <div class="dual-stage dual-theme--restaurant" aria-hidden="true">
              <div class="dual-desktop">
                <div class="dual-bar" style="background: #140F0D; color: #FBF5EE; border-bottom: 1px solid rgba(251,245,238,0.12);">
                  <span style="font-family: var(--font-serif-editorial); letter-spacing: 0.04em;">KAMO ROASTERS · 京都</span>
                  <span style="background: #B8421B; color: #FFFFFF; padding: 3px 8px; border-radius: 5px; font-size: 0.66rem;">预订吧台</span>
                </div>
                <div class="dual-content">
                  <div style="font-size: 0.68rem; color: #F5B841; font-weight: 700;">日本京都 · 虚构概念站</div>
                  <div style="font-family: var(--font-serif-editorial); font-size: 1.04rem; line-height: 1.3; color: #FBF5EE;">小批量烘焙、炭火简餐与手作陶器。</div>
                  <div style="padding: 0.5rem 0.65rem; border-radius: 7px; background: rgba(251,245,238,0.07); font-size: 0.74rem; display: flex; flex-direction: column; gap: 4px;">
                    <div style="display: flex; justify-content: space-between;"><span>柚子炭烤真鲷 (GF)</span><strong>&yen;2,800</strong></div>
                    <div style="display: flex; justify-content: space-between;"><span>京都野菌荞麦面 (V)</span><strong>&yen;1,950</strong></div>
                  </div>
                </div>
              </div>
              <div class="dual-phone">
                <div class="dual-phone__notch"><span></span></div>
                <div class="dual-phone__body">
                  <strong style="display: block;">京都晚间菜单</strong>
                  <span style="color: #D6C9BE;">清晰过敏原标注<br>手机轻松浏览</span>
                  <span class="dual-phone__btn" style="background: #B8421B; color: #FFFFFF;">预订座位 &rarr;</span>
                </div>
              </div>
            </div>
            <div class="industry-card__meta">
              <h3>日本京都 · 烘焙与餐饮品牌（概念站）</h3>
              <p class="industry-card__impact">用清晰的 HTML 菜品与过敏原标注替代模糊难翻的扫描 PDF，食客在手机上轻松看菜、查营业时间并预订座位。</p>
              <div class="card__footer" style="padding-top: 0;"><a class="inline-link" style="color: #B8421B;" href="/demos/restaurant/">打开京都概念演示 &#8599;</a></div>
            </div>
          </article>

          <!-- 2. 英国伦敦 · 跨境商事律所（虚构概念） -->
          <article class="industry-card">
            <div class="dual-stage dual-theme--law" aria-hidden="true">
              <div class="dual-desktop">
                <div class="dual-bar" style="background: #111C2D; color: #FFFFFF; border-bottom: 2px solid #8A6B38;">
                  <span style="letter-spacing: 0.04em;">ALDER &amp; FINCH · 伦敦</span>
                  <span style="color: #CBD5E1; font-size: 0.66rem;">商事与争议解决</span>
                </div>
                <div class="dual-content">
                  <div style="font-family: var(--font-serif-legal); font-size: 0.98rem; line-height: 1.32; color: #111C2D;">清晰的业务分流与保密案件初筛体验。</div>
                  <div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 5px; font-size: 0.68rem; font-weight: 700;">
                    <div style="padding: 6px; background: #F2F4F8; border-left: 2.5px solid #8A6B38;">商业并购</div>
                    <div style="padding: 6px; background: #F2F4F8; border-left: 2.5px solid #8A6B38;">国际仲裁</div>
                    <div style="padding: 6px; background: #F2F4F8; border-left: 2.5px solid #8A6B38;">商业地产</div>
                  </div>
                  <div style="font-size: 0.72rem; color: #475569;">英国伦敦 · 虚构概念站 · 支持多语种接待</div>
                </div>
              </div>
              <div class="dual-phone">
                <div class="dual-phone__notch"><span></span></div>
                <div class="dual-phone__body">
                  <strong style="display: block; color: #111C2D;">业务领域</strong>
                  <span style="color: #475569;">律师资质清晰<br>利益冲突初筛</span>
                  <span class="dual-phone__btn" style="background: #111C2D; color: #FFFFFF; border-left: 3px solid #8A6B38;">案件初筛 &rarr;</span>
                </div>
              </div>
            </div>
            <div class="industry-card__meta">
              <h3>英国伦敦 · 跨境商事律所（概念站）</h3>
              <p class="industry-card__impact">摒弃满屏晦涩法条堆砌，帮助当事人快速定位业务团队、查看执业背景并完成无障碍在线初筛。</p>
              <div class="card__footer" style="padding-top: 0;"><a class="inline-link" style="color: #111C2D;" href="/demos/law-firm/">打开伦敦概念演示 &#8599;</a></div>
            </div>
          </article>

          <!-- 3. 新加坡 · 皮肤与美学诊所（虚构概念） -->
          <article class="industry-card">
            <div class="dual-stage dual-theme--medspa" aria-hidden="true">
              <div class="dual-desktop">
                <div class="dual-bar" style="background: #FAF7F2; color: #382C26; border-bottom: 1px solid #D7CBB8;">
                  <span style="letter-spacing: 0.1em; font-size: 0.66rem;">ORCHARD LUMINA · 新加坡</span>
                  <span style="background: #382C26; color: #FAF7F2; padding: 3px 8px; border-radius: 4px; font-size: 0.65rem;">私密预约</span>
                </div>
                <div class="dual-content">
                  <div style="font-family: var(--font-serif-editorial); font-size: 1.02rem; line-height: 1.3; color: #382C26;">医师主理皮肤管理，项目费用与恢复期坦诚透明。</div>
                  <div style="padding: 0.5rem 0.65rem; background: #FFFFFF; border: 1px solid #DFD4C4; font-size: 0.74rem; display: flex; flex-direction: column; gap: 4px;">
                    <div style="display: flex; justify-content: space-between;"><span>非剥脱点阵激光 · 24–48h 恢复</span><strong>S$580 起</strong></div>
                    <div style="display: flex; justify-content: space-between;"><span>医师皮肤评估与影像</span><strong>S$160</strong></div>
                  </div>
                </div>
              </div>
              <div class="dual-phone">
                <div class="dual-phone__notch"><span></span></div>
                <div class="dual-phone__body">
                  <strong style="display: block; color: #382C26;">透明价目表</strong>
                  <span style="color: #6B5B51;">无烦人弹窗<br>恢复期说清楚</span>
                  <span class="dual-phone__btn" style="background: #382C26; color: #FAF7F2;">预约面诊</span>
                </div>
              </div>
            </div>
            <div class="industry-card__meta">
              <h3>新加坡 · 皮肤与美学诊所（概念站）</h3>
              <p class="industry-card__impact">不靠浮夸优惠弹窗留客，而是用沉稳的医疗审美、新币透明价目表和真实恢复期说明，自然赢得高信任度患者预约。</p>
              <div class="card__footer" style="padding-top: 0;"><a class="inline-link" style="color: #5C4B42;" href="/demos/medspa/">打开新加坡概念演示 &#8599;</a></div>
            </div>
          </article>

          <!-- 4. 瑞士苏黎世 · 独立建筑事务所（虚构概念） -->
          <article class="industry-card">
            <div class="dual-stage dual-theme--swiss" aria-hidden="true">
              <div class="dual-desktop">
                <div class="dual-bar" style="background: #FFFFFF; color: #141413; border-top: 3px solid #B84216; border-bottom: 1px solid #DFDDD6;">
                  <span style="letter-spacing: 0.08em;">VOGEL &amp; PARTNER · 苏黎世</span>
                  <span style="font-size: 0.66rem; color: #4A4945;">建筑事务所</span>
                </div>
                <div class="dual-content">
                  <div style="font-family: var(--font-display); font-weight: 800; font-size: 0.98rem; line-height: 1.28; color: #141413;">公共木构建筑、空间更新与瑞士网格档案。</div>
                  <div style="padding: 0.5rem 0.65rem; background: #F6F5F1; border: 1px solid #DFDDD6; font-size: 0.72rem; display: flex; flex-direction: column; gap: 4px;">
                    <div style="display: flex; justify-content: space-between;"><span>利马特公共阅览馆</span><strong>2,450 m&sup2;</strong></div>
                    <div style="display: flex; justify-content: space-between;"><span>巴塞尔植物园展厅</span><strong>1,820 m&sup2;</strong></div>
                  </div>
                </div>
              </div>
              <div class="dual-phone">
                <div class="dual-phone__notch"><span></span></div>
                <div class="dual-phone__body">
                  <strong style="display: block; color: #141413;">苏黎世档案</strong>
                  <span style="color: #4A4945;">瑞士克制网格<br>德/英/法简报</span>
                  <span class="dual-phone__btn" style="background: #141413; color: #FFFFFF;">委托咨询 &rarr;</span>
                </div>
              </div>
            </div>
            <div class="industry-card__meta">
              <h3>瑞士苏黎世 · 建筑事务所（概念站）</h3>
              <p class="industry-card__impact">以克制的瑞士非对称留白和清晰的项目清单呈现专业品味；同时在案例页中还提供<a href="/demos/vet-clinic/" style="color: var(--boa-accent); font-weight: 600;">加拿大多伦多动物医院概念站</a>供体验。</p>
              <div class="card__footer" style="padding-top: 0;"><a class="inline-link" style="color: #141413;" href="/demos/architecture/">打开苏黎世概念演示 &#8599;</a></div>
            </div>
          </article>
        </div>

        <!-- 5. 美国特别区与地方公共机构合规模板 -->
        <article class="industry-flagship">
          <div class="dual-stage dual-theme--civic" aria-hidden="true">
            <div class="dual-desktop">
              <div class="dual-bar" style="background: #091D34; color: #FFFFFF;">
                <span>OAK CREEK 美国公共机构门户（概念）</span>
                <span style="background: #ECFDF5; color: #065F46; padding: 2px 7px; border-radius: 999px; font-size: 0.65rem;">&#10003; WCAG 2.1 AA</span>
              </div>
              <div class="dual-content" style="gap: 0.65rem;">
                <div style="display: grid; grid-template-columns: repeat(4, 1fr); gap: 6px; font-size: 0.7rem; font-weight: 700;">
                  <div style="padding: 6px; background: #F4F7FA; border-top: 2.5px solid #0D2847;">会议议程</div>
                  <div style="padding: 6px; background: #F4F7FA; border-top: 2.5px solid #0D2847;">会议纪要</div>
                  <div style="padding: 6px; background: #F4F7FA; border-top: 2.5px solid #0D2847;">财政预算</div>
                  <div style="padding: 6px; background: #F4F7FA; border-top: 2.5px solid #0D2847;">审计报告</div>
                </div>
                <div style="padding: 7px 9px; border-radius: 6px; background: #F8FAFC; border: 1px solid #CBD5E1; font-size: 0.72rem; display: flex; justify-content: space-between; gap: 6px;">
                  <span><strong>董事会例会议程包</strong> · HTML + PDF/UA</span>
                  <strong style="color: #065F46;">无障碍规范 &#10003;</strong>
                </div>
                <div style="padding: 7px 9px; border-radius: 6px; background: #FEF2F2; border-left: 3px solid #B84216; font-size: 0.7rem; color: #7C2D12;">
                  <strong>全站紧急通知条：</strong> 支持停水、天气、警务与道路通告快速发布
                </div>
              </div>
            </div>
            <div class="dual-phone">
              <div class="dual-phone__notch"><span></span></div>
              <div class="dual-phone__body">
                <strong style="display: block; color: #0D2847;">公开政务档案</strong>
                <span style="color: #475569;">议程 &middot; 预算 &middot; 公告<br>WCAG 2.1 AA</span>
                <span class="dual-phone__btn" style="background: #0D2847; color: #FFFFFF;">查阅公开文件</span>
              </div>
            </div>
          </div>

          <div class="industry-flagship__info">
            <span class="eyebrow" style="align-self: flex-start;">美国地方公共机构合规方案</span>
            <h3 style="font-size: var(--text-2xl);">美国特别区与地方政府门户模板</h3>
            <p style="font-size: var(--text-sm); margin-bottom: var(--space-3);">适用范围：{ZH_GOV_ENTITIES}。</p>
            <p>对照 <strong>DOJ 2026 年 4 月 20 日临时最终规则（IFR）</strong>：所有特别区政府及总人口不足 5 万机构期限为 <strong>2028 年 4 月 26 日</strong>；总人口 ≥5 万的市县政府及其下属警察局、市政法院期限为 <strong>2027 年 4 月 26 日</strong>。</p>
            <div class="btn-group" style="margin-top: var(--space-4);">
              <a class="btn btn-navy" href="/zh/government/">查看政府合规方案 &rarr;</a>
              <a class="btn btn-outline" href="/zh/work/">浏览全部 6 套概念演示 &#8599;</a>
            </div>
          </div>
        </article>"""

    # 1. /zh/index.html
    home_ld = json.dumps({
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Organization",
                "@id": f"{DOMAIN}/#organization",
                "name": "Blueprint Of Art",
                "alternateName": "BOA",
                "url": f"{DOMAIN}/",
                "logo": {"@type": "ImageObject", "url": f"{DOMAIN}/assets/boa-logo.jpg"},
                "email": "hello@blueprintofart.com",
                "description": "面向中小企业与美国地方公共机构的定制网站设计、源码级 WCAG 2.1 AA 无障碍合规、SEO/GEO 搜索优化与长期维护服务。",
                "areaServed": {"@type": "Country", "name": "United States"},
                "knowsAbout": [
                    "Website Design",
                    "Custom Website Development",
                    "Website Accessibility Compliance (WCAG 2.1 AA)",
                    "Small Business Websites",
                    "Government Agency Websites",
                    "Managed Website Publishing",
                ],
                "knowsLanguage": ["en", "es", "zh-Hans"],
                "sameAs": [],
            },
            {
                "@type": "WebSite",
                "@id": f"{DOMAIN}/zh/#website",
                "url": f"{DOMAIN}/zh/",
                "name": "Blueprint Of Art (BOA) — 定制网站设计、ADA 无障碍合规与长期维护",
                "publisher": {"@id": f"{DOMAIN}/#organization"},
                "inLanguage": "zh-Hans",
            },
        ],
    }, ensure_ascii=False, indent=2)

    featured_indices = [0, 1, 4, 5, 8, 12]
    featured_faq_html = "\n".join(
        f"""            <details class="faq-item"{' open' if i == 0 else ''}>
              <summary class="faq-item__summary">
                <span>{ZH_FAQS[idx][2]}</span>
                <span class="faq-item__icon" aria-hidden="true"></span>
              </summary>
              <div class="faq-item__answer"><p>{ZH_FAQS[idx][3]}</p></div>
            </details>"""
        for i, idx in enumerate(featured_indices)
    )

    home_body = f"""    <section class="section section--blueprint hero" style="border-bottom: 0;">
      <div class="container">
        <div class="hero-split">
          <div>
            <span class="eyebrow">商业与美国地方政府网站定制 · WCAG 2.1 AA · 长期维护</span>
            <h1>好看、耐看、真正好用的<span class="text-highlight--warm">定制网站。</span></h1>
            <p class="lead">无论是全新建站、老旧网站改版重做还是 WordPress 迁移，我们都由资深工程师手写干净代码，兼顾打开速度、WCAG 2.1 AA 无障碍规范与 Google / AI 搜索可见度。支持先看定制演示或初版效果，满意后再签约付款。</p>
            <div class="btn-group hero__actions">
              <a class="btn btn-primary" href="/zh/contact/">预约免费演示与评估</a>
              <a class="btn btn-outline" href="/zh/pricing/#estimator">查看透明定价与测算</a>
            </div>
          </div>

          <div class="conv-showcase" data-hero-showcase aria-label="BOA 网站架构要点展示">
            <div class="conv-browser">
              <div class="conv-browser__top">
                <div class="conv-browser__dots" aria-hidden="true">
                  <span style="background: #E2866C;"></span><span style="background: #F5B841;"></span><span style="background: #0B635A;"></span>
                </div>
                <div class="conv-pills" role="tablist" aria-label="切换技术模块">
                  <button id="zh-ef-t1" class="conv-pill" type="button" role="tab" aria-selected="true" aria-controls="zh-ef-p1" tabindex="0">轻快静态架构</button>
                  <button id="zh-ef-t2" class="conv-pill" type="button" role="tab" aria-selected="false" aria-controls="zh-ef-p2" tabindex="-1">清晰转化动线</button>
                  <button id="zh-ef-t3" class="conv-pill" type="button" role="tab" aria-selected="false" aria-controls="zh-ef-p3" tabindex="-1">源码合规结构</button>
                </div>
              </div>

              <div id="zh-ef-p1" class="conv-pane" role="tabpanel" aria-labelledby="zh-ef-t1">
                <div class="eff-panel">
                  <div class="eff-panel__head"><span class="eff-badge">Cloudflare Pages 托管</span><span style="font-size: 0.76rem; font-weight: 700; color: var(--boa-ink-muted);">无冗余插件拖慢</span></div>
                  <p style="margin: 0; font-size: 0.94rem; font-weight: 700; color: var(--boa-navy);">手写纯静态页面，稳定轻快、省心省维护</p>
                  <p style="margin: 0; font-size: 0.86rem; color: var(--boa-ink-secondary);">去掉臃肿数据库与动辄崩溃的第三方插件，通过全球边缘节点加载，手机和电脑打开都很利落，自动配备 HTTPS 加密证书。</p>
                  <div style="font-size: 0.78rem; color: var(--boa-ink-muted);">所有源码和域名始终在您自己手里，随时可完整导出。</div>
                </div>
              </div>

              <div id="zh-ef-p2" class="conv-pane" role="tabpanel" aria-labelledby="zh-ef-t2" hidden>
                <div class="eff-panel">
                  <div class="eff-panel__head"><span class="eff-badge" style="background: var(--boa-red-soft); color: var(--boa-red-dark);">围绕访客习惯设计</span><span style="font-size: 0.76rem; font-weight: 700; color: var(--boa-ink-muted);">层次清晰</span></div>
                  <p style="margin: 0; font-size: 0.94rem; font-weight: 700; color: var(--boa-navy);">让访客进站一眼看明白您做什么、怎么联系您</p>
                  <div class="eff-funnel">
                    <div class="eff-funnel-step"><strong>明确主营</strong>首屏讲清核心服务与受众，不绕弯子。</div>
                    <div class="eff-funnel-step" style="border-top-color: var(--boa-red);"><strong>坦诚信任</strong>透明公开价目、资质与真实核查记录。</div>
                    <div class="eff-funnel-step" style="border-top-color: var(--boa-navy);"><strong>顺手行动</strong>预约、留言表单与在线转人工一触可达。</div>
                  </div>
                </div>
              </div>

              <div id="zh-ef-p3" class="conv-pane" role="tabpanel" aria-labelledby="zh-ef-t3" hidden>
                <div class="eff-panel">
                  <div class="eff-panel__head"><span class="eff-badge">底层代码规范</span><span style="font-size: 0.76rem; font-weight: 700; color: var(--boa-ink-muted);">可随时查验</span></div>
                  <div class="eff-code-box">
                    <div><span class="eff-code-key">&lt;html lang=</span><span class="eff-code-val">"zh-Hans"</span><span class="eff-code-key">&gt;</span> · 语义化地标清晰</div>
                    <div><span class="eff-code-key">WCAG 2.1 AA:</span> <span class="eff-code-val">高对比配色 + 完整键盘焦点导航</span></div>
                    <div><span class="eff-code-key">JSON-LD:</span> <span class="eff-code-val">Organization + Service + FAQPage</span></div>
                    <div><span class="eff-code-key">/llms.txt:</span> <span class="eff-code-val">规范机器可读索引与纯文本价目</span></div>
                  </div>
                </div>
              </div>
            </div>
            <div class="conv-metrics" aria-label="核心工程做法">
              <div class="conv-metric"><span class="conv-metric__dot"></span>源码级 WCAG 2.1 AA</div>
              <div class="conv-metric"><span class="conv-metric__dot" style="background: var(--boa-red);"></span>轻量静态架构</div>
              <div class="conv-metric"><span class="conv-metric__dot" style="background: var(--boa-navy);"></span>SEO 与 AI 搜索友好</div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <section class="trust-dual" aria-label="合作原则与工程标准">
      <div class="trust-dual__top">
        <div class="container">
          <div class="trust-dual__metrics">
            <div class="trust-stat"><span class="trust-stat__num tabular-nums">100%</span><p class="trust-stat__text">域名与完整源码完全归客户所有，后期不满意随时可换服务商，免费协助过户移交。</p></div>
            <div class="trust-stat"><span class="trust-stat__num">签约锁价</span><p class="trust-stat__text">既定范围的月度维护费签约即固定，不用担心每年续约涨价。</p></div>
            <div class="trust-stat"><span class="trust-stat__num">1 工作日</span><p class="trust-stat__text">资深工程师亲自耐心回复，把客户的每处细节需求当自己的事来打磨。</p></div>
          </div>
        </div>
      </div>
      <div class="trust-dual__bottom">
        <div class="container">
          <ul class="trust-badges" aria-label="遵循的技术标准">
            <li>按 WCAG 2.1 AA 构建</li><li>对照 DOJ 2027/2028 期限</li><li>Cloudflare 边缘托管</li><li>纯静态 HTML 代码</li><li>Schema.org 结构化数据</li><li>llms.txt 机器可读索引</li>
          </ul>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-header">
          <span class="eyebrow">两大核心方向</span>
          <h2>兼顾商业品牌质感与美国地方政务合规</h2>
        </div>
        <div class="grid-2">
          <article class="card card--accent-top">
            <span class="card__kicker tabular-nums">商业机构 · Basic $599 · Plus $999 · Pro $1,999</span>
            <h3>让好生意配得上体面、耐看、能来询盘的官网</h3>
            <p>适合餐饮烘焙、律师事务所、美学诊所、动物医院、设计事务所与各类本地服务品牌：告别僵硬套版，让 Google 搜索、AI 助手和手机访客都看得明白、信任您。</p>
            <div class="card__footer"><a class="inline-link" href="/zh/pricing/#commercial">查看商业建站方案 &rarr;</a></div>
          </article>
          <article class="card card--red-top card--gov">
            <span class="card__kicker tabular-nums" style="background: var(--boa-red-soft); color: var(--boa-red-dark);">美国地方政府与特别区 · Super $4,999 起</span>
            <h3>稳妥应对 ADA Title II 合规与公开文档托管</h3>
            <p>服务{ZH_GOV_ENTITIES}。依据 2026 年 4 月 20 日 DOJ 临时最终规则，清晰区分 2027 与 2028 两个联邦期限，协助日常公开文档的无障碍转换与准时发布。</p>
            <div class="card__footer"><a class="inline-link" href="/zh/government/">了解政府合规专区 &rarr;</a></div>
          </article>
        </div>
      </div>
    </section>

    <section class="section section--industries">
      <div class="container">
        <div class="section-header">
          <span class="eyebrow eyebrow--warm">非美国虚构国际概念案例库 + 政务模板</span>
          <h2>不同行业与文化语境，各有恰如其分的网页气质</h2>
          <p>以下商业案例均为 BOA 独立创作的非美国虚构国际概念站，用来展示我们根据不同行业量身定制排版、色彩与交互的能力（全部独立隔离，不虚构任何客户背书）。</p>
        </div>
{zh_dual_industries}
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-header" style="margin-bottom: var(--space-5);">
          <span class="eyebrow">四层扎实交付</span>
          <h2>从上线第一天到往后每一年，都有专人照看</h2>
          <p>点击切换查看每一层具体做什么、怎么交付。</p>
        </div>
        <div data-tab-group>
          <div class="process-tabs" role="tablist" aria-label="核心服务模块">
            <button id="zh-pr-t1" class="process-tab" type="button" role="tab" aria-selected="true" aria-controls="zh-pr-p1" tabindex="0">1. 手写静态定制</button>
            <button id="zh-pr-t2" class="process-tab" type="button" role="tab" aria-selected="false" aria-controls="zh-pr-p2" tabindex="-1">2. 源码级无障碍</button>
            <button id="zh-pr-t3" class="process-tab" type="button" role="tab" aria-selected="false" aria-controls="zh-pr-p3" tabindex="-1">3. SEO 与 GEO 基础</button>
            <button id="zh-pr-t4" class="process-tab" type="button" role="tab" aria-selected="false" aria-controls="zh-pr-p4" tabindex="-1">4. 长期维护与更新</button>
          </div>
          <div id="zh-pr-p1" class="process-panel" role="tabpanel" aria-labelledby="zh-pr-t1">
            <div class="process-panel__grid">
              <div>
                <h3>干净手写代码 + 独立多语种结构</h3>
                <p>根据您的业务气质定制布局与色彩，不堆砌花哨拖慢加载的脚本。Pro 与 Super 方案支持按需要扩展多个语言版本，每个语种拥有独立子目录，在任意页面切换都能停留在当前上下文。</p>
                <ul class="check-list" style="margin-bottom: 0;"><li>Basic 约 5–7 个工作日，Plus 1–2 周，Pro 2–3 周交付</li><li>域名与全部源代码 100% 归客户所有</li><li>Cloudflare Pages 托管，自动配备 HTTPS 加密</li></ul>
              </div>
              <div class="process-panel__proof"><span class="mono-label" style="color: var(--boa-accent);">归属透明</span><p style="margin-top: 0.5rem; font-size: var(--text-sm);">您买下的是干干净净、完全属于自己的网站资产，而不是租一个随时可能涨价的封闭模板。</p></div>
            </div>
          </div>
          <div id="zh-pr-p2" class="process-panel" role="tabpanel" aria-labelledby="zh-pr-t2" hidden>
            <div class="process-panel__grid">
              <div>
                <h3>从代码底层做好 WCAG 2.1 AA，不卖悬浮插件</h3>
                <p>从标题层级、颜色对比度、键盘 Tab/Esc 操作到表单自动填充标识逐一核对修复。对于公共机构客户，还包含新发布会议议程与公开文档的无障碍转换与发布记录。</p>
                <ul class="check-list" style="margin-bottom: 0;"><li>自动扫描配合人工键盘与对比度复核</li><li>避免悬浮工具栏合规风险（参考 2025 年 FTC 罚 accessiBe $100 万裁定）</li><li>欢迎查看我们官网自身的 <a href="/accessibility/">公开无障碍自查记录（英文）</a></li></ul>
              </div>
              <div class="process-panel__proof"><span class="mono-label" style="color: var(--boa-accent);">先严要求自己</span><p style="margin-top: 0.5rem; font-size: var(--text-sm);">我们公开记录 blueprintofart.com 自己的每一次核查和修正，客户看得见才踏实。</p></div>
            </div>
          </div>
          <div id="zh-pr-p3" class="process-panel" role="tabpanel" aria-labelledby="zh-pr-t3" hidden>
            <div class="process-panel__grid">
              <div>
                <h3>让 Google 与主流 AI 引擎准确读懂您的业务</h3>
                <p>通过完整的 Schema.org JSON-LD 实体关系、规范的尾斜杠 URL、真实的 404 页面以及根目录 <code>/llms.txt</code> 和 <code>/pricing.md</code>，帮助搜索引擎和 AI 准确引用您的服务、价格与公开通知。</p>
                <ul class="check-list" style="margin-bottom: 0;"><li>规范 Organization / Service / OfferCatalog / FAQPage 数据结构</li><li>完整 sitemap 与 Google Search Console 抓取友好配置</li><li>不画“包排第一”的大饼，只做扎实可查验的技术功底</li></ul>
              </div>
              <div class="process-panel__proof"><span class="mono-label" style="color: var(--boa-accent);">公开样本</span><p style="margin-top: 0.5rem; font-size: var(--text-sm);">您可以打开查看本站的 <a href="/llms.txt">/llms.txt</a> 与 <a href="/pricing.md">/pricing.md</a>。</p></div>
            </div>
          </div>
          <div id="zh-pr-p4" class="process-panel" role="tabpanel" aria-labelledby="zh-pr-t4" hidden>
            <div class="process-panel__grid">
              <div>
                <h3>签约锁价维护，平时改稿找得到人</h3>
                <p>商业版按月提供常规内容更新（1 / 3 / 5 次），政府 Super 版按月托管最多 10 份新公开文档的转换与上线。发邮件就能联系到熟悉您站点的工程师，不用一遍遍解释背景。</p>
                <ul class="check-list" style="margin-bottom: 0;"><li>常规修改发至 support@blueprintofart.com，1 个工作日响应</li><li>定期检查表单投递与页面可访问状态</li><li>清晰易懂的月度访问与更新摘要</li></ul>
              </div>
              <div class="process-panel__proof"><span class="mono-label" style="color: var(--boa-accent);">费用清楚</span><p style="margin-top: 0.5rem; font-size: var(--text-sm);">欢迎使用 <a href="/zh/pricing/#estimator">在线预算测算器</a> 提前算好 1–3 年的总投入。</p></div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <section class="section section--compact section--alt">
      <div class="container">
        <div class="audit-strip">
          <div>
            <span class="eyebrow" style="margin-bottom: var(--space-2);">工程师免费网站体检</span>
            <h2 style="font-size: var(--text-2xl); margin-bottom: 0.35rem;">已有现成网站？帮您看看无障碍与搜索表现。</h2>
            <p style="font-size: var(--text-sm); margin: 0;">留下您的网址，工程师会在 1 个工作日内发一份浅显实在的 WCAG 2.1 AA 与 SEO/GEO 体检建议。</p>
          </div>
          <form class="url-audit-form" action="/zh/contact/" method="get" data-url-audit-form aria-label="输入网址获取免费体检">
            <div class="url-audit-form__row">
              <label class="sr-only" for="zh-strip-url">请输入您现有的网站网址</label>
              <input id="zh-strip-url" class="url-audit-form__input" type="text" name="url" inputmode="url" placeholder="yourwebsite.com">
              <button class="btn btn-primary btn-sm" type="submit">预约免费体检 &rarr;</button>
            </div>
          </form>
        </div>
      </div>
    </section>

    <section class="section section--navy">
      <div class="container">
        <div class="section-header">
          <span class="eyebrow">结构化数据与 AI 搜索示例</span>
          <h2>网页底层写得清楚，Google 和 AI 才不会把您介绍错</h2>
          <p>点击切换查看规范 HTML、JSON-LD 与 <code>/llms.txt</code> 如何帮助不同搜索平台准确读取客户网站的核心信息。</p>
        </div>
        <div class="geo-showcase">
          <div class="geo-tablist" role="tablist" aria-label="搜索与 AI 平台解析示例" data-geo-tabs>
            <button id="zh-geo-t1" class="geo-tab" type="button" role="tab" aria-selected="true" aria-controls="zh-geo-p1" tabindex="0"><span class="geo-tab__icon" aria-hidden="true"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg></span><span><span class="geo-tab__title">Google AI Overviews</span><span class="geo-tab__sub">清晰识别诊所项目与透明费用</span></span></button>
            <button id="zh-geo-t2" class="geo-tab" type="button" role="tab" aria-selected="false" aria-controls="zh-geo-p2" tabindex="-1"><span class="geo-tab__icon" aria-hidden="true"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1"><path d="M21 12a8.5 8.5 0 0 1-12.5 7.5L3 21l1.5-5.5A8.5 8.5 0 1 1 21 12Z"/></svg></span><span><span class="geo-tab__title">ChatGPT Search</span><span class="geo-tab__sub">读懂 HTML 菜单与营业时间</span></span></button>
            <button id="zh-geo-t3" class="geo-tab" type="button" role="tab" aria-selected="false" aria-controls="zh-geo-p3" tabindex="-1"><span class="geo-tab__icon" aria-hidden="true"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1"><path d="M12 3v18M3 12h18M5.6 5.6l12.8 12.8M18.4 5.6 5.6 18.4"/></svg></span><span><span class="geo-tab__title">Perplexity</span><span class="geo-tab__sub">准确索引公共机构会议议程</span></span></button>
            <button id="zh-geo-t4" class="geo-tab" type="button" role="tab" aria-selected="false" aria-controls="zh-geo-p4" tabindex="-1"><span class="geo-tab__icon" aria-hidden="true"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1"><path d="M12 2l2.5 7.5L22 12l-7.5 2.5L12 22l-2.5-7.5L2 12l7.5-2.5L12 2z"/></svg></span><span><span class="geo-tab__title">Gemini</span><span class="geo-tab__sub">多语种子目录准确匹配母语页面</span></span></button>
          </div>
          <div>
            <div id="zh-geo-p1" class="geo-panel" role="tabpanel" aria-labelledby="zh-geo-t1"><span class="geo-panel__badge">Google AI Overviews · 原理示例</span><div class="geo-panel__prompt"><span>“附近哪家皮肤诊所公开项目价格并写清恢复期？”</span></div><p class="geo-panel__answer"><strong>结构化网页的作用：</strong>把诊疗项目、费用区间和恢复说明写成规范 HTML 表格，再配上 <code>Service</code> 和 <code>FAQPage</code> JSON-LD，Google 就能准确摘要真实内容并附上预约页面，而不是漏掉藏在图片里的信息。</p><div class="geo-panel__sources"><span class="geo-source-pill">规范 HTML 表格</span><span class="geo-source-pill">JSON-LD 实体</span><span class="geo-source-pill">WCAG 2.1 AA</span></div></div>
            <div id="zh-geo-p2" class="geo-panel" role="tabpanel" aria-labelledby="zh-geo-t2" hidden><span class="geo-panel__badge">ChatGPT Search · 原理示例</span><div class="geo-panel__prompt"><span>“某家餐厅晚上几点营业？有没有无麸质或素食菜品？”</span></div><p class="geo-panel__answer"><strong>结构化网页的作用：</strong>很多餐厅把菜单做成扫描版 PDF，导致搜索引擎根本读不出来。改用标准 HTML 菜单和过敏原标签后，ChatGPT Search 能清晰读取菜品和营业时段，并把食客带到订座入口。</p><div class="geo-panel__sources"><span class="geo-source-pill">可读 HTML 菜单</span><span class="geo-source-pill">Restaurant Schema</span><span class="geo-source-pill">移动端友好</span></div></div>
            <div id="zh-geo-p3" class="geo-panel" role="tabpanel" aria-labelledby="zh-geo-t3" hidden><span class="geo-panel__badge">Perplexity · 原理示例</span><div class="geo-panel__prompt"><span>“当地水务特别区下一次董事会会议议程在哪里看？”</span></div><p class="geo-panel__answer"><strong>结构化网页的作用：</strong>会议议程在州法定提前期内（例如佛州特别区法规 §189.069 规定的会前至少 7 天）转为带结构标签的 HTML 和 PDF/UA 公开归档，居民和 AI 搜索工具都能轻松找到对应的官方链接。</p><div class="geo-panel__sources"><span class="geo-source-pill">带标签 PDF/UA + HTML</span><span class="geo-source-pill">规范公开档案</span><span class="geo-source-pill">读屏器可读</span></div></div>
            <div id="zh-geo-p4" class="geo-panel" role="tabpanel" aria-labelledby="zh-geo-t4" hidden><span class="geo-panel__badge">Gemini · 原理示例</span><div class="geo-panel__prompt"><span>“寻找支持多语种沟通、专注商业合同与地产纠纷的律师事务所。”</span></div><p class="geo-panel__answer"><strong>结构化网页的作用：</strong>为不同语种建立独立可抓取的子目录（如 <code>/</code>、<code>/es/</code>、<code>/zh/</code>）并做好 <code>hreflang</code> 互指，让 Gemini 按用户提问语言推送准确的母语页面。</p><div class="geo-panel__sources"><span class="geo-source-pill">独立多语种目录</span><span class="geo-source-pill">规范 hreflang</span><span class="geo-source-pill">静态直出</span></div></div>
          </div>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="faq-layout">
          <div class="faq-sidebar">
            <span class="eyebrow">常见问题</span>
            <h2>合作前，把大家最关心的事提前讲清楚</h2>
            <p>涵盖域名源码归属、签约锁价、2027/2028 ADA Title II 法规日期以及日常维护配合方式。</p>
            <div style="margin-top: var(--space-5);"><a class="btn btn-outline" href="/zh/faq/">查看全部 16 个问题 &rarr;</a></div>
          </div>
          <div class="faq-list">
{featured_faq_html}
          </div>
        </div>
      </div>
    </section>

    <section class="section section--alt">
      <div class="container">
        <div class="human-promise">
          <div>
            <span class="eyebrow eyebrow--warm">资深工程团队 · 客户至上</span>
            <h2>技术过硬只是底线，耐心把您的网站打磨到满意才是我们的招牌。</h2>
            <p class="lead" style="margin-bottom: var(--space-4);">在 BOA，您不会遇到催单的销售，也不会被丢进冷冰冰的工单系统。写代码的资深工程师就是和您沟通的人——我们把每一位客户的项目都当成自己的脸面，哪怕是一个字号、一条色差或一次表单逻辑调整，都会耐心听完、认真改好，直到您真正放心满意。</p>
            <div class="btn-group">
              <a class="btn btn-primary" href="/zh/contact/">联系工程师团队</a>
              <a class="btn btn-outline" href="/accessibility/">查看本站无障碍自查（英文）</a>
            </div>
          </div>
          <div class="human-promise__list">
            <div class="human-promise__item"><span class="human-promise__dot" aria-hidden="true">1</span><div><strong style="display: block; color: var(--boa-navy);">资深工程师亲自操刀</strong><span style="font-size: var(--text-sm); color: var(--boa-ink-secondary);">发往 <a href="mailto:hello@blueprintofart.com">hello@blueprintofart.com</a> 的每封邮件都由技术核心成员亲看亲回，不层层转包。</span></div></div>
            <div class="human-promise__item"><span class="human-promise__dot" aria-hidden="true">2</span><div><strong style="display: block; color: var(--boa-navy);">极度耐心、不摆技术架子</strong><span style="font-size: var(--text-sm); color: var(--boa-ink-secondary);">用大白话讲清楚每个方案的利弊，陪您一处一处把设计、无障碍和搜索细节磨顺。</span></div></div>
            <div class="human-promise__item"><span class="human-promise__dot" aria-hidden="true">3</span><div><strong style="display: block; color: var(--boa-navy);">看准方案再合作，100% 资产归您</strong><span style="font-size: var(--text-sm); color: var(--boa-ink-secondary);">1 个工作日内给出清晰建议与透明报价，也可随时点右下角助手先问 AI 或一键转人工。</span></div></div>
          </div>
        </div>
      </div>
    </section>

    <section class="section section--navy">
      <div class="container">
        <div class="cta-band">
          <div>
            <h2>准备做一个省心、耐看、真正能带来客户的官网吗？</h2>
            <p class="lead">欢迎预约免费演示或网站体检，也可以直接点右下角窗口和我们的 AI 助手聊两句，随时一键转接真人工程师。</p>
          </div>
          <div class="btn-group">
            <a class="btn btn-primary" href="/zh/contact/">预约免费演示</a>
            <a class="btn btn-outline-light" href="/zh/pricing/#estimator">在线测算预算</a>
          </div>
        </div>
      </div>
    </section>"""
    write_page("zh/index.html", render_shell(
        "home",
        "Blueprint Of Art (BOA) | 定制网站设计、ADA 无障碍合规与长期维护",
        "由资深工程师团队手写打造的定制网站、源码级 WCAG 2.1 AA 无障碍合规、SEO/GEO 搜索优化与美国地方政务文档托管服务，域名与源码完全归客户所有。",
        home_ld,
        home_body,
    ))

    # 2. /zh/government/index.html
    gov_body = f"""    <section class="section section--blueprint hero">
      <div class="container">
        <div class="hero__content">
          <span class="eyebrow">美国特别区政府与地方公共机构合规专区</span>
          <h1>ADA Title II 无障碍网站与公开文档托管发布。</h1>
          <p class="lead">我们为美国地方公共机构构建符合 WCAG 2.1 AA 的政务门户，并持续负责新发布会议议程、纪要、预算与审计文件的无障碍转换与准时上线，减轻工作人员负担。</p>
          <div class="agency-scope-note" style="max-width: 740px;">
            <strong>适用机构范围：</strong>{ZH_GOV_ENTITIES}。
          </div>
          <div class="btn-group hero__actions no-print">
            <a class="btn btn-primary" href="/zh/contact/?track=government">申请书面方案与演示</a>
            <a class="btn btn-outline" href="#gov-pricing">查看 Super 政务方案</a>
            <button class="btn btn-outline btn-sm" type="button" onclick="window.print()">打印 / 导出董事会报价单</button>
          </div>
        </div>
        <div class="deadline-banner" role="region" aria-label="美国司法部 ADA Title II 法规期限">
          <div class="deadline-banner__meta">
            <span class="mono-label" style="color: var(--boa-red);">DOJ 2026-04-20 临时最终规则（Federal Register 2026-07663）</span>
            <strong style="color: var(--boa-navy);">特别区及总人口 &lt;5 万机构：2028 年 4 月 26 日 &middot; 总人口 &ge;5 万辖区：2027 年 4 月 26 日</strong>
          </div>
          <span class="deadline-banner__count tabular-nums" data-ada-countdown data-template="距 2028 节点还剩 {{days}} 天">目标：2028-04-26</span>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-header">
          <span class="eyebrow">联邦规则与州公开会议法核对</span>
          <h2>准确对照联邦合规期限与各州公告要求</h2>
        </div>
        <div class="grid-3">
          <article class="metric-card"><p class="metric-card__value">WCAG 2.1 AA</p><span class="metric-card__label">联邦 ADA Title II 技术标准</span><p>美国司法部 28 CFR Part 35 Subpart H 针对州与地方政府网站及公开电子文档确立的技术基准（规则对特定历史存档与第三方内容设有例外）。</p></article>
          <article class="metric-card"><p class="metric-card__value tabular-nums">2027 与 2028</p><span class="metric-card__label">两档法定截止日期（DOJ 2026 IFR）</span><p><strong>2028 年 4 月 26 日</strong>适用于所有独立特别区政府（不论人口）及普查总人口不足 5 万的实体；<strong>2027 年 4 月 26 日</strong>适用于总人口 &ge;5 万的市县政府及其下属市警察局、市政法院等组成部门。</p></article>
          <article class="metric-card"><p class="metric-card__value">各州不同</p><span class="metric-card__label">示例：佛州 §189.069 议程 7 天规则</span><p>各州公开会议法时限不同。以佛罗里达州法规 §189.069 为例，特别区<strong>会议议程</strong>须在会前至少 7 天上网并保留 1 年（预算另依 §189.016 执行；加州 Brown Act 常规会议一般为 72 小时）。</p></article>
        </div>
        <aside class="callout-box">
          <h3 class="callout-box__title">为什么我们从源码修复，而不卖无障碍悬浮小插件</h3>
          <p>根据 DOJ Subpart H，网页模板、键盘交互、表单与公开 PDF 文档底层本身必须达到 WCAG 2.1 AA，加装悬浮工具栏不构成法定免责。2025 年 4 月，美国联邦贸易委员会（FTC，案号 C-4817）已对 accessiBe 罚款 100 万美元，禁止其宣称一键悬浮插件可自动实现合规。我们直接修复源码并留存核查记录。<em>注：本页信息截至 2026 年 4 月 IFR 更新，仅作技术规划参考，不构成法律意见。</em></p>
        </aside>
      </div>
    </section>

    <section id="gov-pricing" class="section section--pricing">
      <div class="container">
        <article class="pricing-card pricing-card--featured">
          <div class="grid-2" style="grid-template-columns: minmax(0, 0.85fr) minmax(0, 1.35fr); align-items: start;">
            <div>
              <div class="plan-meta-row">
                <span class="badge-pill badge-pill--red" style="margin-bottom: 0;">Super 政务全托管方案</span>
                <span class="plan-timeline">预计 3–5 周</span>
              </div>
              <h2>Super — 美国特别区与地方政府门户</h2>
              <p class="pricing-card__price tabular-nums">$4,999 起 <span style="font-size: var(--text-sm); font-weight: 500; color: var(--boa-ink-muted);">一次性门户建设</span></p>
              <p class="pricing-card__monthly tabular-nums">$499 / 月 — 签约锁价，续约不暗涨</p>
              <div class="agency-scope-note"><strong>适用机构：</strong>{ZH_GOV_ENTITIES}。</div>
              <div class="btn-group no-print" style="margin-top: var(--space-4);">
                <a class="btn btn-primary" href="/zh/contact/?track=government&amp;plan=super">获取董事会书面方案</a>
                <button class="btn btn-outline" type="button" onclick="window.print()">打印 / 导出董事会报价单</button>
              </div>
            </div>
            <div>
              <h3 style="font-size: var(--text-lg); margin-bottom: var(--space-3);">8 项核心政务交付内容</h3>
              <div class="super-grid-8">
                <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>多部门 WCAG 2.1 AA 门户：</strong>对照 DOJ Subpart H 在源码层构建。</div></div>
                <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>2027/2028 路线与公开声明页：</strong>明确时间规划与公开无障碍声明。</div></div>
                <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>结构化公开文档库：</strong>议程、纪要、预算、审计、费率与公共通告。</div></div>
                <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>每月 10 份新文档无障碍代发：</strong>转 HTML 或 PDF/UA，配合所在州法定公告窗口准时上线。</div></div>
                <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>紧急公告横幅与 .gov DNS 协助：</strong>支持突发通知发布，协助 <code>.gov</code> DNS 配置（域名由机构自行向 CISA 申请）。</div></div>
                <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>月度发布与复查记录：</strong>提供带时间戳的发布摘要，方便董事会留档审阅。</div></div>
                <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>多语种便民与居民搜索优化：</strong>方便居民经 Google 与 AI 找到会议与公共服务。</div></div>
                <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>支持机构自有 API Key（BYOK）：</strong>可选居民问答助手不加价；内部私密文件始终由机构自行保管。</div></div>
              </div>
              <p style="margin-top: var(--space-3); font-size: var(--text-xs); color: var(--boa-ink-muted);">说明：超出每月 10 份新发布额度的多年历史 PDF 存量改造，将按页数提前透明报价。</p>
            </div>
          </div>
        </article>
      </div>
    </section>"""
    write_page("zh/government/index.html", render_shell(
        "government",
        "美国特别区与地方政府 ADA Title II 无障碍建站与文档托管 | BOA",
        "对照 DOJ 2026 年 4 月 20 日 IFR（2027/2028 期限），为美国特别区政府、市县机构、警察局与市政法院提供 WCAG 2.1 AA 网站与公开文档托管服务。",
        breadcrumb_ld("美国政府与特别区合规", f"{DOMAIN}/zh/government/"),
        gov_body,
    ))

    # 3. /zh/services/index.html
    srv_body = """    <section class="section section--blueprint hero">
      <div class="container">
        <div class="hero__content">
          <span class="eyebrow">服务与工程标准</span>
          <h1>建站、无障碍合规、搜索优化与长期维护，一次做好。</h1>
          <p class="lead">我们把网站当成能长期稳定工作的实用资产来打造：Cloudflare Pages 纯静态托管、源码级 WCAG 2.1 AA 修复、规范 SEO/GEO 数据，以及有问必答的资深工程师日常维护。</p>
          <div class="btn-group hero__actions">
            <a class="btn btn-primary" href="/zh/contact/">预约免费技术评估</a>
            <a class="btn btn-outline" href="/zh/pricing/">查看方案与报价</a>
          </div>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-header">
          <span class="eyebrow">为什么坚持源码修复</span>
          <h2>源码级 WCAG 2.1 AA 修复 vs. 无障碍悬浮小插件</h2>
        </div>
        <div class="table-wrap" role="region" aria-label="源码修复与悬浮插件对比表" tabindex="0">
          <table class="compare-table">
            <thead>
              <tr>
                <th scope="col">对比维度</th>
                <th scope="col">常见第三方悬浮插件</th>
                <th scope="col" class="is-boa">BOA 源码级修复</th>
              </tr>
            </thead>
            <tbody>
              <tr><th scope="row">底层 HTML 与表单</th><td>无法真正修正错乱的标题结构与未标注的表单字段</td><td class="is-boa">从源码理顺语义化 HTML5、跳转链接与自动填充标识</td></tr>
              <tr><th scope="row">键盘与读屏体验</th><td>容易与 NVDA / JAWS / VoiceOver 产生交互冲突</td><td class="is-boa">支持完整键盘操作与清晰的焦点环，手工走查焦点顺序</td></tr>
              <tr><th scope="row">PDF 与公开文档</th><td>无法让扫描版菜单或无标签会议议程 PDF 变得可读</td><td class="is-boa">转为清晰的 HTML 页面或带结构标签的 PDF/UA 文档</td></tr>
              <tr><th scope="row">合规依据与记录</th><td>DOJ Subpart H 不视其为免责项；2025 年 FTC 曾对 accessiBe 罚款 $100 万</td><td class="is-boa">留存清晰的核查与更新记录，公开可验证</td></tr>
            </tbody>
          </table>
        </div>
      </div>
    </section>

    <section class="section section--navy">
      <div class="container">
        <div class="cta-band">
          <div>
            <h2>想了解您现有网站的无障碍与搜索表现？</h2>
            <p class="lead">发来您的网址，工程师会在 1 个工作日内为您整理一份通俗易懂的检查建议。</p>
          </div>
          <div class="btn-group">
            <a class="btn btn-primary" href="/zh/contact/">申请免费网站体检</a>
            <a class="btn btn-outline-light" href="/accessibility/">查看本站自查记录（英文）</a>
          </div>
        </div>
      </div>
    </section>"""
    write_page("zh/services/index.html", render_shell(
        "services",
        "定制网站建设、源码级无障碍修复与搜索优化服务 | Blueprint Of Art",
        "了解 BOA 的四层实用交付：Cloudflare 静态架构、源码级 WCAG 2.1 AA 修复对比悬浮插件、SEO/GEO 优化与耐心细致的月度维护。",
        breadcrumb_ld("服务与技术标准", f"{DOMAIN}/zh/services/"),
        srv_body,
    ))

    # 4. /zh/pricing/index.html
    pricing_ld = json.dumps({
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "首页", "item": f"{DOMAIN}/zh/"},
                    {"@type": "ListItem", "position": 2, "name": "方案与报价", "item": f"{DOMAIN}/zh/pricing/"},
                ],
            },
            {
                "@type": "OfferCatalog",
                "name": "Blueprint Of Art (BOA) 透明建站与合规方案",
                "url": f"{DOMAIN}/zh/pricing/",
                "itemListElement": [
                    {"@type": "Offer", "name": "Basic 轻量展示版", "price": "599", "priceCurrency": "USD", "description": "5-7 工作日交付，3-5 页移动端优先静态站、Cloudflare SSL、基础 WCAG 扫描、本地 SEO、1 次/月更新 + $59/月签约锁价维护。"},
                    {"@type": "Offer", "name": "Plus 核心合规版", "price": "999", "priceCurrency": "USD", "description": "1-2 周交付，6-10 页定制站、源码级 WCAG 2.1 AA 修复与图片说明记录、JSON-LD、月度简报、最多 3 次/月更新 + $99/月签约锁价维护。"},
                    {"@type": "Offer", "name": "Pro 完整多语与 GEO 版", "price": "1999", "priceCurrency": "USD", "description": "2-3 周交付，最多 20 页定制、多语种独立子目录与 hreflang、完整 WCAG 复查记录、GEO 索引与可选站内问答、最多 5 次/月更新 + $199/月签约锁价维护。"},
                    {"@type": "Offer", "name": "Super 美国特别区与地方政府托管版", "price": "4999", "priceCurrency": "USD", "description": "3-5 周交付，适用于美国特别区政府、市县机构、警察局与市政法院，多部门 WCAG 2.1 AA 门户、紧急通知条、每月 10 份新文档无障碍代发、BYOK 支持 + $499/月签约锁价维护。"},
                ],
            },
        ],
    }, ensure_ascii=False, indent=2)

    pricing_body = f"""    <section class="section section--pricing">
      <div class="container">
        <div class="section-header" style="margin-bottom: var(--space-6);">
          <span class="eyebrow">透明报价 · 签约锁价</span>
          <h1>费用清晰、预算好算，没有隐形续约涨价。</h1>
          <p class="lead">请在下方切换商业机构或美国地方政府方案。支持先看定制演示/初版效果、满意后再签约付款；所有档位均保证域名与完整源码 100% 归客户所有，后期随时可更换服务商并免费协助过户移交。</p>
        </div>

        <div class="pricing-tabs" role="tablist" aria-label="方案类型切换" data-pricing-tabs>
          <button id="tab-commercial" class="pricing-tab" type="button" role="tab" aria-selected="true" aria-controls="panel-commercial" data-track="commercial" tabindex="0">商业机构方案</button>
          <button id="tab-government" class="pricing-tab" type="button" role="tab" aria-selected="false" aria-controls="panel-government" data-track="government" tabindex="-1">美国政府与特别区方案</button>
        </div>

        <div id="panel-commercial" class="pricing-panel" role="tabpanel" aria-labelledby="tab-commercial">
          <div class="grid-3">
            <article class="pricing-card">
              <div class="plan-meta-row"><span class="badge-pill" style="margin-bottom: 0;">轻量展示版</span><span class="plan-timeline">5–7 个工作日</span></div>
              <h2>Basic</h2>
              <p class="plan-best-for">适合：独立执业者、本地门店与初创团队</p>
              <p class="pricing-card__price tabular-nums">$599 <span style="font-size: var(--text-xs); font-weight: 500; color: var(--boa-ink-muted);">一次性建站</span></p>
              <p class="pricing-card__monthly tabular-nums">+ $59 / 月（签约锁价）</p>
              <ul class="check-list">
                <li>3–5 页移动端优先定制静态页面</li>
                <li>Cloudflare Pages 托管与自动 SSL 证书</li>
                <li>基础 WCAG 2.1 AA 扫描与语义 HTML 修复</li>
                <li>本地 SEO 元数据与 Google / Bing 初始提交</li>
                <li>定制询盘表单与防垃圾拦截</li>
                <li>域名与源码 100% 归客户所有</li>
                <li>每月 1 次常规内容更新与可用性监控</li>
              </ul>
              <div class="card__footer"><a class="btn btn-outline" style="width: 100%;" href="/zh/contact/?track=commercial&amp;plan=basic">咨询 Basic 方案</a></div>
            </article>

            <article class="pricing-card">
              <div class="plan-meta-row"><span class="badge-pill" style="margin-bottom: 0;">核心合规版</span><span class="plan-timeline">1–2 周</span></div>
              <h2>Plus</h2>
              <p class="plan-best-for">适合：诊所、律所、餐饮与成长型服务企业</p>
              <p class="pricing-card__price tabular-nums">$999 <span style="font-size: var(--text-xs); font-weight: 500; color: var(--boa-ink-muted);">一次性建站</span></p>
              <p class="pricing-card__monthly tabular-nums">+ $99 / 月（签约锁价）</p>
              <ul class="check-list">
                <li><strong>包含 Basic 全部内容，外加：</strong></li>
                <li>6–10 页深度转化结构定制页面</li>
                <li>源码级 WCAG 2.1 AA 修复与图片说明记录</li>
                <li>LocalBusiness / Service JSON-LD 与速度优化</li>
                <li>Google 与 Bing 抓取健康巡检</li>
                <li>月度访问与询盘简明报告</li>
                <li>每月最多 3 次常规更新（1 个工作日响应）</li>
              </ul>
              <div class="card__footer"><a class="btn btn-navy" style="width: 100%;" href="/zh/contact/?track=commercial&amp;plan=plus">咨询 Plus 方案</a></div>
            </article>

            <article class="pricing-card pricing-card--featured">
              <div class="plan-meta-row"><span class="badge-pill badge-pill--red" style="margin-bottom: 0;">全功能推荐</span><span class="plan-timeline">2–3 周</span></div>
              <h2>Pro</h2>
              <p class="plan-best-for">适合：多语种机构、高客单诊所与区域领军品牌</p>
              <p class="pricing-card__price tabular-nums">$1,999 <span style="font-size: var(--text-xs); font-weight: 500; color: var(--boa-ink-muted);">一次性建站</span></p>
              <p class="pricing-card__monthly tabular-nums">+ $199 / 月（签约锁价）</p>
              <ul class="check-list">
                <li><strong>包含 Plus 全部内容，外加：</strong></li>
                <li>最多 20 页全定制页面架构</li>
                <li><strong>多语种独立目录系统：</strong>按业务需要灵活扩展语种，切换语言时保留当前页面不跳回首页，每个语种配备独立 SEO 子目录与 <code>hreflang</code> 互指</li>
                <li>完整 WCAG 2.1 AA 源码核查记录与季度复审</li>
                <li>GEO 优化：互联 JSON-LD、<code>/llms.txt</code> 与月度 AI 搜索可见度回顾</li>
                <li>可选站内 AI 问答与转人工助手（含 1,000 次/月，支持扩容）</li>
                <li>每月最多 5 次常规更新与季度转化优化建议</li>
              </ul>
              <div class="card__footer"><a class="btn btn-primary" style="width: 100%;" href="/zh/contact/?track=commercial&amp;plan=pro">预约 Pro 演示与报价</a></div>
            </article>
          </div>
        </div>

        <div id="panel-government" class="pricing-panel" role="tabpanel" aria-labelledby="tab-government" hidden>
          <article class="pricing-card pricing-card--featured">
            <div class="grid-2" style="grid-template-columns: minmax(0, 0.85fr) minmax(0, 1.35fr); align-items: start;">
              <div>
                <div class="plan-meta-row"><span class="badge-pill badge-pill--red" style="margin-bottom: 0;">Super 政务全托管</span><span class="plan-timeline">3–5 周</span></div>
                <h2>Super — 美国特别区与地方政府门户</h2>
                <p class="pricing-card__price tabular-nums">$4,999 起 <span style="font-size: var(--text-sm); font-weight: 500; color: var(--boa-ink-muted);">门户建设</span></p>
                <p class="pricing-card__monthly tabular-nums">+ $499 / 月（签约锁价）</p>
                <div class="agency-scope-note"><strong>适用机构：</strong>{ZH_GOV_ENTITIES}。</div>
                <div class="btn-group no-print" style="margin-top: var(--space-4);">
                  <a class="btn btn-primary" href="/zh/contact/?track=government&amp;plan=super">申请董事会书面方案</a>
                  <button class="btn btn-outline" type="button" onclick="window.print()">打印 / 导出董事会报价单</button>
                </div>
              </div>
              <div>
                <h3 style="font-size: var(--text-lg); margin-bottom: var(--space-3);">8 项政务与合规交付内容</h3>
                <div class="super-grid-8">
                  <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>多部门 WCAG 2.1 AA 门户：</strong>对照 DOJ Subpart H 在源码层构建。</div></div>
                  <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>2027/2028 路线与公开声明页：</strong>明确时间规划与公开无障碍声明。</div></div>
                  <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>结构化公开文档库：</strong>议程、纪要、预算、审计、费率与公共通告。</div></div>
                  <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>每月 10 份新文档无障碍代发：</strong>转 HTML 或 PDF/UA 并配合所在州公告窗口按时上线。</div></div>
                  <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>紧急公告横幅与 .gov DNS 协助：</strong>支持突发通知，协助 DNS 配置（域名由机构自行申请）。</div></div>
                  <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>月度发布与复查记录：</strong>提供时间戳记录供董事会审阅留档。</div></div>
                  <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>多语种便民与居民搜索优化：</strong>方便居民经 Google 与 AI 准确找到公共服务。</div></div>
                  <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>Client BYOK 与数据边界：</strong>支持机构自有 API Key 不加价；内部私密文件始终由机构自行保管。</div></div>
                </div>
                <p style="margin-top: var(--space-3); font-size: var(--text-xs); color: var(--boa-ink-muted);">说明：超出每月 10 份新发布额度的多年历史 PDF 存量改造，将按页数提前透明报价。</p>
              </div>
            </div>
          </article>
        </div>

        <details class="fineprint-drawer">
          <summary><span>服务范围、AI 额度、BYOK 与条款说明</span><span aria-hidden="true">+</span></summary>
          <div class="fineprint-drawer__body">
            <ul>
              <li><strong>先看效果再付款 &amp; 免费移交：</strong>支持先预览定制演示或初版效果，满意后再签约付款。后期如希望更换服务商，域名与完整源码 100% 归您所有，我们免费协助过户移交。</li>
              <li><strong>签约锁价：</strong>既定服务范围内的月度维护费不会因年度续约而涨价。</li>
              <li><strong>AI 额度与 BYOK：</strong>Pro 版站内问答含 1,000 次/月（可选 +$29/月扩容 1,000 次）；Super 版支持机构自有 API Key 不收加价。</li>
              <li><strong>条款与纯文本价目：</strong>正式协议以英文版 <a href="/terms/">Terms of Service</a> 为准；采购与 AI 工具可直接读取 <a href="/pricing.md">纯文本价目表 (.md)</a>。</li>
            </ul>
          </div>
        </details>
      </div>
    </section>

    <section id="estimator" class="section section--alt">
      <div class="container">
        <div class="section-header" style="margin-bottom: var(--space-6);">
          <span class="eyebrow">在线预算测算器</span>
          <h2>提前算清 1–3 年的总投入</h2>
          <p>选择方案和周期，直观查看一次性建站费与锁定月费合计。</p>
        </div>
        <div class="estimator-box">
          <div class="form-grid">
            <div class="form-field">
              <label class="form-label" for="zh-est-tier">1. 选择方案</label>
              <select class="form-select" id="zh-est-tier">
                <option value="basic">Basic 轻量展示版（$599 + $59/月）</option>
                <option value="plus">Plus 核心合规版（$999 + $99/月）</option>
                <option value="pro" selected>Pro 全功能推荐版（$1,999 + $199/月）</option>
                <option value="super">Super 政务托管版（$4,999 起 + $499/月）</option>
              </select>
            </div>
            <div class="form-field">
              <label class="form-label" for="zh-est-months">2. 预算周期</label>
              <select class="form-select" id="zh-est-months">
                <option value="12" selected>12 个月（首年总预算）</option>
                <option value="24">24 个月（2 年总预算）</option>
                <option value="36">36 个月（3 年总预算）</option>
              </select>
            </div>
            <div class="form-field" id="zh-est-addon-wrap">
              <label class="form-label" for="zh-est-packs">3. 可选 Pro 问答扩容包（每 +1,000 次 +$29/月）</label>
              <select class="form-select" id="zh-est-packs">
                <option value="0" selected>无需扩容（已含 1,000 次/月）</option>
                <option value="1">+1 扩容包（+$29/月）</option>
                <option value="2">+2 扩容包（+$58/月）</option>
              </select>
            </div>
          </div>
          <aside class="estimator-summary" aria-live="polite">
            <span class="mono-label" style="color: var(--boa-accent);">预算参考</span>
            <h3 id="zh-est-name" style="margin-top: 0.35rem; margin-bottom: var(--space-3);">Pro 全功能推荐版</h3>
            <div class="estimator-row"><span>一次性建站费</span><strong id="zh-est-setup" class="tabular-nums">$1,999</strong></div>
            <div class="estimator-row"><span>月度维护费（锁定）</span><strong id="zh-est-monthly" class="tabular-nums">$199 / 月</strong></div>
            <div class="estimator-row"><span id="zh-est-h-lbl">12 个月维护小计</span><strong id="zh-est-care" class="tabular-nums">$2,388</strong></div>
            <div class="estimator-row estimator-row--total"><span id="zh-est-t-lbl">预计 12 个月总计</span><strong id="zh-est-total" class="tabular-nums">$4,387</strong></div>
            <div style="margin-top: var(--space-5);"><a id="zh-est-cta" class="btn btn-primary" style="width: 100%;" href="/zh/contact/?track=commercial&amp;plan=pro">按此方案预约演示 &rarr;</a></div>
          </aside>
        </div>
      </div>
    </section>"""

    zh_est_script = """
  <script>
    (function(){
      var P={basic:{n:'Basic 轻量展示版',s:599,m:59,t:'commercial',p:''},plus:{n:'Plus 核心合规版',s:999,m:99,t:'commercial',p:''},pro:{n:'Pro 全功能推荐版',s:1999,m:199,t:'commercial',p:''},super:{n:'Super 政务托管版',s:4999,m:499,t:'government',p:'起 '}};
      var te=document.getElementById('zh-est-tier'),me=document.getElementById('zh-est-months'),pe=document.getElementById('zh-est-packs'),aw=document.getElementById('zh-est-addon-wrap');
      if(!te)return;
      function f(v){return '$'+v.toLocaleString('en-US');}
      function r(){
        var k=te.value,p=P[k]||P.pro,ms=parseInt(me.value,10)||12,isP=k==='pro';
        aw.hidden=!isP;
        var mo=p.m+(isP?(parseInt(pe.value,10)||0)*29:0),c=mo*ms,g=p.s+c;
        document.getElementById('zh-est-name').textContent=p.n;
        document.getElementById('zh-est-setup').textContent=(p.p?f(p.s)+' 起':f(p.s));
        document.getElementById('zh-est-monthly').textContent=f(mo)+' / 月';
        document.getElementById('zh-est-h-lbl').textContent=ms+' 个月维护小计';
        document.getElementById('zh-est-care').textContent=f(c);
        document.getElementById('zh-est-t-lbl').textContent='预计 '+ms+' 个月总计';
        document.getElementById('zh-est-total').textContent=(p.p?f(g)+' 起':f(g));
        document.getElementById('zh-est-cta').href='/zh/contact/?track='+p.t+'&plan='+k;
      }
      te.addEventListener('change',r);me.addEventListener('change',r);pe.addEventListener('change',r);r();
    })();
  </script>"""

    write_page("zh/pricing/index.html", render_shell(
        "pricing",
        "透明报价 — 商业建站与美国地方政府合规方案 | Blueprint Of Art",
        "签约锁价的网站建设与维护方案：商业版 Basic $599、Plus $999、Pro $1,999，美国特别区与地方政府版 Super $4,999 起，附在线预算测算器。",
        pricing_ld,
        pricing_body,
        extra_scripts=zh_est_script,
    ))

    # 5. /zh/work/index.html (Includes all 5 Non-U.S. Fictional Concepts + Toronto Vet + U.S. Civic)
    zh_work_extra_vet = """        <article class="industry-flagship" style="margin-bottom: var(--space-6);">
          <div class="dual-stage dual-theme--vet" aria-hidden="true">
            <div class="dual-desktop">
              <div class="dual-bar" style="background: #164A3E; color: #FFFFFF;">
                <span>HARBOURFRONT VET · 多伦多</span>
                <span style="font-size: 0.66rem; color: #B7E4DC;">加拿大概念站</span>
              </div>
              <div class="dual-content">
                <div style="font-family: var(--font-display); font-weight: 800; font-size: 0.98rem; color: #164A3E;">常规体检与当日急诊分流清晰明了。</div>
                <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 6px; font-size: 0.7rem;">
                  <div style="padding: 7px; border-radius: 8px; background: #F0F9F6; border: 1px solid #B7DCD0;"><strong style="display: block;">常规保健 (C$95)</strong>疫苗与年度体检</div>
                  <div style="padding: 7px; border-radius: 8px; background: #FEF3C7; border: 1px solid #F59E0B; color: #8A4B08;"><strong style="display: block;">当日急诊通道</strong>营业至晚 22:00</div>
                </div>
              </div>
            </div>
            <div class="dual-phone">
              <div class="dual-phone__notch"><span></span></div>
              <div class="dual-phone__body">
                <strong style="display: block; color: #164A3E;">爱宠突发急诊？</strong>
                <span style="display: block; padding: 3px 5px; margin-top: 3px; border-radius: 4px; background: #FEF3C7; color: #8A4B08; font-weight: 700;">多伦多急诊预检</span>
                <span class="dual-phone__btn" style="background: #164A3E; color: #FFFFFF;">一键联系医院</span>
              </div>
            </div>
          </div>
          <div class="industry-flagship__info">
            <span class="eyebrow" style="align-self: flex-start;">加拿大多伦多 · 虚构概念站</span>
            <h2 style="font-size: var(--text-2xl);">宠物专科与急诊动物医院（多伦多概念站）</h2>
            <p>把焦急的宠物主人最关心的当日急诊热线和常规疫苗预约清清楚楚分开，界面温暖安心，在手机上操作毫不费力。</p>
            <div class="btn-group" style="margin-top: var(--space-4);">
              <a class="btn btn-primary" style="background: #164A3E; border-color: #164A3E;" href="/demos/vet-clinic/">打开多伦多概念演示 &#8599;</a>
              <a class="btn btn-outline" href="/zh/contact/?demo=vet-clinic">定制类似风格</a>
            </div>
          </div>
        </article>"""

    work_body = f"""    <section class="section section--blueprint hero">
      <div class="container">
        <div class="hero__content">
          <span class="eyebrow">非美国虚构国际概念案例库 · 可交互预览</span>
          <h1>先亲自点开体验，再决定要不要把网站交给我们。</h1>
          <p class="lead">这里展示了 5 套非美国虚构国际企业概念站（京都、伦敦、新加坡、苏黎世、多伦多）与 1 套美国政务合规模板。每个页面均可在桌面与手机 390px 视图间自由切换。</p>
        </div>
      </div>
    </section>

    <section class="section section--industries">
      <div class="container">
{zh_dual_industries.replace('<!-- 5. 美国特别区与地方公共机构合规模板 -->', zh_work_extra_vet + '\n\n        <!-- 6. 美国特别区与地方公共机构合规模板 -->')}
      </div>
    </section>"""
    write_page("zh/work/index.html", render_shell(
        "work",
        "国际概念案例库 — 京都、伦敦、新加坡、苏黎世、多伦多与政务模板 | BOA",
        "体验 Blueprint Of Art (BOA) 打造的 5 套非美国虚构国际企业概念站与 1 套美国政务合规门户演示，支持桌面与手机视图切换。",
        breadcrumb_ld("国际概念案例库", f"{DOMAIN}/zh/work/"),
        work_body,
    ))

    # 6. /zh/faq/index.html
    faq_ld = json.dumps({
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "首页", "item": f"{DOMAIN}/zh/"},
                    {"@type": "ListItem", "position": 2, "name": "常见问题", "item": f"{DOMAIN}/zh/faq/"},
                ],
            },
            {
                "@type": "FAQPage",
                "mainEntity": [
                    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                    for _, _, q, a in ZH_FAQS
                ],
            },
        ],
    }, ensure_ascii=False, indent=2)

    all_faq_items = "\n".join(
        f"""            <details class="faq-item" data-faq-item data-faq-category="{cat}"{' open' if idx == 0 else ''}>
              <summary class="faq-item__summary">
                <span><span class="faq-cat-tag">{tag}</span><br>{q}</span>
                <span class="faq-item__icon" aria-hidden="true"></span>
              </summary>
              <div class="faq-item__answer"><p>{a}</p></div>
            </details>"""
        for idx, (cat, tag, q, a) in enumerate(ZH_FAQS)
    )

    faq_body = f"""    <section class="section section--blueprint" data-faq-root>
      <div class="container">
        <div class="faq-layout">
          <aside class="faq-sidebar" aria-label="问题分类与支持">
            <span class="eyebrow">常见问题 · 16 条坦诚解答</span>
            <h1>关于合作、法规与费用，都在这里说清楚。</h1>
            <p>包括域名源码归属、签约锁价、2027/2028 DOJ ADA Title II 法规日期、SEO/GEO 与售后配合。</p>
            <div class="faq-filters" role="group" aria-label="按主题筛选问题">
              <button class="filter-pill" type="button" data-faq-filter="all" aria-pressed="true">全部 (16)</button>
              <button class="filter-pill" type="button" data-faq-filter="ownership" aria-pressed="false">归属与定价</button>
              <button class="filter-pill" type="button" data-faq-filter="accessibility" aria-pressed="false">无障碍与政务</button>
              <button class="filter-pill" type="button" data-faq-filter="geo" aria-pressed="false">搜索与 GEO</button>
              <button class="filter-pill" type="button" data-faq-filter="workflow" aria-pressed="false">团队与合作</button>
            </div>
            <p class="faq-count" data-faq-count data-count-template="当前显示 {{count}} / 16 条问题" aria-live="polite">当前显示 16 / 16 条问题</p>
            <div class="faq-help-card">
              <span class="mono-label" style="color: var(--boa-accent);">还有其他问题？</span>
              <h2 style="font-size: var(--text-lg); margin-top: 0.4rem;">随时发邮件或找在线助手</h2>
              <p style="font-size: var(--text-sm);">资深工程师 1 个工作日内耐心回复。</p>
              <div class="btn-group" style="margin-top: var(--space-4);">
                <a class="btn btn-navy btn-sm" href="/zh/contact/">留言咨询</a>
                <a class="btn btn-outline btn-sm" href="mailto:hello@blueprintofart.com">hello@blueprintofart.com</a>
              </div>
            </div>
          </aside>
          <div class="faq-list" aria-label="常见问题列表">
{all_faq_items}
          </div>
        </div>
      </div>
    </section>"""
    write_page("zh/faq/index.html", render_shell(
        "faq",
        "常见问题 — 资产归属、2027/2028 ADA 合规与报价 | Blueprint Of Art",
        "16 条坦诚解答，涵盖域名源码归属、签约锁价、DOJ 2026 IFR 最新 2027/2028 ADA Title II 合规日期、SEO/GEO 与团队服务流程。",
        faq_ld,
        faq_body,
    ))

    # 7. /zh/contact/index.html (Full WCAG 1.3.5 autocomplete attributes added!)
    contact_css = """
    .contact-layout { display: grid; gap: var(--space-6); grid-template-columns: 1fr; align-items: start; }
    @media (min-width: 960px) { .contact-layout { grid-template-columns: 1.45fr 1fr; } }
    .desk-card { padding: var(--space-5); border: 1px solid var(--boa-border); border-left: 4px solid var(--boa-navy); border-radius: var(--radius-md); background: var(--boa-card); box-shadow: var(--shadow-sm); }
    .desk-card + .desk-card { margin-top: var(--space-4); }"""

    contact_body = """    <section class="section section--blueprint hero">
      <div class="container">
        <div class="hero__content">
          <span class="eyebrow">免费演示与方案咨询 · 1 个工作日内回复</span>
          <h1>聊聊您的网站想法，我们的工程师耐心为您出方案。</h1>
          <p class="lead">无论是全新建站、旧站改版重做还是 WordPress 迁移，或是美国地方公共机构筹备 2027/2028 ADA 合规，发一段简单说明过来即可。支持先看定制演示、满意再签约付款，后期随时可换服务商并免费协助过户移交。</p>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="contact-layout">
          <div class="form-card">
            <h2 style="font-size: var(--text-2xl); margin-bottom: var(--space-4);">项目咨询表单</h2>
            <form class="form-grid" data-boa-contact-form novalidate>
              <div class="form-grid form-grid--2">
                <div class="form-field"><label class="form-label" for="zh-name">您的姓名 *</label><input class="form-input" id="zh-name" name="name" type="text" autocomplete="name" required></div>
                <div class="form-field"><label class="form-label" for="zh-org">企业或公共机构名称 *</label><input class="form-input" id="zh-org" name="organization" type="text" autocomplete="organization" required></div>
              </div>
              <div class="form-grid form-grid--2">
                <div class="form-field"><label class="form-label" for="zh-email">电子邮箱 *</label><input class="form-input" id="zh-email" name="email" type="email" autocomplete="email" required></div>
                <div class="form-field"><label class="form-label" for="zh-phone">联系电话（选填）</label><input class="form-input" id="zh-phone" name="phone" type="tel" autocomplete="tel"></div>
              </div>
              <div class="form-grid form-grid--2">
                <div class="form-field">
                  <label class="form-label" for="zh-track">项目类型 *</label>
                  <select class="form-select" id="zh-track" name="track" required>
                    <option value="commercial">商业企业网站</option>
                    <option value="government">美国特别区 / 地方政府 / 警察局 / 市政法院</option>
                  </select>
                </div>
                <div class="form-field">
                  <label class="form-label" for="zh-plan">意向方案</label>
                  <select class="form-select" id="zh-plan" name="plan">
                    <option value="">还不确定——请工程师建议</option>
                    <option value="basic">Basic（$599 + $59/月）</option>
                    <option value="plus">Plus（$999 + $99/月）</option>
                    <option value="pro">Pro 全功能版（$1,999 + $199/月）</option>
                    <option value="super">Super 政务全托管（$4,999 起 + $499/月）</option>
                  </select>
                </div>
              </div>
              <div class="form-field"><label class="form-label" for="zh-website">现有网站网址（选填，方便免费体检）</label><input class="form-input" id="zh-website" name="website_url" type="url" autocomplete="url" placeholder="https://example.com"></div>
              <div class="form-field"><label class="form-label" for="zh-needs">请简单介绍您的需求与时间计划 *</label><textarea class="form-textarea" id="zh-needs" name="message" rows="4" required></textarea></div>
              <input type="text" name="_gotcha" tabindex="-1" autocomplete="new-password" data-lpignore="true" aria-hidden="true" style="position:absolute;left:-9999px;width:1px;height:1px;opacity:0;">
              <div>
                <button class="btn btn-primary" type="submit" style="width: 100%;">提交咨询</button>
                <p style="margin-top: var(--space-3); margin-bottom: 0; font-size: var(--text-xs); color: var(--boa-ink-muted); text-align: center;">您的留言经端到端 HTTPS 加密传输至 BOA 私有边缘基础设施并安全送达工程师团队，绝不向第三方营销商出售或共享。</p>
              </div>
            </form>
            <div class="form-status" data-form-status role="status" aria-live="polite" hidden></div>
          </div>

          <aside aria-label="响应时效与官方邮箱">
            <div class="desk-card" style="border-left-color: var(--boa-red); background: var(--boa-surface);">
              <span class="mono-label" style="color: var(--boa-red);">响应承诺</span>
              <h2 style="font-size: var(--text-xl); margin-top: 0.35rem;">1 个工作日内人工回复</h2>
              <p style="font-size: var(--text-sm);">每条留言都由资深工程师本人查阅，耐心为您梳理方案并给出清晰报价。</p>
            </div>
            <div class="desk-card"><span class="mono-label" style="color: var(--boa-accent);">商务、演示与报价</span><h3 style="margin-top: 0.35rem;"><a href="mailto:hello@blueprintofart.com">hello@blueprintofart.com</a></h3></div>
            <div class="desk-card"><span class="mono-label" style="color: var(--boa-accent);">支持与公开文档发布</span><h3 style="margin-top: 0.35rem;"><a href="mailto:support@blueprintofart.com">support@blueprintofart.com</a></h3></div>
            <div class="desk-card"><span class="mono-label" style="color: var(--boa-accent);">账单与协议</span><h3 style="margin-top: 0.35rem;"><a href="mailto:billing@blueprintofart.com">billing@blueprintofart.com</a></h3></div>
          </aside>
        </div>
      </div>
    </section>"""
    write_page("zh/contact/index.html", render_shell(
        "contact",
        "预约演示与联系我们 | Blueprint Of Art (BOA)",
        "联系 Blueprint Of Art (BOA) 资深工程师团队，预约免费概念演示、透明书面报价或网站无障碍与搜索体检。1 个工作日内人工回复。",
        breadcrumb_ld("预约演示与联系", f"{DOMAIN}/zh/contact/"),
        contact_body,
        extra_scripts='\n  <script src="/assets/js/contact-form.js?v=20261216" defer></script>',
        extra_css=contact_css,
    ))
    print("Generated 7 clean, human-voiced Simplified Chinese pages under public/zh/")


if __name__ == "__main__":
    build_all()
