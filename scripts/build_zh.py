#!/usr/bin/env python3
"""Generate 7 native Simplified Chinese static HTML mirror pages under public/zh/ (Phase G)."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"
DOMAIN = "https://blueprintofart.com"

ZH_FAQS = [
    ("ownership", "01 · 资产归属与定价", "域名、网站源代码和内容真的 100% 归我所有吗？",
     "是的——您始终拥有域名、网站全部源代码及已发布内容的 100% 所有权。我们直接对接您本人名下的域名注册商，绝不将您的资产锁死在专有建站平台中。如未来需要迁移，我们提供完整、干净的源码包导出，零退出费用。"),
    ("ownership", "02 · 资产归属与定价", "“签约锁价（Price Locked at Signing）”具体保障什么？",
     "签约锁价意味着在您签署协议的既定服务范围内，月度维护费绝不因年度续约或通胀而涨价。只要您的套餐处于有效状态，月费始终保持锁定，让商业客户和政府机构都能做出清晰的多年预算。"),
    ("ownership", "03 · 资产归属与定价", "网站托管在哪里？安全性如何保障？",
     "所有 BOA 网站均采用静态优先架构部署在 Cloudflare Pages 全球边缘网络上。彻底剔除高漏洞风险的传统数据库与插件堆栈，显著缩小攻击面，提供亚秒级全球加载速度与自动 SSL 加密。"),
    ("ownership", "04 · 资产归属与定价", "AI 问答功能或历史文档归档是否存在隐藏费用？",
     "绝无隐藏费用——每项边界均在签约前明文列示。Pro 档位可选配的 AI 问答助手含每月 1,000 次免费查询额度（可按需加购 $29/月 +1,000 次扩容包）；Super 政府档位支持客户自带 API Key（BYOK），零代理加价；多年历史 PDF 归档的无障碍改造则按页数单独透明报价。"),
    ("accessibility", "05 · ADA 与政府合规", "为什么安装一个无障碍悬浮插件无法满足 ADA 合规要求？",
     "第三方 JavaScript 悬浮工具栏无法修复底层 HTML 结构错误、键盘焦点中断、缺少标签的表单或无标签 PDF 文档，且屡遭美国司法部（DOJ）指引与诉讼质疑。BOA 直接在源代码中执行 WCAG 2.1 AA 代码级修复，并保留带日期的修复审计日志作为真实合规证据链。"),
    ("accessibility", "06 · ADA 与政府合规", "美国特区与地方机构的 ADA Title II 合规截止日期是什么时候？",
     "根据美国司法部（DOJ）ADA Title II 最终规则，大多数服务人口低于 5 万人的特区与地方公共机构（包括水务、消防、公园、社区特区、警察局及社区法院等）必须在 2028 年 4 月 26 日前达到 WCAG 2.1 AA 标准；服务人口达到或超过 5 万人的辖区截止节点为 2026 年 4 月 24 日。"),
    ("accessibility", "07 · ADA 与政府合规", "政府议程与 PDF 的“法定公告托管发布”具体如何运作？",
     "机构工作人员只需将批准后的源文件（议程、会议纪要、预算、审计、警方或市政公告）发送至我们的发布专席。我们负责将每份新发布文档转换为无障碍 HTML 或带标签 PDF/UA，严格按州法定提前期（如佛州 §189.069 会前 7 天规则）上线归档，并写入月度时间戳发布台账。"),
    ("accessibility", "08 · ADA 与政府合规", "BOA 会负责审核政府公开记录的内容法律准确性吗？",
     "不会——公开记录的内容准确性与法律审批权始终归属公共机构自身。BOA 承担的是对已批准源文件的忠实还原、WCAG 2.1 AA 无障碍转换质量、法定截止期前准时发布、结构化归档以及月度审计台账交付。"),
    ("geo", "09 · GEO 与 AI 搜索", "什么是 GEO（生成式引擎优化）？它与传统 SEO 有什么区别？",
     "传统 SEO 侧重提升网页在 Google 搜索结果中的链接排名，而 GEO 则是优化网站结构与语义，让 ChatGPT、Perplexity、Claude 和 Google AI Overviews 等 AI 问答引擎能够准确理解、信任并直接引用您的机构。BOA 同步实施 SEO 与 GEO。"),
    ("geo", "10 · GEO 与 AI 搜索", "我们能获得哪些可验证的 GEO 交付物？",
     "我们在站内构建四层可验证结构：全站互联 JSON-LD 结构化数据图谱（Organization、Service、FAQPage）、根目录机器可读索引 /llms.txt 与 /pricing.md、结论前置的问答语义结构以及跨平台实体一致性对齐。Pro 与 Super 客户还获得月度 AI 引用监测报告。"),
    ("geo", "11 · GEO 与 AI 搜索", "Pro 版的丝滑多语言系统如何运作？",
     "我们的丝滑多语言系统支持按客户业务需求灵活扩展多语种版本，访客在任意内页切换语言时无卡顿瞬切并保留当前页面路径（绝不强行跳回首页）；每个语种配备独立可抓取的 SEO 子目录与自动 hreflang 互指，兼顾用户体验与搜索排名。"),
    ("geo", "12 · GEO 与 AI 搜索", "BOA 能承诺把网站做到 Google 或 AI 回答第一名吗？",
     "任何负责任的团队都不会承诺控制 Google 或 OpenAI 的第三方算法排名。BOA 交付的是 100% 可验收的技术执行：零报错静态 HTML、完整结构化数据图谱、清晰内容架构以及呈现真实趋势的月度数据报告。"),
    ("workflow", "13 · 流程与演示", "签约前可以先看行业演示站吗？",
     "可以——您现在就可以体验 5 套无品牌交互演示站（支持桌面与手机 390px 视口切换），或预约针对您所在行业或公共机构的免费定制演示与书面报价。我们承诺 1 个工作日内人工回复。"),
    ("workflow", "14 · 流程与演示", "设计、代码级无障碍修复并上线一个新网站需要多久？",
     "Basic 档位通常 5–7 个工作日上线；Plus 档位约 1–2 周；包含完整 4 合 1 与多语言的 Pro 项目约 2–3 周；包含多部门文档库的 Super 政府门户视董事会审阅节奏通常在 3–5 周上线。"),
    ("workflow", "15 · 流程与演示", "商业套餐与政府套餐的月度更新机制有何区别？",
     "商业套餐按月度常规更新次数计费（Basic 含 1 次/月，Plus 最高 3 次/月，Pro 最高 5 次/月），覆盖文案、图片、服务或团队信息调整；Super 政府套餐按法定文档发布周期衡量，每月包含最高 10 份新发布公共文档的无障碍转换与准时发布。"),
    ("workflow", "16 · 流程与演示", "如何启动项目或申请免费合规诊断？",
     "在预约联系页面提交您的域名与需求，或直接致信 hello@blueprintofart.com。如果您已有现成网站，我们可在书面方案中附带一份简明 WCAG 2.1 AA 与 AI 搜索就绪度快照。"),
]

ZH_GOV_ENTITIES = "包括但不限于：水务特区 · 消防特区 · 公园与休闲特区 · 社区服务特区 · 警察局 · 社区法院及其他自治地方机构"


def hreflang_urls(slug: str) -> tuple[str, str, str]:
    if slug == "home":
        return f"{DOMAIN}/", f"{DOMAIN}/es/", f"{DOMAIN}/zh/"
    return f"{DOMAIN}/{slug}", f"{DOMAIN}/es/{slug}", f"{DOMAIN}/zh/{slug}"


def render_shell(slug: str, title: str, desc: str, ld_json: str, body_html: str, extra_scripts: str = "", extra_css: str = "") -> str:
    en_url, es_url, zh_url = hreflang_urls(slug)
    en_path = "/" if slug == "home" else f"/{slug}"
    es_path = "/es/" if slug == "home" else f"/es/{slug}"
    zh_path = "/zh/" if slug == "home" else f"/zh/{slug}"

    work_curr = ' aria-current="page"' if slug == "work" else ""
    gov_curr = ' aria-current="page"' if slug == "government" else ""
    pri_curr = ' aria-current="page"' if slug == "pricing" else ""
    cta_curr = ' aria-current="page"' if slug == "contact" else ""

    breadcrumb_html = ""
    if slug != "home":
        crumb_labels = {
            "government": "政府与地方机构专区",
            "services": "4 合 1 核心服务",
            "pricing": "透明定价",
            "work": "行业方案与实景演示",
            "faq": "常见问题中心 (FAQ)",
            "contact": "预约免费演示与联系",
        }
        breadcrumb_html = f"""
  <nav class="breadcrumb" aria-label="面包屑导航">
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
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Libre+Baskerville:wght@400;700&family=Noto+Sans+SC:wght@400;500;700&family=Noto+Serif+SC:wght@500;600&family=Playfair+Display:wght@600;700&family=Plus+Jakarta+Sans:wght@500;600;700;800&display=swap">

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
        <img class="site-brand__logo" src="/assets/boa-logo.jpg" alt="Blueprint Of Art (BOA)" width="160" height="80">
      </a>

      <nav class="site-nav" aria-label="主导航">
        <div class="nav-dropdown">
          <button class="nav-dropdown__trigger" type="button" aria-expanded="false">
            <span>服务项目</span>
            <svg class="nav-chevron" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="m4 6 4 4 4-4"/></svg>
          </button>
          <div class="nav-dropdown__menu" role="menu">
            <a class="nav-dropdown__item" href="/zh/services" role="menuitem"><span class="nav-dropdown__title">商业高转化建站</span><span class="nav-dropdown__desc">高速静态架构与月度省心维护</span></a>
            <a class="nav-dropdown__item" href="/zh/services" role="menuitem"><span class="nav-dropdown__title">ADA WCAG 2.1 AA</span><span class="nav-dropdown__desc">源码级无障碍修复，拒绝无效插件</span></a>
            <a class="nav-dropdown__item" href="/zh/services" role="menuitem"><span class="nav-dropdown__title">AI 搜索优化 (GEO)</span><span class="nav-dropdown__desc">JSON-LD 图谱与 /llms.txt 直引</span></a>
            <a class="nav-dropdown__item" href="/zh/services" role="menuitem"><span class="nav-dropdown__title">月度实效报告</span><span class="nav-dropdown__desc">流量、询盘与合规留痕月报</span></a>
          </div>
        </div>

        <a class="site-nav__link" href="/zh/work"{work_curr}>行业方案</a>
        <a class="site-nav__link" href="/zh/government"{gov_curr}>政府特区</a>
        <a class="site-nav__link" href="/zh/pricing"{pri_curr}>透明定价</a>

        <div class="nav-dropdown">
          <button class="nav-dropdown__trigger" type="button" aria-expanded="false">
            <span>关于我们</span>
            <svg class="nav-chevron" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="m4 6 4 4 4-4"/></svg>
          </button>
          <div class="nav-dropdown__menu" role="menu">
            <a class="nav-dropdown__item" href="/about" role="menuitem"><span class="nav-dropdown__title">关于 BOA（英文）</span><span class="nav-dropdown__desc">100% 客户资产归属与边缘安全</span></a>
            <a class="nav-dropdown__item" href="/zh/faq" role="menuitem"><span class="nav-dropdown__title">常见问题 (16 题)</span><span class="nav-dropdown__desc">签约前核心边界一次看清</span></a>
            <a class="nav-dropdown__item" href="/insights" role="menuitem"><span class="nav-dropdown__title">合规与 GEO 专栏</span><span class="nav-dropdown__desc">ADA Title II 与 AI 搜索指南</span></a>
            <a class="nav-dropdown__item" href="/accessibility" role="menuitem"><span class="nav-dropdown__title">公开无障碍自审</span><span class="nav-dropdown__desc">查阅 BOA 官网自身合规台账</span></a>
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
        <a class="btn btn-primary btn-sm" href="/zh/contact"{cta_curr}>预约免费演示</a>
      </div>

      <button class="nav-toggle" type="button" data-nav-toggle aria-expanded="false" aria-controls="mobile-nav-drawer">
        <span>菜单</span>
      </button>
    </div>

    <div id="mobile-nav-drawer" class="mobile-nav" data-mobile-nav hidden>
      <div class="container">
        <nav aria-label="移动端主导航">
          <ul class="mobile-nav__list">
            <li><a class="mobile-nav__link" href="/zh/services">服务项目</a></li>
            <li><a class="mobile-nav__link" href="/zh/work"{work_curr}>行业方案</a></li>
            <li><a class="mobile-nav__link" href="/zh/government"{gov_curr}>政府特区</a></li>
            <li><a class="mobile-nav__link" href="/zh/pricing"{pri_curr}>透明定价</a></li>
            <li><a class="mobile-nav__link" href="/zh/faq">常见问题 (16 题)</a></li>
            <li><a class="mobile-nav__link" href="/about">关于 BOA（英文）</a></li>
            <li><a class="mobile-nav__link" href="/insights">合规与 GEO 专栏</a></li>
            <li><a class="mobile-nav__link" href="/accessibility">公开无障碍自审</a></li>
          </ul>
        </nav>
        <div class="mobile-nav__footer">
          <div class="lang-switch" role="navigation" aria-label="移动端语言切换">
            <a class="lang-switch__link" href="{en_path}" hreflang="en" data-locale="en">EN</a>
            <a class="lang-switch__link" href="{es_path}" hreflang="es" data-locale="es">ES</a>
            <a class="lang-switch__link" href="{zh_path}" hreflang="zh-Hans" data-locale="zh" aria-current="page">中文</a>
          </div>
          <a class="btn btn-primary btn-sm" href="/zh/contact"{cta_curr}>预约免费演示</a>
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
            <img src="/assets/boa-logo.jpg" alt="Blueprint Of Art (BOA)" width="144" height="72">
          </a>
          <p style="font-size: var(--text-sm); color: #CBD5E1; max-width: 34ch;">面向美国商业机构与地方公共机构的静态优先建站、代码级 WCAG 2.1 AA 无障碍合规、GEO AI 搜索优化与法定公告托管发布。</p>
          <ul class="site-footer__list" style="margin-top: var(--space-4);">
            <li><a href="mailto:hello@blueprintofart.com">商务与演示：hello@blueprintofart.com</a></li>
            <li><a href="mailto:support@blueprintofart.com">支持与发布：support@blueprintofart.com</a></li>
            <li><a href="mailto:billing@blueprintofart.com">账单与合同：billing@blueprintofart.com</a></li>
          </ul>
        </div>

        <div>
          <h2 class="site-footer__heading">核心页面</h2>
          <ul class="site-footer__list">
            <li><a href="/zh/services">4 合 1 工程服务</a></li>
            <li><a href="/zh/pricing">透明定价与测算</a></li>
            <li><a href="/pricing.md">纯文本价目表 (.md)</a></li>
            <li><a href="/zh/work">行业实景演示</a></li>
            <li><a href="/zh/faq">常见问题中心 (16 题)</a></li>
            <li><a href="/zh/contact">预约免费演示</a></li>
            <li><a href="/about">关于 BOA（英文）</a></li>
          </ul>
        </div>

        <div>
          <h2 class="site-footer__heading">政府与合规自证</h2>
          <ul class="site-footer__list">
            <li><a href="/zh/government">美国特区与地方公共机构</a></li>
            <li><a href="/zh/government#gov-pricing">Super 法定公告托管</a></li>
            <li><a href="/accessibility">BOA 公开无障碍自审日志</a></li>
            <li><a href="/llms.txt">AI 索引 (/llms.txt)</a></li>
          </ul>
        </div>

        <div>
          <h2 class="site-footer__heading">法律条款与语言</h2>
          <ul class="site-footer__list">
            <li><a href="/privacy">隐私政策（英文）</a></li>
            <li><a href="/terms">服务条款（英文管辖）</a></li>
            <li><a href="{en_path}" hreflang="en">English (US)</a></li>
            <li><a href="{es_path}" hreflang="es">Español</a></li>
            <li><a href="{zh_path}" hreflang="zh-Hans">简体中文</a></li>
          </ul>
        </div>
      </div>

      <div class="site-footer__bottom">
        <span>&copy; 2026 Blueprint Of Art (BOA). 保留所有权利 · 100% 客户资产归属。</span>
        <div class="a11y-tools" role="group" aria-label="无障碍阅读辅助">
          <button class="a11y-btn" type="button" data-a11y-toggle="text-lg" aria-pressed="false">放大字号</button>
          <button class="a11y-btn" type="button" data-a11y-toggle="high-contrast" aria-pressed="false">高对比度</button>
        </div>
      </div>
    </div>
  </footer>

  <script src="/assets/js/site-config.js?v=20261209" defer></script>
  <script src="/assets/js/site.js" defer></script>{extra_scripts}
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
    zh_dual_industries = f"""        <div class="industry-grid-2x2">
          <!-- 1. 独立餐饮（深焙咖啡炭黑 #1F1815 + 炭火赤陶橙 #B8421B） -->
          <article class="industry-card">
            <div class="dual-stage dual-theme--restaurant" aria-hidden="true">
              <div class="dual-desktop">
                <div class="dual-bar" style="background: #140F0D; color: #FBF5EE; border-bottom: 1px solid rgba(251,245,238,0.12);">
                  <span style="font-family: var(--font-serif-editorial); letter-spacing: 0.04em;">HARBOR &amp; HEARTH</span>
                  <span style="background: #B8421B; color: #FFFFFF; padding: 3px 8px; border-radius: 5px; font-size: 0.65rem;">立即订座</span>
                </div>
                <div class="dual-content">
                  <div style="font-size: 0.64rem; letter-spacing: 0.08em; color: #F5B841; font-weight: 700;">HTML 手机菜单 · 告别扫描 PDF</div>
                  <div style="font-family: var(--font-serif-editorial); font-size: 1.05rem; line-height: 1.28; color: #FBF5EE;">今晚主厨炭火招牌菜与一键订位。</div>
                  <div style="padding: 0.5rem 0.65rem; border-radius: 7px; background: rgba(251,245,238,0.07); font-size: 0.7rem; display: flex; flex-direction: column; gap: 4px;">
                    <div style="display: flex; justify-content: space-between;"><span>果木炙烤海鲈鱼 (GF)</span><strong>$36</strong></div>
                    <div style="display: flex; justify-content: space-between;"><span>手工野菌宽面 (V)</span><strong>$27</strong></div>
                  </div>
                </div>
              </div>
              <div class="dual-phone">
                <div class="dual-phone__notch"><span></span></div>
                <div class="dual-phone__body">
                  <strong style="display: block; font-family: var(--font-serif-editorial); font-size: 0.68rem;">今日晚餐菜单</strong>
                  <span style="color: #D6C9BE;">17:00–22:00<br>忌口与过敏原标注</span>
                  <span class="dual-phone__btn" style="background: #B8421B; color: #FFFFFF;">1 秒订座 &rarr;</span>
                </div>
              </div>
            </div>
            <div class="industry-card__meta">
              <h3>独立餐厅与<span class="u-nowrap">餐饮品牌</span></h3>
              <p class="industry-card__impact"><strong>告别模糊难读的扫描 PDF 菜单</strong>，让手机食客 1 秒看菜、查过敏原并直接订座。</p>
              <div class="card__footer" style="padding-top: 0;"><a class="inline-link" style="color: #B8421B;" href="/demos/restaurant/">打开在线演示 &#8599;</a></div>
            </div>
          </article>

          <!-- 2. 律师事务所（深墨岩黑 #111C2D + 石板浅灰 #F2F4F8 + 暗铜金 #6F5328） -->
          <article class="industry-card">
            <div class="dual-stage dual-theme--law" aria-hidden="true">
              <div class="dual-desktop">
                <div class="dual-bar" style="background: #111C2D; color: #FFFFFF; border-bottom: 2px solid #6F5328;">
                  <span style="letter-spacing: 0.04em;">MERCER &amp; COLE 律师事务所</span>
                  <span style="color: #CBD5E1; font-size: 0.64rem;">联邦与州执业认证</span>
                </div>
                <div class="dual-content">
                  <div style="font-family: var(--font-serif-legal); font-size: 0.98rem; line-height: 1.32; color: #111C2D;">3 秒锁定业务领域，在线完成案件冲突初筛。</div>
                  <div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 5px; font-size: 0.66rem; font-weight: 700;">
                    <div style="padding: 6px; background: #F2F4F8; border-left: 2.5px solid #6F5328;">商业公司法</div>
                    <div style="padding: 6px; background: #F2F4F8; border-left: 2.5px solid #6F5328;">地产与分区</div>
                    <div style="padding: 6px; background: #F2F4F8; border-left: 2.5px solid #6F5328;">信托与遗产</div>
                  </div>
                  <div style="font-size: 0.68rem; color: #475569;">支持多语种客户接待 &middot; 州执业资格透明可查</div>
                </div>
              </div>
              <div class="dual-phone">
                <div class="dual-phone__notch"><span></span></div>
                <div class="dual-phone__body">
                  <strong style="display: block; color: #111C2D;">业务领域分流</strong>
                  <span style="color: #475569;">3 秒直达律师<br>利益冲突初筛</span>
                  <span class="dual-phone__btn" style="background: #111C2D; color: #FFFFFF; border-left: 3px solid #6F5328;">案件初筛 &rarr;</span>
                </div>
              </div>
            </div>
            <div class="industry-card__meta">
              <h3>律师事务所与<span class="u-nowrap">诉讼顾问</span></h3>
              <p class="industry-card__impact"><strong>3 秒帮当事人锁定业务领域</strong>、核验执业资格并完成案件初筛，支持多语种客户接待。</p>
              <div class="card__footer" style="padding-top: 0;"><a class="inline-link" style="color: #111C2D;" href="/demos/law-firm/">打开在线演示 &#8599;</a></div>
            </div>
          </article>

          <!-- 3. 医美诊所（温润石灰亚麻 #EFE8DF + 深可可棕 #382C26） -->
          <article class="industry-card">
            <div class="dual-stage dual-theme--medspa" aria-hidden="true">
              <div class="dual-desktop">
                <div class="dual-bar" style="background: #FAF7F2; color: #382C26; border-bottom: 1px solid #D7CBB8;">
                  <span style="letter-spacing: 0.12em; font-size: 0.64rem;">ATELIER SKIN CLINIC</span>
                  <span style="background: #382C26; color: #FAF7F2; padding: 3px 8px; border-radius: 4px; font-size: 0.63rem;">私密预约</span>
                </div>
                <div class="dual-content">
                  <div style="font-family: var(--font-serif-editorial); font-size: 1.04rem; line-height: 1.3; color: #382C26;">静谧克制的医师主理质感，价目与恢复期透明。</div>
                  <div style="padding: 0.5rem 0.65rem; background: #FFFFFF; border: 1px solid #DFD4C4; font-size: 0.7rem; display: flex; flex-direction: column; gap: 4px;">
                    <div style="display: flex; justify-content: space-between;"><span>点阵激光焕肤 · 24h 恢复</span><strong>$450 起</strong></div>
                    <div style="display: flex; justify-content: space-between;"><span>医师一对一面诊</span><strong>$150</strong></div>
                  </div>
                </div>
              </div>
              <div class="dual-phone">
                <div class="dual-phone__notch"><span></span></div>
                <div class="dual-phone__body">
                  <strong style="display: block; font-family: var(--font-serif-editorial); color: #382C26;">疗程透明价目</strong>
                  <span style="color: #6B5B51;">零促销弹窗<br>恢复期清晰标注</span>
                  <span class="dual-phone__btn" style="background: #382C26; color: #FAF7F2;">预约私密面诊</span>
                </div>
              </div>
            </div>
            <div class="industry-card__meta">
              <h3>医美与<span class="u-nowrap">轻医美诊所</span></h3>
              <p class="industry-card__impact"><strong>用清晰透明的项目价目与恢复期说明</strong>，取代赶客的廉价促销弹窗，直接建立高客单信任。</p>
              <div class="card__footer" style="padding-top: 0;"><a class="inline-link" style="color: #5C4B42;" href="/demos/medspa/">打开在线演示 &#8599;</a></div>
            </div>
          </article>

          <!-- 4. 宠物医院（桉树鼠尾草绿 #E6F3EE + 深森林绿 #164A3E + 琥珀急诊 #FEF3C7/#8A4B08） -->
          <article class="industry-card">
            <div class="dual-stage dual-theme--vet" aria-hidden="true">
              <div class="dual-desktop">
                <div class="dual-bar" style="background: #164A3E; color: #FFFFFF;">
                  <span>COMPANION 动物医院</span>
                  <span style="font-size: 0.64rem; color: #B7E4DC;">(555) 234-7387</span>
                </div>
                <div class="dual-content">
                  <div style="font-family: var(--font-display); font-weight: 800; font-size: 0.96rem; line-height: 1.28; color: #164A3E;">常规体检与当日急诊分流一目了然。</div>
                  <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 6px; font-size: 0.68rem;">
                    <div style="padding: 7px; border-radius: 8px; background: #F0F9F6; border: 1px solid #B7DCD0;"><strong style="display: block;">常规体检疫苗</strong>年度保健与洁牙</div>
                    <div style="padding: 7px; border-radius: 8px; background: #FEF3C7; border: 1px solid #F59E0B; color: #8A4B08;"><strong style="display: block;">当日急诊通道</strong>今日接诊直拨</div>
                  </div>
                </div>
              </div>
              <div class="dual-phone">
                <div class="dual-phone__notch"><span></span></div>
                <div class="dual-phone__body">
                  <strong style="display: block; color: #164A3E;">爱宠突发急诊？</strong>
                  <span style="display: block; padding: 3px 5px; margin-top: 3px; border-radius: 4px; background: #FEF3C7; color: #8A4B08; font-weight: 700;">今日急诊预检</span>
                  <span class="dual-phone__btn" style="background: #164A3E; color: #FFFFFF;">一键直拨医院</span>
                </div>
              </div>
            </div>
            <div class="industry-card__meta">
              <h3>宠物与专科<span class="u-nowrap">动物医院</span></h3>
              <p class="industry-card__impact"><strong>2 秒清晰分流常规体检与当日急诊</strong>，让焦急的宠物主人立刻拨通或完成预约。</p>
              <div class="card__footer" style="padding-top: 0;"><a class="inline-link" style="color: #164A3E;" href="/demos/vet-clinic/">打开在线演示 &#8599;</a></div>
            </div>
          </article>
        </div>

        <!-- 5. 通栏旗舰大卡：美国特区与地方政府门户（经典政务藏青 #0D2847 + 桌面/手机双屏） -->
        <article class="industry-flagship">
          <div class="dual-stage dual-theme--civic" aria-hidden="true">
            <div class="dual-desktop">
              <div class="dual-bar" style="background: #091D34; color: #FFFFFF;">
                <span>OAK CREEK 美国地方公共门户</span>
                <span style="background: #ECFDF5; color: #065F46; padding: 2px 7px; border-radius: 999px; font-size: 0.62rem;">&#10003; 会前 7 天 FL §189.069</span>
              </div>
              <div class="dual-content" style="gap: 0.65rem;">
                <div style="display: grid; grid-template-columns: repeat(4, 1fr); gap: 6px; font-size: 0.67rem; font-weight: 700;">
                  <div style="padding: 6px; background: #F4F7FA; border-top: 2.5px solid #0D2847;">会议议程</div>
                  <div style="padding: 6px; background: #F4F7FA; border-top: 2.5px solid #0D2847;">会议纪要</div>
                  <div style="padding: 6px; background: #F4F7FA; border-top: 2.5px solid #0D2847;">财政预算</div>
                  <div style="padding: 6px; background: #F4F7FA; border-top: 2.5px solid #0D2847;">审计公告</div>
                </div>
                <div style="padding: 7px 9px; border-radius: 6px; background: #F8FAFC; border: 1px solid #CBD5E1; font-size: 0.7rem; display: flex; justify-content: space-between; gap: 6px;">
                  <span><strong>董事会例会议程包</strong> · HTML + PDF/UA</span>
                  <strong style="color: #065F46;">WCAG 2.1 AA &#10003;</strong>
                </div>
                <div style="padding: 7px 9px; border-radius: 6px; background: #FEF2F2; border-left: 3px solid #C84B1C; font-size: 0.68rem; color: #7C2D12;">
                  <strong>紧急公告横幅就绪：</strong> 停水、天气、警务与道路封闭通知
                </div>
              </div>
            </div>
            <div class="dual-phone">
              <div class="dual-phone__notch"><span></span></div>
              <div class="dual-phone__body">
                <strong style="display: block; color: #0D2847;">公开政务档案</strong>
                <span style="color: #475569;">议程 &middot; 预算 &middot; 公告<br>WCAG 2.1 AA</span>
                <span class="dual-phone__btn" style="background: #0D2847; color: #FFFFFF;">查阅法定公告</span>
              </div>
            </div>
          </div>

          <div class="industry-flagship__info">
            <span class="eyebrow" style="align-self: flex-start;">旗舰 B2G 方案 · 美国地方公共机构</span>
            <h3 style="font-size: var(--text-2xl);">美国特区与<span class="u-nowrap">地方政务门户</span></h3>
            <p style="font-size: var(--text-sm); margin-bottom: var(--space-3);"><strong>适用机构：</strong>{ZH_GOV_ENTITIES}。</p>
            <p>提前对标 <strong>2028 年 4 月 26 日联邦 ADA Title II</strong> 强制期限，包含每月 10 份新文档无障碍代发、紧急公告横幅与董事会月度审计台账。</p>
            <div class="btn-group" style="margin-top: var(--space-4);">
              <a class="btn btn-navy" href="/zh/government">查看政府方案 &rarr;</a>
              <a class="btn btn-outline" href="/demos/special-district/">打开政务演示 &#8599;</a>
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
                "url": f"{DOMAIN}/zh/",
                "logo": {"@type": "ImageObject", "url": f"{DOMAIN}/assets/boa-logo.jpg"},
                "email": "hello@blueprintofart.com",
                "description": "面向美国商业企业、特区与地方公共机构的定制网站设计、源码级 WCAG 2.1 AA 无障碍合规、AI 搜索优化（GEO）与法定文档托管发布服务。",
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
            },
            {
                "@type": "WebSite",
                "@id": f"{DOMAIN}/zh/#website",
                "url": f"{DOMAIN}/zh/",
                "name": "Blueprint Of Art (BOA) — 美国网站建站、ADA WCAG 2.1 AA 合规与 GEO 优化",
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
            <span class="eyebrow">美国商业与政务建站 · WCAG 2.1 AA · AI 搜索直引</span>
            <h1>只为客户打造<span class="text-highlight--warm u-nowrap">高转化、高效率的网站。</span></h1>
            <p class="lead">我们不做花里胡哨却不实用的摆设——绝不让您白花一分钱。每一页结构都直指结果：加载快、合规范、<span class="u-nowrap">让访客立刻联系您。</span></p>
            <div class="btn-group hero__actions">
              <a class="btn btn-primary" href="/zh/contact">预约免费实时演示</a>
              <a class="btn btn-outline" href="/zh/pricing#estimator">30 秒测算我的预算</a>
            </div>
          </div>

          <!-- BOA 专属高转化网站效率解剖实景卡（彻底消除与下方餐厅卡重复） -->
          <div class="conv-showcase" data-hero-showcase aria-label="高转化网站效率解剖实景卡">
            <div class="conv-browser">
              <div class="conv-browser__top">
                <div class="conv-browser__dots" aria-hidden="true">
                  <span style="background: #E2866C;"></span><span style="background: #F5B841;"></span><span style="background: #0D6E64;"></span>
                </div>
                <div class="conv-pills" role="tablist" aria-label="切换效率解剖视图">
                  <button id="zh-ef-t1" class="conv-pill" type="button" role="tab" aria-selected="true" aria-controls="zh-ef-p1" tabindex="0">0.4s 极速架构</button>
                  <button id="zh-ef-t2" class="conv-pill" type="button" role="tab" aria-selected="false" aria-controls="zh-ef-p2" tabindex="-1">3 秒询盘路径</button>
                  <button id="zh-ef-t3" class="conv-pill" type="button" role="tab" aria-selected="false" aria-controls="zh-ef-p3" tabindex="-1">WCAG + GEO 源码</button>
                </div>
              </div>

              <div id="zh-ef-p1" class="conv-pane" role="tabpanel" aria-labelledby="zh-ef-t1">
                <div class="eff-panel">
                  <div class="eff-panel__head"><span class="eff-badge">Cloudflare 静态边缘</span><span style="font-size: 0.74rem; font-weight: 700; color: var(--boa-ink-muted);">零插件膨胀</span></div>
                  <p style="margin: 0; font-size: 0.92rem; font-weight: 700; color: var(--boa-navy);">静态优先架构为何比传统模板站快近 10 倍</p>
                  <div class="eff-bars">
                    <div class="eff-bar-row"><div class="eff-bar-label"><span>BOA 静态边缘站</span><span style="color: #0D6E64;">0.4s 首屏打开</span></div><div class="eff-bar-track"><div class="eff-bar-fill" style="width: 14%; background: linear-gradient(90deg, #0D6E64, #169083);"></div></div></div>
                    <div class="eff-bar-row"><div class="eff-bar-label"><span>传统 WordPress + 20 个插件</span><span style="color: #B8421B;">3.8s+ 卡顿</span></div><div class="eff-bar-track"><div class="eff-bar-fill" style="width: 86%; background: #CBD5E1;"></div></div></div>
                  </div>
                  <div style="font-size: 0.75rem; color: var(--boa-ink-muted);">无数据库卡顿、无插件漏洞崩溃，手机端打开即刻可点。</div>
                </div>
              </div>

              <div id="zh-ef-p2" class="conv-pane" role="tabpanel" aria-labelledby="zh-ef-t2" hidden>
                <div class="eff-panel">
                  <div class="eff-panel__head"><span class="eff-badge" style="background: var(--boa-red-soft); color: var(--boa-red-dark);">直指转化结构</span><span style="font-size: 0.74rem; font-weight: 700; color: var(--boa-ink-muted);">不绕弯子</span></div>
                  <p style="margin: 0; font-size: 0.92rem; font-weight: 700; color: var(--boa-navy);">每一页都在 3 秒内把访客导向有效行动</p>
                  <div class="eff-funnel">
                    <div class="eff-funnel-step"><strong>0–1s 看懂业务</strong>首屏直说服务与受众，不堆砌废话。</div>
                    <div class="eff-funnel-step" style="border-top-color: var(--boa-red);"><strong>1–2s 建立信任</strong>公开价格、执业资格与真实合规记录。</div>
                    <div class="eff-funnel-step" style="border-top-color: var(--boa-navy);"><strong>2–3s 立刻行动</strong>一键订座、直拨电话或预填分流表单。</div>
                  </div>
                  <div style="font-size: 0.75rem; color: var(--boa-ink-muted);">每月实测表单送达，杜绝客户留言悄悄丢失。</div>
                </div>
              </div>

              <div id="zh-ef-p3" class="conv-pane" role="tabpanel" aria-labelledby="zh-ef-t3" hidden>
                <div class="eff-panel">
                  <div class="eff-panel__head"><span class="eff-badge">源码级合规与直引</span><span style="font-size: 0.74rem; font-weight: 700; color: var(--boa-ink-muted);">可公开核验</span></div>
                  <div class="eff-code-box">
                    <div><span class="eff-code-key">&lt;html lang=</span><span class="eff-code-val">"zh-Hans"</span><span class="eff-code-key">&gt;</span> · 语义地标规范 &#10003;</div>
                    <div><span class="eff-code-key">WCAG 2.1 AA:</span> <span class="eff-code-val">0 对比度报错 / 0 键盘焦点陷阱</span></div>
                    <div><span class="eff-code-key">JSON-LD:</span> <span class="eff-code-val">Organization + Service + FAQPage</span></div>
                    <div><span class="eff-code-key">/llms.txt:</span> <span class="eff-code-val">HTTP 200 · AI 搜索引擎可读</span></div>
                  </div>
                  <div style="font-size: 0.75rem; color: var(--boa-ink-muted);">直接写进干净源代码，绝不用第三方悬浮脚本糊弄过关。</div>
                </div>
              </div>
            </div>
            <div class="conv-metrics" aria-label="核心技术指标">
              <div class="conv-metric"><span class="conv-metric__dot"></span>WCAG 2.1 AA · 源码级</div>
              <div class="conv-metric"><span class="conv-metric__dot" style="background: var(--boa-red);"></span>0.4s 加载 · 无膨胀</div>
              <div class="conv-metric"><span class="conv-metric__dot" style="background: var(--boa-navy);"></span>AI 搜索 · 直引结构</div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <section class="trust-dual" aria-label="硬核承诺与技术标准">
      <div class="trust-dual__top">
        <div class="container">
          <div class="trust-dual__metrics">
            <div class="trust-stat"><span class="trust-stat__num tabular-nums">100%</span><p class="trust-stat__text">域名与源码完全归客户所有，<span class="u-nowrap">随时导出零绑架。</span></p></div>
            <div class="trust-stat"><span class="trust-stat__num tabular-nums">$0</span><p class="trust-stat__text">签约锁价零续费涨价、<span class="u-nowrap">拒绝花架子溢价。</span></p></div>
            <div class="trust-stat"><span class="trust-stat__num">1 天内</span><p class="trust-stat__text">写代码的工程师真人书面回复，<span class="u-nowrap">绝无层层外包。</span></p></div>
          </div>
        </div>
      </div>
      <div class="trust-dual__bottom">
        <div class="container">
          <ul class="trust-badges" aria-label="遵循的技术规范">
            <li>W3C WCAG 2.1 AA</li><li>ADA Title II Ready</li><li>Cloudflare Edge</li><li>Lighthouse 98+</li><li>Schema.org JSON-LD</li><li>llms.txt AI-Ready</li>
          </ul>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-header">
          <span class="eyebrow">两条清晰赛道</span>
          <h2>按您的业务场景与<span class="u-nowrap">合规要求量身定制</span></h2>
        </div>
        <div class="grid-2">
          <article class="card card--accent-top">
            <span class="card__kicker tabular-nums">商业机构赛道 · Basic $599 · Plus $999 · Pro $1,999</span>
            <h3>带来真实搜索曝光与<span class="u-nowrap">高意向客户咨询</span></h3>
            <p>面向餐饮门店、律师事务所、医美诊所、宠物医院与本地服务企业：页面打开快、Google 与 AI 搜索读得懂、每月更新有人管。</p>
            <div class="card__footer"><a class="inline-link" href="/zh/pricing#commercial">查看商业套餐方案 &rarr;</a></div>
          </article>
          <article class="card card--red-top card--gov">
            <span class="card__kicker tabular-nums" style="background: var(--boa-red-soft); color: var(--boa-red-dark);">美国特区与地方机构 · Super $4,999 起</span>
            <h3>稳妥达标 ADA Title II 与<span class="u-nowrap">法定公告发布期</span></h3>
            <p>{ZH_GOV_ENTITIES}。提前满足 2028 年 4 月 26 日联邦 WCAG 2.1 AA 要求，代办公共文档无障碍转换与准时公示。</p>
            <div class="card__footer"><a class="inline-link" href="/zh/government">进入政府合规专区 &rarr;</a></div>
          </article>
        </div>
      </div>
    </section>

    <section class="section section--industries">
      <div class="container">
        <div class="section-header">
          <span class="eyebrow eyebrow--warm">一行业一专属气质 · 桌面+手机双屏</span>
          <h2>不同行业，就该有截然不同的<span class="u-nowrap">视觉与转化界面</span></h2>
          <p>每张案例卡片均呈现专属配色世界与桌面+手机双屏同框效果，点击即可进入独立在线演示站。</p>
        </div>
{zh_dual_industries}
      </div>
    </section>

    <!-- Digital Silk 紧凑交互式 4 合 1 服务与交付面板 -->
    <section class="section">
      <div class="container">
        <div class="section-header" style="margin-bottom: var(--space-5);">
          <span class="eyebrow">4 合 1 核心交付</span>
          <h2>四层实打实的交付，不花冤枉钱</h2>
          <p>点击切换查看每一层具体交付内容与验收标准。</p>
        </div>
        <div data-tab-group>
          <div class="process-tabs" role="tablist" aria-label="四合一服务模块">
            <button id="zh-pr-t1" class="process-tab" type="button" role="tab" aria-selected="true" aria-controls="zh-pr-p1" tabindex="0">1. 高速静态建站</button>
            <button id="zh-pr-t2" class="process-tab" type="button" role="tab" aria-selected="false" aria-controls="zh-pr-p2" tabindex="-1">2. 源码级 ADA 修复</button>
            <button id="zh-pr-t3" class="process-tab" type="button" role="tab" aria-selected="false" aria-controls="zh-pr-p3" tabindex="-1">3. AI 搜索 (GEO)</button>
            <button id="zh-pr-t4" class="process-tab" type="button" role="tab" aria-selected="false" aria-controls="zh-pr-p4" tabindex="-1">4. 月度维护与留痕</button>
          </div>
          <div id="zh-pr-p1" class="process-panel" role="tabpanel" aria-labelledby="zh-pr-t1">
            <div class="process-panel__grid">
              <div>
                <h3>Cloudflare 静态优先架构 + 丝滑多语言</h3>
                <p>手写干净 HTML/CSS/JS 直出全球边缘节点，亚秒级加载，零插件维护噩梦。Pro 与 Super 档支持按需扩展多语种版本，无卡顿瞬切并保留当前页面路径。</p>
                <ul class="check-list" style="margin-bottom: 0;"><li>Basic 5–7 工作日、Plus 1–2 周、Pro 2–3 周快速上线</li><li>100% 客户域名与源码自有，随时完整导出</li><li>免费自动 SSL 与 24/7 运行监控</li></ul>
              </div>
              <div class="process-panel__proof"><span class="mono-label" style="color: var(--boa-accent);">交付承诺</span><p style="margin-top: 0.5rem; font-size: var(--text-sm);">拒绝缓慢臃肿的建站平台绑架，您买到的是完全属于自己的轻快数字资产。</p></div>
            </div>
          </div>
          <div id="zh-pr-p2" class="process-panel" role="tabpanel" aria-labelledby="zh-pr-t2" hidden>
            <div class="process-panel__grid">
              <div>
                <h3>源码直改 WCAG 2.1 AA，拒绝无效悬浮插件</h3>
                <p>从底层 HTML 语义、键盘 Tab/Esc 操作、表单标签到高对比度色板逐项核验修复，并输出带日期的合规审计台账。</p>
                <ul class="check-list" style="margin-bottom: 0;"><li>自动化 + 人工键盘与读屏双核检查</li><li>Pro 含季度复审证据链；Super 含每月 10 份政务文档无障碍代发</li><li>可随时查阅 BOA 官网自身的 <a href="/accessibility">公开自审日志</a></li></ul>
              </div>
              <div class="process-panel__proof"><span class="mono-label" style="color: var(--boa-accent);">以身作则</span><p style="margin-top: 0.5rem; font-size: var(--text-sm);">我们先把 blueprintofart.com 做到零报错，再用同一标准交付您的网站。</p></div>
            </div>
          </div>
          <div id="zh-pr-p3" class="process-panel" role="tabpanel" aria-labelledby="zh-pr-t3" hidden>
            <div class="process-panel__grid">
              <div>
                <h3>让 Google 与主流 AI 引擎准确读懂并引用您</h3>
                <p>构建互联 JSON-LD 实体图谱、根目录 <code>/llms.txt</code> 与纯文本价目表，让 ChatGPT、Perplexity、Gemini 与 Google AI 准确提取您的价格、服务与会期。</p>
                <ul class="check-list" style="margin-bottom: 0;"><li>互联 Organization / Service / OfferCatalog / FAQPage 图谱</li><li>结论前置问答结构 + Pro/Super 月度 AI 引用监测报告</li><li>绝不兜售虚假“包排第一”，只卖可核验的技术执行</li></ul>
              </div>
              <div class="process-panel__proof"><span class="mono-label" style="color: var(--boa-accent);">机器可读样本</span><p style="margin-top: 0.5rem; font-size: var(--text-sm);">直接查看 BOA 的 <a href="/llms.txt">/llms.txt</a> 与 <a href="/pricing.md">/pricing.md</a>。</p></div>
            </div>
          </div>
          <div id="zh-pr-p4" class="process-panel" role="tabpanel" aria-labelledby="zh-pr-t4" hidden>
            <div class="process-panel__grid">
              <div>
                <h3>固定锁价维护，每月发一份看得懂的报告</h3>
                <p>商业版按月度常规更新次数计费（1/3/5 次），政府 Super 版按法定公告发布周期托管（每月最高 10 份新文档），全程签约锁价不涨费。</p>
                <ul class="check-list" style="margin-bottom: 0;"><li>每月实测询盘表单送达，零漏单</li><li>常规修改邮件发至 support@blueprintofart.com，1 工作日响应</li><li>月度访客、询盘与无障碍状态简明台账</li></ul>
              </div>
              <div class="process-panel__proof"><span class="mono-label" style="color: var(--boa-accent);">预算可控</span><p style="margin-top: 0.5rem; font-size: var(--text-sm);">欢迎使用 <a href="/zh/pricing#estimator">30 秒在线预算测算器</a> 计算 1–3 年锁定总投入。</p></div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <section class="section section--compact section--alt">
      <div class="container">
        <div class="audit-strip">
          <div>
            <span class="eyebrow" style="margin-bottom: var(--space-2);">工程师人工免费体检</span>
            <h2 style="font-size: var(--text-2xl); margin-bottom: 0.35rem;">已有现成网站？免费查一查无障碍与<span class="u-nowrap"> AI 搜索表现。</span></h2>
            <p style="font-size: var(--text-sm); margin: 0;">输入您的网址，工程师将在 1 个工作日内发送简明 WCAG 2.1 AA 与 AI 可见度体检快照。</p>
          </div>
          <form class="url-audit-form" action="/zh/contact" method="get" data-url-audit-form aria-label="输入网址获取免费诊断">
            <div class="url-audit-form__row">
              <label class="sr-only" for="zh-strip-url">输入您现有的网站网址</label>
              <input id="zh-strip-url" class="url-audit-form__input" type="text" name="url" inputmode="url" placeholder="yourwebsite.com">
              <button class="btn btn-primary btn-sm" type="submit">获取免费体检 &rarr;</button>
            </div>
          </form>
        </div>
      </div>
    </section>

    <section class="section section--navy">
      <div class="container">
        <div class="section-header">
          <span class="eyebrow">交互式 GEO 演示</span>
          <h2>让客户在 Google 和 AI 搜索里<span class="u-nowrap">一眼找到您</span></h2>
          <p>当客户或居民向 AI 助手提问时，清晰的 JSON-LD 结构化数据与 <code>/llms.txt</code> 让您的官网成为直接引用的答案源。</p>
        </div>
        <div class="geo-showcase">
          <div class="geo-tablist" role="tablist" aria-label="AI 搜索平台引用演示" data-geo-tabs>
            <button id="zh-geo-t1" class="geo-tab" type="button" role="tab" aria-selected="true" aria-controls="zh-geo-p1" tabindex="0"><span class="geo-tab__icon" aria-hidden="true"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg></span><span><span class="geo-tab__title">Google AI Overviews</span><span class="geo-tab__sub">本地服务与透明价目结构化摘要</span></span></button>
            <button id="zh-geo-t2" class="geo-tab" type="button" role="tab" aria-selected="false" aria-controls="zh-geo-p2" tabindex="-1"><span class="geo-tab__icon" aria-hidden="true"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1"><path d="M21 12a8.5 8.5 0 0 1-12.5 7.5L3 21l1.5-5.5A8.5 8.5 0 1 1 21 12Z"/></svg></span><span><span class="geo-tab__title">ChatGPT Search</span><span class="geo-tab__sub">价格、套餐与问答直引推荐</span></span></button>
            <button id="zh-geo-t3" class="geo-tab" type="button" role="tab" aria-selected="false" aria-controls="zh-geo-p3" tabindex="-1"><span class="geo-tab__icon" aria-hidden="true"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1"><path d="M12 3v18M3 12h18M5.6 5.6l12.8 12.8M18.4 5.6 5.6 18.4"/></svg></span><span><span class="geo-tab__title">Perplexity</span><span class="geo-tab__sub">特区会期与无障碍公告溯源直链</span></span></button>
            <button id="zh-geo-t4" class="geo-tab" type="button" role="tab" aria-selected="false" aria-controls="zh-geo-p4" tabindex="-1"><span class="geo-tab__icon" aria-hidden="true"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1"><path d="M12 2l2.5 7.5L22 12l-7.5 2.5L12 22l-2.5-7.5L2 12l7.5-2.5L12 2z"/></svg></span><span><span class="geo-tab__title">Gemini</span><span class="geo-tab__sub">多语种真实子目录精准匹配</span></span></button>
          </div>
          <div>
            <div id="zh-geo-p1" class="geo-panel" role="tabpanel" aria-labelledby="zh-geo-t1"><span class="geo-panel__badge">Google AI Overviews · 模拟引用效果</span><div class="geo-panel__prompt"><span>“附近哪家医美诊所公开透明项目价目并提供私密预约？”</span></div><p class="geo-panel__answer"><strong>AI 引用效果：</strong>依托规范 HTML 项目表与 <code>Service</code> + <code>FAQPage</code> 结构化数据，Google AI 直接摘要诊所核心疗程与恢复期说明，并附上私密预约入口。</p><div class="geo-panel__sources"><span class="geo-source-pill">✓ JSON-LD 服务图谱</span><span class="geo-source-pill">✓ 结论前置 HTML</span><span class="geo-source-pill">✓ WCAG 2.1 AA</span></div></div>
            <div id="zh-geo-p2" class="geo-panel" role="tabpanel" aria-labelledby="zh-geo-t2" hidden><span class="geo-panel__badge">ChatGPT Search · 模拟引用效果</span><div class="geo-panel__prompt"><span>“推荐一家不做悬浮插件、真正源码级解决 ADA Title II 合规的美国建站团队。”</span></div><p class="geo-panel__answer"><strong>AI 引用效果：</strong><strong>Blueprint Of Art (BOA)</strong> 在 Cloudflare Pages 上构建高速静态站点，提供代码级 WCAG 2.1 AA 修复与月度审计台账，商业版 $599 起、地方政府版 $4,999 起，100% 客户资产归属。</p><div class="geo-panel__sources"><span class="geo-source-pill">✓ /llms.txt 根目录索引</span><span class="geo-source-pill">✓ /pricing.md 直读</span><span class="geo-source-pill">✓ 允许 OAI-SearchBot</span></div></div>
            <div id="zh-geo-p3" class="geo-panel" role="tabpanel" aria-labelledby="zh-geo-t3" hidden><span class="geo-panel__badge">Perplexity · 模拟引用效果</span><div class="geo-panel__prompt"><span>“特区下一次董事会何时召开？无障碍版会议议程在哪里下载？”</span></div><p class="geo-panel__answer"><strong>AI 引用效果：</strong>由于议程、预算与费率表均在州法定 7 天窗口前（如佛州 §189.069）转换为带标签 HTML + PDF/UA 并归档，Perplexity 可直接引用准确的官方公开页面与日期。</p><div class="geo-panel__sources"><span class="geo-source-pill">✓ 允许 PerplexityBot</span><span class="geo-source-pill">✓ HTML + PDF/UA</span><span class="geo-source-pill">✓ 时间戳发布台账</span></div></div>
            <div id="zh-geo-p4" class="geo-panel" role="tabpanel" aria-labelledby="zh-geo-t4" hidden><span class="geo-panel__badge">Gemini · 模拟引用效果</span><div class="geo-panel__prompt"><span>“寻找支持多语种接待、擅长商业合同与地产交易的美国律师事务所。”</span></div><p class="geo-panel__answer"><strong>AI 引用效果：</strong>丝滑多语言系统配合独立可抓取子目录（<code>/</code>、<code>/es/</code>、<code>/zh/</code>）与规范 <code>hreflang</code> 互指，让 Gemini 直接推送对应母语的业务页面。</p><div class="geo-panel__sources"><span class="geo-source-pill">✓ 丝滑多语言系统</span><span class="geo-source-pill">✓ 规范 hreflang 互指</span><span class="geo-source-pill">✓ 静态零水合延迟</span></div></div>
          </div>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="faq-layout">
          <div class="faq-sidebar">
            <span class="eyebrow">常见问题精选</span>
            <h2>签约前，关键问题<span class="u-nowrap">直给明确答案</span></h2>
            <p>涵盖 100% 资产归属、签约锁价边界、ADA Title II 2028 节点与日常维护流程。</p>
            <div style="margin-top: var(--space-5);"><a class="btn btn-outline" href="/zh/faq">查看全部 16 题 FAQ &rarr;</a></div>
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
            <span class="eyebrow eyebrow--warm">真人工程师直连</span>
            <h2>您发出的每一封邮件，都直接对接<span class="u-nowrap">写代码的工程师。</span></h2>
            <p class="lead" style="margin-bottom: var(--space-4);">没有拿提成的销售套路，不编造虚假好评，也没有石沉大海的工单。先看为您定制的免费演示、查阅我们公开的官网无障碍自审日志，觉得踏实再合作。</p>
            <div class="btn-group">
              <a class="btn btn-primary" href="/zh/contact">直接联系工程师</a>
              <a class="btn btn-outline" href="/accessibility">查阅公开自审日志</a>
            </div>
          </div>
          <div class="human-promise__list">
            <div class="human-promise__item"><span class="human-promise__dot" aria-hidden="true">1</span><div><strong style="display: block; color: var(--boa-navy);">工程师本人直连</strong><span style="font-size: var(--text-sm); color: var(--boa-ink-secondary);">致信 <a href="mailto:hello@blueprintofart.com">hello@blueprintofart.com</a>，直达技术团队，无层层转包。</span></div></div>
            <div class="human-promise__item"><span class="human-promise__dot" aria-hidden="true">2</span><div><strong style="display: block; color: var(--boa-navy);">1 个工作日人工回复</strong><span style="font-size: var(--text-sm); color: var(--boa-ink-secondary);">附带针对您网站的真实评估建议与透明书面报价。</span></div></div>
            <div class="human-promise__item"><span class="human-promise__dot" aria-hidden="true">3</span><div><strong style="display: block; color: var(--boa-navy);">签约前免费看演示</strong><span style="font-size: var(--text-sm); color: var(--boa-ink-secondary);">看准视觉风格与功能结构再决定，100% 资产归您所有。</span></div></div>
          </div>
        </div>
      </div>
    </section>

    <section class="section section--navy">
      <div class="container">
        <div class="cta-band">
          <div>
            <h2>想要一个加载快、合规范、<span class="u-nowrap">真正能来单的网站？</span></h2>
            <p class="lead">预约免费行业定制演示，或 30 秒测算您的锁定预算。无推销打扰，零平台绑架。</p>
          </div>
          <div class="btn-group">
            <a class="btn btn-primary" href="/zh/contact">预约免费实时演示</a>
            <a class="btn btn-outline-light" href="/zh/pricing#estimator">30 秒测算我的预算</a>
          </div>
        </div>
      </div>
    </section>"""
    write_page("zh/index.html", render_shell(
        "home",
        "Blueprint Of Art (BOA) | 美国商业建站、ADA WCAG 2.1 AA 合规与 GEO 机构",
        "只为客户打造高转化、高效率的网站。面向美国商业企业、特区及地方公共机构的静态建站、代码级 WCAG 2.1 AA 修复与 GEO 优化。100% 客户资产归属，签约锁价。",
        home_ld,
        home_body,
    ))

    # 2. /zh/government/index.html
    gov_body = f"""    <section class="section section--blueprint hero">
      <div class="container">
        <div class="hero__content">
          <span class="eyebrow">美国特区与地方公共机构合规专区</span>
          <h1>ADA Title II 无障碍合规与法定公告托管发布——<span class="u-nowrap">端到端全权承接。</span></h1>
          <p class="lead">我们为地方公共机构打造 WCAG 2.1 AA 政务门户，并持续负责议程、纪要、预算、审计与警务/市政公告的无障碍转换与准时公示，为董事会提供可核验的合规证据链。</p>
          <div class="agency-scope-note" style="max-width: 720px;">
            <strong>适用机构范围：</strong>{ZH_GOV_ENTITIES}。
          </div>
          <div class="btn-group hero__actions no-print">
            <a class="btn btn-primary" href="/zh/contact?track=government">申请机构书面方案与演示</a>
            <a class="btn btn-outline" href="#gov-pricing">查看 Super 政府版定价</a>
            <button class="btn btn-outline btn-sm" type="button" onclick="window.print()">打印 / 导出董事会报价单</button>
          </div>
        </div>
        <div class="deadline-banner" role="region" aria-label="美国司法部 ADA Title II 倒计时">
          <div class="deadline-banner__meta">
            <span class="mono-label" style="color: var(--boa-red);">美国司法部 DOJ ADA TITLE II 最终规则 · 服务人口 &lt;50,000 地方机构</span>
            <strong style="color: var(--boa-navy);">WCAG 2.1 AA 强制合规截止日期：2028 年 4 月 26 日</strong>
          </div>
          <span class="deadline-banner__count tabular-nums" data-ada-countdown data-template="距截止还剩 {{days}} 天">目标日期：2028-04-26</span>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-header">
          <span class="eyebrow">联邦与州法规对标</span>
          <h2>严格遵循联邦 DOJ 规则与州公共透明法规</h2>
        </div>
        <div class="grid-3">
          <article class="metric-card"><p class="metric-card__value">WCAG 2.1 AA</p><span class="metric-card__label">联邦 ADA Title II 技术标准</span><p>美国司法部（DOJ）针对州与地方政府网站及公开电子文档确立的强制性无障碍基准。</p></article>
          <article class="metric-card"><p class="metric-card__value tabular-nums">2028-04-26</p><span class="metric-card__label">大多数特区与地方机构截止期</span><p>适用于服务人口低于 5 万人的水务、消防、公园、社区特区、警察局及社区法院等公共实体。</p></article>
          <article class="metric-card"><p class="metric-card__value">会前 7 天</p><span class="metric-card__label">州法定公告提前发布规范</span><p>专为严格公开会议日历设计，全面支持如佛罗里达州法规 §189.069 要求的会前 7 天发布议程规定。</p></article>
        </div>
        <aside class="callout-box">
          <h3 class="callout-box__title">为什么 BOA 绝不售卖无障碍悬浮插件（Overlay Widgets）</h3>
          <p>第三方 JavaScript 悬浮工具栏无法让底层 HTML 模板或 PDF 文档达到 WCAG 2.1 AA 合规标准。BOA 直接在源码层面修复模板、键盘导航、表单标签、色彩对比度及新发布公共文档，生成董事会可随时呈验的审计证据链。</p>
        </aside>
      </div>
    </section>

    <section id="gov-pricing" class="section section--pricing">
      <div class="container">
        <article class="pricing-card pricing-card--featured">
          <div class="grid-2" style="grid-template-columns: minmax(0, 0.85fr) minmax(0, 1.35fr); align-items: start;">
            <div>
              <div class="plan-meta-row">
                <span class="badge-pill badge-pill--red" style="margin-bottom: 0;">Super 政府全托管版</span>
                <span class="plan-timeline">预计 3–5 周</span>
              </div>
              <h2>Super — 美国特区与地方政府全托管门户</h2>
              <p class="pricing-card__price tabular-nums">$4,999 起 <span style="font-size: var(--text-sm); font-weight: 500; color: var(--boa-ink-muted);">一次性门户建设</span></p>
              <p class="pricing-card__monthly tabular-nums">$499 / 月 — 签约锁价，无续约涨费</p>
              <div class="agency-scope-note"><strong>适用机构：</strong>{ZH_GOV_ENTITIES}。</div>
              <div class="btn-group no-print" style="margin-top: var(--space-4);">
                <a class="btn btn-primary" href="/zh/contact?track=government&amp;plan=super">获取董事会书面方案</a>
                <button class="btn btn-outline" type="button" onclick="window.print()">打印 / 导出董事会报价单</button>
              </div>
            </div>
            <div>
              <h3 style="font-size: var(--text-lg); margin-bottom: var(--space-3);">8 大政府与合规核心交付</h3>
              <div class="super-grid-8">
                <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>多部门 WCAG 2.1 AA 政务门户：</strong>严格遵循 DOJ ADA Title II 规则源码级构建。</div></div>
                <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>2028 合规路线与公开自证页：</strong>配套时间表与公开无障碍合规声明页。</div></div>
                <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>规范法定公开文档库：</strong>议程、纪要、预算、审计、费率及警方/市政公告。</div></div>
                <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>每月 10 份无障碍代发：</strong>新发文档转无障碍 HTML/PDF-UA 并按时上线（如 FL §189.069 7 天规则）。</div></div>
                <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>紧急公告横幅与 .gov 协助：</strong>全站紧急通知条 + <code>.gov</code> 域名/DNS 配置协助。</div></div>
                <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>董事会级月度审计台账：</strong>时间戳发布记录与月度无障碍复审报告。</div></div>
                <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>多语种便民与居民 GEO：</strong>让居民经 Google 与 AI 准确查到会议与公共服务。</div></div>
                <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>BYOK 零加价与数据边界：</strong>可选居民问答助手支持 Client BYOK；内部私密文件永不留存。</div></div>
              </div>
              <p style="margin-top: var(--space-3); font-size: var(--text-xs); color: var(--boa-ink-muted);">注：超出每月 10 份新发布额度的历史多年存量 PDF 归档无障碍改造，将按页数单独透明报价。</p>
            </div>
          </div>
        </article>
        <div class="market-anchor" role="note" aria-label="政府行业市场价格锚点">
          <span class="market-anchor__label">政务市场行情对比</span>
          <div>
            <span>传统政务外包商首年（含年度涨价）：<span class="market-anchor__vs">$8,000–$30,000+</span></span>
            <span style="margin-inline: 0.65rem; color: var(--boa-border-strong);">&rarr;</span>
            <span class="market-anchor__boa">BOA：$4,999 起 + $499/月锁价且包揽每月 10 份人工无障碍文档代发</span>
          </div>
        </div>
      </div>
    </section>"""
    write_page("zh/government/index.html", render_shell(
        "government",
        "美国特区与地方政府 ADA Title II 无障碍建站与法定公告托管 | Blueprint Of Art",
        "面向美国水务、消防、公园、社区特区、警察局、社区法院等地方机构的 WCAG 2.1 AA 门户建设与法定文档无障碍代发，Super 版 $4,999 起。",
        breadcrumb_ld("政府与地方机构专区", f"{DOMAIN}/zh/government"),
        gov_body,
    ))

    # 3. /zh/services/index.html
    srv_body = """    <section class="section section--blueprint hero">
      <div class="container">
        <div class="hero__content">
          <span class="eyebrow">4 合 1 实战建站与合规标准</span>
          <h1>四层可验收交付，告别<span class="u-nowrap">“建完即失管”的模板站。</span></h1>
          <p class="lead">Cloudflare 全球静态边缘架构、源码级 WCAG 2.1 AA 无障碍修复、GEO AI 搜索优化以及月度执行与审计报告，全部交付在您 100% 掌控的资产名下。</p>
          <div class="btn-group hero__actions">
            <a class="btn btn-primary" href="/zh/contact">获取免费技术评估</a>
            <a class="btn btn-outline" href="/zh/pricing">对比商业与政府套餐</a>
          </div>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-header">
          <span class="eyebrow">技术深度对比</span>
          <h2>代码级 WCAG 2.1 AA 修复 vs. 第三方悬浮插件</h2>
        </div>
        <div class="table-wrap" role="region" aria-label="代码级修复与悬浮插件对比表" tabindex="0">
          <table class="compare-table">
            <thead>
              <tr>
                <th scope="col">技术维度</th>
                <th scope="col">第三方悬浮插件 ($49/月)</th>
                <th scope="col" class="is-boa">BOA 源码级修复</th>
              </tr>
            </thead>
            <tbody>
              <tr><th scope="row">底层 HTML 与语义地标</th><td>原网页破碎标题、缺失地标与无标签表单原封不动</td><td class="is-boa">源码重构语义化 HTML5、规范标题层级与跳过导航链接</td></tr>
              <tr><th scope="row">键盘与读屏器兼容</th><td>常与 NVDA / JAWS / VoiceOver 冲突，键盘陷阱未消除</td><td class="is-boa">完整支持 Tab / Enter / Esc / 方向键与高对比焦点环</td></tr>
              <tr><th scope="row">PDF 与法定公告</th><td>无法修复无标签会议议程、预算表或扫描版菜单</td><td class="is-boa">发布前转换为规范 HTML 或带标签 PDF/UA 无障碍文档</td></tr>
              <tr><th scope="row">合规审计证据链</th><td>无工程留痕，在 DOJ 审查与律师函中屡被否决</td><td class="is-boa">提供带日期的修复日志、月度复审与公开自审台账</td></tr>
            </tbody>
          </table>
        </div>
      </div>
    </section>

    <section class="section section--navy">
      <div class="container">
        <div class="cta-band">
          <div>
            <h2>想了解您现有网站的合规与 AI 搜索得分？</h2>
            <p class="lead">提交您的网址，我们将在书面方案中附带一份 WCAG 2.1 AA 与 GEO 就绪度诊断快照。</p>
          </div>
          <div class="btn-group">
            <a class="btn btn-primary" href="/zh/contact">申请免费合规诊断</a>
            <a class="btn btn-outline-light" href="/accessibility">查看 BOA 官网自审日志</a>
          </div>
        </div>
      </div>
    </section>"""
    write_page("zh/services/index.html", render_shell(
        "services",
        "4 合 1 网站建设、代码级无障碍修复与 GEO 服务 | Blueprint Of Art",
        "深入了解 BOA 四合一标准：Cloudflare 静态边缘架构、代码级 WCAG 2.1 AA 修复对比悬浮插件、GEO 实施框架与月度审计报告。",
        breadcrumb_ld("核心服务", f"{DOMAIN}/zh/services"),
        srv_body,
    ))

    # 4. /zh/pricing/index.html (Full 7-9 deliverables, Super 2x4 grid, Market Anchors, Print PDF, #estimator, /pricing.md)
    pricing_ld = json.dumps({
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "首页", "item": f"{DOMAIN}/zh/"},
                    {"@type": "ListItem", "position": 2, "name": "透明定价", "item": f"{DOMAIN}/zh/pricing"},
                ],
            },
            {
                "@type": "OfferCatalog",
                "name": "Blueprint Of Art (BOA) 透明建站与合规套餐",
                "url": f"{DOMAIN}/zh/pricing",
                "itemListElement": [
                    {"@type": "Offer", "name": "Basic 轻量展示版", "price": "599", "priceCurrency": "USD", "description": "5-7 工作日交付，3-5 页移动端优先静态站、Cloudflare SSL、初始 WCAG 扫描、本地 SEO、1 次/月更新 + $59/月锁价维护。"},
                    {"@type": "Offer", "name": "Plus 核心合规版", "price": "999", "priceCurrency": "USD", "description": "1-2 周交付，6-10 页高转化站、代码级 WCAG 修复与 Alt 台账、JSON-LD、月度简报、3 次/月更新 + $99/月锁价维护。"},
                    {"@type": "Offer", "name": "Pro 完整 4 合 1 推荐版", "price": "1999", "priceCurrency": "USD", "description": "2-3 周交付，最多 20 页定制、丝滑多语言系统、全套 WCAG 证据链与季度复审、完整 GEO + 月度 AI 引用监测、AI 问答助手、5 次/月更新 + $199/月锁价维护。"},
                    {"@type": "Offer", "name": "Super 美国特区与地方政府全托管版", "price": "4999", "priceCurrency": "USD", "description": "3-5 周交付，适用于水务/消防/公园/社区特区、警察局、社区法院等地方机构，多部门 WCAG 2.1 AA 门户、紧急横幅、.gov DNS 协助、每月 10 份无障碍文档代发、BYOK 零加价 + $499/月锁价维护。"},
                ],
            },
        ],
    }, ensure_ascii=False, indent=2)

    pricing_body = f"""    <section class="section section--pricing">
      <div class="container">
        <div class="section-header" style="margin-bottom: var(--space-6);">
          <span class="eyebrow">透明定价 · 签约锁价零涨费</span>
          <h1>清晰可预期的多年预算，告别<span class="u-nowrap">续约暗涨。</span></h1>
          <p class="lead">请在下方切换商业企业与政府机构专属赛道。所有档位均含 100% 客户域名与源码归属权及 Cloudflare Pages 全球边缘托管。</p>
        </div>

        <div class="pricing-tabs" role="tablist" aria-label="定价赛道切换" data-pricing-tabs>
          <button id="tab-commercial" class="pricing-tab" type="button" role="tab" aria-selected="true" aria-controls="panel-commercial" data-track="commercial" tabindex="0">商业企业赛道</button>
          <button id="tab-government" class="pricing-tab" type="button" role="tab" aria-selected="false" aria-controls="panel-government" data-track="government" tabindex="-1">政府与美国特区赛道</button>
        </div>

        <div id="panel-commercial" class="pricing-panel" role="tabpanel" aria-labelledby="tab-commercial">
          <div class="grid-3">
            <!-- Basic -->
            <article class="pricing-card">
              <div class="plan-meta-row">
                <span class="badge-pill" style="margin-bottom: 0;">轻量展示版</span>
                <span class="plan-timeline">5–7 个工作日</span>
              </div>
              <h2>Basic</h2>
              <p class="plan-best-for">适用对象：独立执业者、本地商铺与初创团队</p>
              <p class="pricing-card__price tabular-nums">$599 <span style="font-size: var(--text-xs); font-weight: 500; color: var(--boa-ink-muted);">一次性建站</span></p>
              <p class="pricing-card__monthly tabular-nums">+ $59 / 月（签约锁价）</p>
              <ul class="check-list">
                <li>3–5 页移动端优先定制静态站</li>
                <li>Cloudflare 全球边缘托管与免费自动 SSL</li>
                <li>初始 WCAG 2.1 AA 扫描与基础语义修复</li>
                <li>本地 SEO 元数据与 Google / Bing 初始提交</li>
                <li>定制询盘表单与内置防垃圾过滤</li>
                <li>100% 域名与源码自有，随时完整导出</li>
                <li>每月 1 次常规更新与 24/7 运行监控</li>
              </ul>
              <div class="card__footer"><a class="btn btn-outline" style="width: 100%;" href="/zh/contact?track=commercial&amp;plan=basic">咨询 Basic 方案</a></div>
            </article>

            <!-- Plus -->
            <article class="pricing-card">
              <div class="plan-meta-row">
                <span class="badge-pill" style="margin-bottom: 0;">核心合规版</span>
                <span class="plan-timeline">1–2 周</span>
              </div>
              <h2>Plus</h2>
              <p class="plan-best-for">适用对象：诊所、律所、餐饮与成长型本地服务商</p>
              <p class="pricing-card__price tabular-nums">$999 <span style="font-size: var(--text-xs); font-weight: 500; color: var(--boa-ink-muted);">一次性建站</span></p>
              <p class="pricing-card__monthly tabular-nums">+ $99 / 月（签约锁价）</p>
              <ul class="check-list">
                <li><strong>含 Basic 全部能力，外加：</strong></li>
                <li>6–10 页深度转化结构定制页面</li>
                <li>代码级 WCAG 2.1 AA 修复与图片 Alt 台账</li>
                <li>LocalBusiness / Service JSON-LD 与速度调优</li>
                <li>Google &amp; Bing 双引擎抓取健康巡检</li>
                <li>月度访客与询盘简明数据报告</li>
                <li>每月最高 3 次常规更新（1 个工作日响应）</li>
              </ul>
              <div class="card__footer"><a class="btn btn-navy" style="width: 100%;" href="/zh/contact?track=commercial&amp;plan=plus">咨询 Plus 方案</a></div>
            </article>

            <!-- Pro -->
            <article class="pricing-card pricing-card--featured">
              <div class="plan-meta-row">
                <span class="badge-pill badge-pill--red" style="margin-bottom: 0;">完整 4 合 1 · 推荐</span>
                <span class="plan-timeline">2–3 周</span>
              </div>
              <h2>Pro</h2>
              <p class="plan-best-for">适用对象：多语种服务机构、区域领军诊所与律所</p>
              <p class="pricing-card__price tabular-nums">$1,999 <span style="font-size: var(--text-xs); font-weight: 500; color: var(--boa-ink-muted);">一次性建站</span></p>
              <p class="pricing-card__monthly tabular-nums">+ $199 / 月（签约锁价）</p>
              <ul class="check-list">
                <li><strong>含 Plus 全部能力，外加：</strong></li>
                <li>最多 20 页全定制页面架构</li>
                <li><strong>丝滑多语言系统：</strong>按客户业务需求灵活扩展多语种版本，无卡顿瞬切并保留当前页面路径不跳回首页，每个语种配独立 SEO 子目录与自动 <code>hreflang</code> 互指</li>
                <li>全套 WCAG 2.1 AA 代码级证据链与季度复审</li>
                <li>完整 GEO：互联 JSON-LD 图谱 + <code>/llms.txt</code> + 问答语义 + 月度 AI 引用监测报告</li>
                <li>可选站内 AI 问答助手（含 1,000 次/月，支持扩容）</li>
                <li>每月最高 5 次常规更新与季度转化微调建议</li>
              </ul>
              <div class="card__footer"><a class="btn btn-primary" style="width: 100%;" href="/zh/contact?track=commercial&amp;plan=pro">预约 Pro 演示与报价</a></div>
            </article>
          </div>

          <div class="market-anchor" role="note" aria-label="商业市场价格锚点">
            <span class="market-anchor__label">北美市场行情参考</span>
            <div>
              <span>传统北美机构定制 + SEO + 无障碍普遍：<span class="market-anchor__vs">$5,000–$15,000+</span></span>
              <span style="margin-inline: 0.65rem; color: var(--boa-border-strong);">&rarr;</span>
              <span class="market-anchor__boa">BOA：$599–$1,999 透明定价、签约锁价</span>
            </div>
          </div>
        </div>

        <div id="panel-government" class="pricing-panel" role="tabpanel" aria-labelledby="tab-government" hidden>
          <article class="pricing-card pricing-card--featured">
            <div class="grid-2" style="grid-template-columns: minmax(0, 0.85fr) minmax(0, 1.35fr); align-items: start;">
              <div>
                <div class="plan-meta-row">
                  <span class="badge-pill badge-pill--red" style="margin-bottom: 0;">Super 政府全托管版</span>
                  <span class="plan-timeline">3–5 周</span>
                </div>
                <h2>Super — 美国特区与地方政府门户</h2>
                <p class="pricing-card__price tabular-nums">$4,999 起 <span style="font-size: var(--text-sm); font-weight: 500; color: var(--boa-ink-muted);">门户建设</span></p>
                <p class="pricing-card__monthly tabular-nums">+ $499 / 月（签约锁价）</p>
                <div class="agency-scope-note"><strong>适用机构：</strong>{ZH_GOV_ENTITIES}。</div>
                <div class="btn-group no-print" style="margin-top: var(--space-4);">
                  <a class="btn btn-primary" href="/zh/contact?track=government&amp;plan=super">申请董事会书面方案</a>
                  <button class="btn btn-outline" type="button" onclick="window.print()">打印 / 导出董事会报价单</button>
                </div>
              </div>
              <div>
                <h3 style="font-size: var(--text-lg); margin-bottom: var(--space-3);">8 大硬核政务交付</h3>
                <div class="super-grid-8">
                  <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>多部门 WCAG 2.1 AA 门户：</strong>严格遵循 DOJ ADA Title II 规则。</div></div>
                  <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>2028 路线图与自证页：</strong>合规时间表 + 公开无障碍声明自证页。</div></div>
                  <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>法定公开文档库：</strong>议程、纪要、预算、审计、费率及警方/市政公告。</div></div>
                  <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>每月 10 份无障碍代发：</strong>新文档转 HTML/PDF-UA 并按时上线（如 FL §189.069 7 天规则）。</div></div>
                  <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>紧急公告横幅与 .gov 协助：</strong>全站紧急通知条 + <code>.gov</code> 域名与 DNS 协助。</div></div>
                  <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>董事会审计级月度台账：</strong>时间戳发布记录 + 月度无障碍复审报告。</div></div>
                  <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>多语种便民与居民 GEO：</strong>让居民经 Google 与 AI 准确查询会期与服务。</div></div>
                  <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>Client BYOK 与数据边界：</strong>可选居民问答助手零加价；内部私密文件永不留存。</div></div>
                </div>
                <p style="margin-top: var(--space-3); font-size: var(--text-xs); color: var(--boa-ink-muted);">注：超出每月 10 份新发布额度的历史多年存量 PDF 归档无障碍改造，将按页数单独透明报价。</p>
              </div>
            </div>
          </article>

          <div class="market-anchor" role="note" aria-label="政府行业市场价格锚点">
            <span class="market-anchor__label">政务市场行情参考</span>
            <div>
              <span>传统政务外包商首年（含年度涨价）：<span class="market-anchor__vs">$8,000–$30,000+</span></span>
              <span style="margin-inline: 0.65rem; color: var(--boa-border-strong);">&rarr;</span>
              <span class="market-anchor__boa">BOA：$4,999 起 + $499/月锁价且包揽每月 10 份人工无障碍文档代发</span>
            </div>
          </div>
        </div>

        <details class="fineprint-drawer">
          <summary><span>服务边界、AI 配额、BYOK 与合同管辖细则</span><span aria-hidden="true">+</span></summary>
          <div class="fineprint-drawer__body">
            <ul>
              <li><strong>签约锁价：</strong>既定服务范围内的月度维护费永不因续约而涨价。</li>
              <li><strong>AI 配额与 BYOK：</strong>Pro 版含 1,000 次/月查询（可选 +$29/月扩容 1,000 次）；Super 版支持客户自带 API Key 零加价。</li>
              <li><strong>合同管辖与纯文本价目：</strong>正式协议以英文版 <a href="/terms">Terms of Service</a> 为准；AI 与采购系统可直接读取 <a href="/pricing.md">Plain-Text Pricing (.md)</a>。</li>
            </ul>
          </div>
        </details>
      </div>
    </section>

    <section id="estimator" class="section section--alt">
      <div class="container">
        <div class="section-header" style="margin-bottom: var(--space-6);">
          <span class="eyebrow">30 秒在线预算测算器</span>
          <h2>测算您的多年锁定总预算</h2>
          <p>签约前直观查看建站费与锁定月费的 1–3 年总投入。</p>
        </div>
        <div class="estimator-box">
          <div class="form-grid">
            <div class="form-field">
              <label class="form-label" for="zh-est-tier">1. 选择套餐档位</label>
              <select class="form-select" id="zh-est-tier">
                <option value="basic">Basic 轻量展示版（$599 + $59/月）</option>
                <option value="plus">Plus 核心合规版（$999 + $99/月）</option>
                <option value="pro" selected>Pro 完整 4 合 1 推荐版（$1,999 + $199/月）</option>
                <option value="super">Super 政府与地方机构全托管版（$4,999 起 + $499/月）</option>
              </select>
            </div>
            <div class="form-field">
              <label class="form-label" for="zh-est-months">2. 预算周期</label>
              <select class="form-select" id="zh-est-months">
                <option value="12" selected>12 个月（首年总预算）</option>
                <option value="24">24 个月（2 年锁价预算）</option>
                <option value="36">36 个月（3 年锁价预算）</option>
              </select>
            </div>
            <div class="form-field" id="zh-est-addon-wrap">
              <label class="form-label" for="zh-est-packs">3. 可选 Pro AI 问答扩容包（每 +1,000 次 +$29/月）</label>
              <select class="form-select" id="zh-est-packs">
                <option value="0" selected>无需扩容（已含 1,000 次/月）</option>
                <option value="1">+1 扩容包（+$29/月）</option>
                <option value="2">+2 扩容包（+$58/月）</option>
              </select>
            </div>
          </div>
          <aside class="estimator-summary" aria-live="polite">
            <span class="mono-label" style="color: var(--boa-accent);">签约锁价测算</span>
            <h3 id="zh-est-name" style="margin-top: 0.35rem; margin-bottom: var(--space-3);">Pro 完整 4 合 1 推荐版</h3>
            <div class="estimator-row"><span>一次性建站费</span><strong id="zh-est-setup" class="tabular-nums">$1,999</strong></div>
            <div class="estimator-row"><span>月度维护费（锁价）</span><strong id="zh-est-monthly" class="tabular-nums">$199 / 月</strong></div>
            <div class="estimator-row"><span id="zh-est-h-lbl">12 个月维护小计</span><strong id="zh-est-care" class="tabular-nums">$2,388</strong></div>
            <div class="estimator-row estimator-row--total"><span id="zh-est-t-lbl">预计 12 个月总计</span><strong id="zh-est-total" class="tabular-nums">$4,387</strong></div>
            <div style="margin-top: var(--space-5);"><a id="zh-est-cta" class="btn btn-primary" style="width: 100%;" href="/zh/contact?track=commercial&amp;plan=pro">按此方案预约免费演示 &rarr;</a></div>
          </aside>
        </div>
      </div>
    </section>"""

    zh_est_script = """
  <script>
    (function(){
      var P={basic:{n:'Basic 轻量展示版',s:599,m:59,t:'commercial',p:''},plus:{n:'Plus 核心合规版',s:999,m:99,t:'commercial',p:''},pro:{n:'Pro 完整 4 合 1 推荐版',s:1999,m:199,t:'commercial',p:''},super:{n:'Super 政府全托管版',s:4999,m:499,t:'government',p:'起 '}};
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
        document.getElementById('zh-est-cta').href='/zh/contact?track='+p.t+'&plan='+k;
      }
      te.addEventListener('change',r);me.addEventListener('change',r);pe.addEventListener('change',r);r();
    })();
  </script>"""

    write_page("zh/pricing/index.html", render_shell(
        "pricing",
        "透明定价 — 商业建站与美国地方政府合规方案 | Blueprint Of Art",
        "签约锁价的网站建设与合规方案：商业版 Basic $599、Plus $999、Pro $1,999（含丝滑多语言系统）；地方政府版 Super $4,999 起。内置 30 秒预算测算器。",
        pricing_ld,
        pricing_body,
        extra_scripts=zh_est_script,
    ))

    # 5. /zh/work/index.html
    work_body = f"""    <section class="section section--blueprint hero">
      <div class="container">
        <div class="hero__content">
          <span class="eyebrow">一行业一专属气质 · 桌面+手机双屏预览</span>
          <h1>花钱签约前，先亲自体验<span class="u-nowrap">五大行业真实界面。</span></h1>
          <p class="lead">不同行业的成交逻辑截然不同。点击下方任意演示站，即可在独立页面切换桌面端与手机 390px 视口实时体验。</p>
        </div>
      </div>
    </section>

    <section class="section section--industries">
      <div class="container">
{zh_dual_industries}
      </div>
    </section>"""
    write_page("zh/work/index.html", render_shell(
        "work",
        "行业实景演示 — 餐饮、律所、医美、宠物医院与政务门户 | Blueprint Of Art",
        "体验 Blueprint Of Art (BOA) 打造的 5 套强区分行业演示站，支持桌面与手机 390px 视口实时切换。",
        breadcrumb_ld("行业方案与实景演示", f"{DOMAIN}/zh/work"),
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
                    {"@type": "ListItem", "position": 2, "name": "常见问题中心", "item": f"{DOMAIN}/zh/faq"},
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
          <aside class="faq-sidebar" aria-label="问题分类与人工支持">
            <span class="eyebrow">常见问题中心 · 全部 16 题</span>
            <h1>客观直答，零模糊地带。</h1>
            <p>围绕域名源码所有权、签约锁价、ADA Title II 2028 节点、GEO 与交付周期提供透明解答。</p>
            <div class="faq-filters" role="group" aria-label="按类别筛选问题">
              <button class="filter-pill" type="button" data-faq-filter="all" aria-pressed="true">全部 (16)</button>
              <button class="filter-pill" type="button" data-faq-filter="ownership" aria-pressed="false">资产与定价</button>
              <button class="filter-pill" type="button" data-faq-filter="accessibility" aria-pressed="false">ADA 与政府</button>
              <button class="filter-pill" type="button" data-faq-filter="geo" aria-pressed="false">GEO 与 AI 搜索</button>
              <button class="filter-pill" type="button" data-faq-filter="workflow" aria-pressed="false">合作流程</button>
            </div>
            <p class="faq-count" data-faq-count data-count-template="当前显示 {{count}} / 16 个问题" aria-live="polite">当前显示 16 / 16 个问题</p>
            <div class="faq-help-card">
              <span class="mono-label" style="color: var(--boa-accent);">需要针对性建议？</span>
              <h2 style="font-size: var(--text-lg); margin-top: 0.4rem;">直连 BOA 技术团队</h2>
              <p style="font-size: var(--text-sm);">我们承诺 1 个工作日内回复所有商业与政府机构咨询。</p>
              <div class="btn-group" style="margin-top: var(--space-4);">
                <a class="btn btn-navy btn-sm" href="/zh/contact">预约免费演示</a>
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
        "常见问题 (FAQ) — 资产归属、ADA WCAG 2.1 AA 与 GEO | Blueprint Of Art",
        "16 个核心问题直答：100% 域名源码所有权、签约锁价、ADA Title II 2028 节点、法定公告托管、丝滑多语言与 GEO。",
        faq_ld,
        faq_body,
    ))

    # 7. /zh/contact/index.html
    contact_css = """
    .contact-layout { display: grid; gap: var(--space-6); grid-template-columns: 1fr; align-items: start; }
    @media (min-width: 960px) { .contact-layout { grid-template-columns: 1.45fr 1fr; } }
    .desk-card { padding: var(--space-5); border: 1px solid var(--boa-border); border-left: 4px solid var(--boa-navy); border-radius: var(--radius-md); background: var(--boa-card); box-shadow: var(--shadow-sm); }
    .desk-card + .desk-card { margin-top: var(--space-4); }"""

    contact_body = """    <section class="section section--blueprint hero">
      <div class="container">
        <div class="hero__content">
          <span class="eyebrow">免费演示与技术诊断 · 1 个工作日内响应</span>
          <h1>预约免费行业演示，或获取<span class="u-nowrap">书面报价方案。</span></h1>
          <p class="lead">留下您现有网址、业务目标或公共机构合规时间线。由写代码的工程师直接评估并在 1 个工作日内回复，无推销打扰。</p>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="contact-layout">
          <div class="form-card">
            <h2 style="font-size: var(--text-2xl); margin-bottom: var(--space-4);">项目与合规咨询表单</h2>
            <form class="form-grid" data-boa-contact-form novalidate>
              <div class="form-grid form-grid--2">
                <div class="form-field"><label class="form-label" for="zh-name">您的姓名 *</label><input class="form-input" id="zh-name" name="name" type="text" required></div>
                <div class="form-field"><label class="form-label" for="zh-org">企业或公共机构名称 *</label><input class="form-input" id="zh-org" name="organization" type="text" required></div>
              </div>
              <div class="form-grid form-grid--2">
                <div class="form-field"><label class="form-label" for="zh-email">电子邮箱 *</label><input class="form-input" id="zh-email" name="email" type="email" required></div>
                <div class="form-field"><label class="form-label" for="zh-phone">联系电话</label><input class="form-input" id="zh-phone" name="phone" type="tel"></div>
              </div>
              <div class="form-grid form-grid--2">
                <div class="form-field">
                  <label class="form-label" for="zh-track">适用赛道 *</label>
                  <select class="form-select" id="zh-track" name="track" required>
                    <option value="commercial">商业企业</option>
                    <option value="government">美国特区 / 警察局 / 法院等地方机构</option>
                  </select>
                </div>
                <div class="form-field">
                  <label class="form-label" for="zh-plan">意向套餐</label>
                  <select class="form-select" id="zh-plan" name="plan">
                    <option value="">待定——请工程师推荐</option>
                    <option value="basic">Basic（$599 + $59/月）</option>
                    <option value="plus">Plus（$999 + $99/月）</option>
                    <option value="pro">Pro 4 合 1（$1,999 + $199/月）</option>
                    <option value="super">Super 政府全托管（$4,999 起 + $499/月）</option>
                  </select>
                </div>
              </div>
              <div class="form-field"><label class="form-label" for="zh-website">现有网站网址（选填，用于免费合规快照）</label><input class="form-input" id="zh-website" name="website_url" type="url" placeholder="https://example.com"></div>
              <div class="form-field"><label class="form-label" for="zh-needs">项目范围、目标与时间要求 *</label><textarea class="form-textarea" id="zh-needs" name="message" rows="4" required></textarea></div>
              <input type="text" name="_gotcha" tabindex="-1" autocomplete="new-password" data-lpignore="true" aria-hidden="true" style="position:absolute;left:-9999px;width:1px;height:1px;opacity:0;">
              <div>
                <button class="btn btn-primary" type="submit" style="width: 100%;">提交项目询盘</button>
                <p style="margin-top: var(--space-3); margin-bottom: 0; font-size: var(--text-xs); color: var(--boa-ink-muted); text-align: center;">您的询盘数据直接加密传输至 BOA 专属服务器，不经任何第三方营销平台转手。</p>
              </div>
            </form>
            <div class="form-status" data-form-status role="status" aria-live="polite" hidden></div>
          </div>

          <aside aria-label="响应时效与官方部门邮箱">
            <div class="desk-card" style="border-left-color: var(--boa-red); background: var(--boa-surface);">
              <span class="mono-label" style="color: var(--boa-red);">响应时效承诺 (SLA)</span>
              <h2 style="font-size: var(--text-xl); margin-top: 0.35rem;">1 个工作日内回复</h2>
              <p style="font-size: var(--text-sm);">每封询盘均由技术团队直接审阅，返回书面范围说明与锁定报价。</p>
            </div>
            <div class="desk-card"><span class="mono-label" style="color: var(--boa-accent);">商务、演示与报价</span><h3 style="margin-top: 0.35rem;"><a href="mailto:hello@blueprintofart.com">hello@blueprintofart.com</a></h3></div>
            <div class="desk-card"><span class="mono-label" style="color: var(--boa-accent);">支持与法定公告发布</span><h3 style="margin-top: 0.35rem;"><a href="mailto:support@blueprintofart.com">support@blueprintofart.com</a></h3></div>
            <div class="desk-card"><span class="mono-label" style="color: var(--boa-accent);">账单与合同专席</span><h3 style="margin-top: 0.35rem;"><a href="mailto:billing@blueprintofart.com">billing@blueprintofart.com</a></h3></div>
          </aside>
        </div>
      </div>
    </section>"""
    write_page("zh/contact/index.html", render_shell(
        "contact",
        "预约免费演示与联系我们 | Blueprint Of Art (BOA)",
        "预约免费无品牌行业演示、书面报价或 WCAG 2.1 AA 与 GEO 合规诊断。1 个工作日内回复。",
        breadcrumb_ld("预约免费演示与联系", f"{DOMAIN}/zh/contact"),
        contact_body,
        extra_scripts='\n  <script src="/assets/js/contact-form.js?v=20261209" defer></script>',
        extra_css=contact_css,
    ))
    print("Generated 7 Phase G Simplified Chinese pages under public/zh/")


if __name__ == "__main__":
    build_all()
