#!/usr/bin/env python3
"""Generate 7 native Spanish static HTML mirror pages under public/es/."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"
DOMAIN = "https://blueprintofart.com"

ES_GOV_ENTITIES = (
    "Incluyendo, entre otros: Distritos de Agua · Bomberos · Parques · "
    "Servicios Comunitarios · Departamentos de Policía · Tribunales Municipales y Entidades Locales"
)

ES_FAQS = [
    ("ownership", "01 · Propiedad y Precios", "¿Realmente soy propietario de mi dominio, código fuente y contenido?",
     "Sí: usted conserva el 100 % de la propiedad de su dominio, código fuente y todo el contenido publicado en todo momento. Conectamos directamente con su registrador y nunca encerramos sus activos en constructores propietarios. Si decide cambiar de proveedor, entregamos una exportación completa y limpia sin cargos de salida."),
    ("ownership", "02 · Propiedad y Precios", "¿Qué garantiza el «Precio Fijado al Firmar»?",
     "El Precio Fijado al Firmar garantiza que su tarifa mensual de mantenimiento no subirá por renovaciones anuales ni inflación dentro del alcance contratado. Mientras su plan siga activo, su cuota recurrente permanece estable para presupuestos comerciales y juntas públicas."),
    ("ownership", "03 · Propiedad y Precios", "¿Dónde se aloja mi sitio web y cómo se gestiona la seguridad?",
     "Todos los sitios web de BOA se despliegan en la infraestructura global de Cloudflare Pages mediante una arquitectura estática de alto rendimiento. Eliminar plugins pesados y bases de datos vulnerables reduce drásticamente la superficie de ataque y ofrece carga en fracciones de segundo con SSL automático."),
    ("ownership", "04 · Propiedad y Precios", "¿Existen costos ocultos por funciones de IA o archivos históricos?",
     "No: cada límite se detalla por escrito antes de firmar. En el plan Pro, el asistente opcional de IA incluye 1,000 consultas mensuales (ampliable por $29/mes por cada +1,000 consultas). En el plan Super, admitimos BYOK del cliente sin margen adicional, y la remediación de archivos PDF históricos de varios años se cotiza por separado."),
    ("accessibility", "05 · ADA y Gobierno", "¿Por qué un widget superpuesto de accesibilidad no basta para cumplir con la ADA?",
     "Los widgets superpuestos de JavaScript no reparan el HTML subyacente, la navegación por teclado rota, los formularios sin etiquetas ni los documentos PDF inaccesibles, y son ampliamente cuestionados por el DOJ y los tribunales. BOA corrige el código fuente conforme a WCAG 2.1 AA y mantiene registros fechados de remediación."),
    ("accessibility", "06 · ADA y Gobierno", "¿Cuándo vence el plazo de ADA Título II (WCAG 2.1 AA) para distritos especiales y gobiernos locales?",
     "Bajo la norma final ADA Título II del Departamento de Justicia de EE. UU., la mayoría de los distritos especiales y entidades públicas locales (incluyendo distritos de agua, bomberos, parques, departamentos de policía y tribunales municipales) con menos de 50,000 habitantes deben cumplir con WCAG 2.1 AA antes del 26 de abril de 2028. Las jurisdicciones con 50,000 o más habitantes tienen el hito del 24 de abril de 2026."),
    ("accessibility", "07 · ADA y Gobierno", "¿Cómo funciona la Publicación Legal Gestionada para agendas y actas?",
     "El personal envía los documentos aprobados (agendas, actas, presupuestos, auditorías o avisos públicos) a nuestro escritorio de publicación. Convertimos cada documento nuevo a formato accesible, lo publicamos antes del plazo legal estatal (como la regla de 7 días previos de Florida §189.069) y registramos la marca de tiempo mensual."),
    ("accessibility", "08 · ADA y Gobierno", "¿BOA verifica la exactitud legal del contenido de los registros públicos?",
     "No: la exactitud del contenido y la aprobación legal de los registros públicos siempre corresponden a la entidad pública. BOA responde por la fidelidad exacta al archivo fuente aprobado, la calidad de conversión WCAG 2.1 AA, la publicación puntual, el archivo estructurado y la entrega mensual del registro de auditoría."),
    ("geo", "09 · GEO y Búsqueda IA", "¿Qué es GEO (Optimización para Motores Generativos) y cómo difiere del SEO?",
     "El SEO tradicional posiciona enlaces en los resultados de Google, mientras que GEO optimiza su sitio para que los motores de respuesta de IA —como ChatGPT, Perplexity, Claude y Google AI Overviews— comprendan, confíen y citen con precisión a su organización. BOA implementa ambos en paralelo."),
    ("geo", "10 · GEO y Búsqueda IA", "¿Qué entregables concretos de GEO recibimos?",
     "Implementamos cuatro capas verificables: datos estructurados JSON-LD interconectados (Organization, Service, OfferCatalog, FAQPage), índice legible por máquinas /llms.txt, bloques de preguntas con respuesta directa y coherencia de entidad. Los planes Pro y Super incluyen informes mensuales de citación en IA."),
    ("geo", "11 · GEO y Búsqueda IA", "¿Cómo funciona el Sistema Multilingüe Fluido del plan Pro?",
     "El plan Pro permite escalar los idiomas que realmente necesita su negocio con subdirectorios SEO independientes y etiquetas hreflang automáticas. Al cambiar de idioma, el visitante permanece en la misma página sin saltos bruscos al inicio ni traducciones automáticas rotas. Nuestro propio sitio oficial opera de forma nativa en inglés, español y chino simplificado."),
    ("geo", "12 · GEO y Búsqueda IA", "¿Puede BOA garantizar el puesto #1 en Google o en respuestas de IA?",
     "Ninguna firma seria puede garantizar posiciones algorítmicas propiedad de Google u OpenAI. En cambio, BOA entrega ejecución técnica verificable: HTML estático sin errores, grafo completo de datos estructurados, arquitectura de contenido autorizada y reportes mensuales transparentes."),
    ("workflow", "13 · Proceso y Demos", "¿Podemos ver una demostración en vivo antes de firmar contrato?",
     "Sí: puede explorar ahora mismo nuestras cinco demostraciones sectoriales sin marca en el portafolio, o solicitar una demo gratuita y una propuesta técnica por escrito adaptada a su empresa o entidad pública sin compromiso. Respondemos en un día hábil."),
    ("workflow", "14 · Proceso y Demos", "¿Cuánto tiempo toma diseñar, remediar y lanzar un sitio web nuevo?",
     "Basic suele lanzarse en 5–7 días hábiles y Plus en 1–2 semanas tras recibir sus materiales. El programa completo Pro 4-en-1 toma de 2 a 3 semanas, y los portales gubernamentales Super multidepartamento se lanzan en 3 a 5 semanas según los tiempos de revisión de la junta."),
    ("workflow", "15 · Proceso y Demos", "¿Cómo funcionan las actualizaciones mensuales para empresas frente a gobiernos locales?",
     "Los planes comerciales incluyen ediciones rutinarias mensuales (1 en Basic, hasta 3 en Plus, hasta 5 en Pro) para textos, imágenes o equipo. El plan gubernamental Super se mide por ciclos mensuales de publicación legal, cubriendo hasta 10 documentos públicos nuevos accesibles al mes."),
    ("workflow", "16 · Proceso y Demos", "¿Cómo iniciamos un proyecto o solicitamos una revisión gratuita de cumplimiento?",
     "Envíe su dominio y objetivos en nuestra página de Contacto o escriba a hello@blueprintofart.com. Si ya cuenta con un sitio web activo, podemos incluir una evaluación preliminar de WCAG 2.1 AA y preparación para búsqueda IA junto con su propuesta escrita."),
]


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
            "government": "Gobierno y Entidades Locales",
            "services": "Servicios y Estándares",
            "pricing": "Precios",
            "work": "Sectores y Demos",
            "faq": "Centro de Preguntas (FAQ)",
            "contact": "Contacto y Demo Gratis",
        }
        breadcrumb_html = f"""
  <nav class="breadcrumb" aria-label="Ruta de navegación">
    <div class="container">
      <ol class="breadcrumb__list">
        <li><a href="/es/">Inicio</a></li>
        <li aria-current="page">{crumb_labels[slug]}</li>
      </ol>
    </div>
  </nav>"""

    style_block = f"\n  <style>{extra_css}\n  </style>" if extra_css else ""

    return f"""<!DOCTYPE html>
<html lang="es" dir="ltr">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <link rel="canonical" href="{es_url}">
  <link rel="alternate" hreflang="en" href="{en_url}">
  <link rel="alternate" hreflang="es" href="{es_url}">
  <link rel="alternate" hreflang="zh-Hans" href="{zh_url}">
  <link rel="alternate" hreflang="x-default" href="{en_url}">

  <link rel="icon" type="image/svg+xml" href="/assets/logo.svg">

  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Libre+Baskerville:wght@400;700&family=Playfair+Display:wght@600;700&family=Plus+Jakarta+Sans:wght@500;600;700;800&display=swap">

  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Blueprint Of Art (BOA)">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:url" content="{es_url}">
  <meta property="og:image" content="{DOMAIN}/assets/boa-logo.jpg">
  <meta property="og:locale" content="es_US">
  <meta name="twitter:card" content="summary_large_image">

  <link rel="stylesheet" href="/assets/css/tokens.css">
  <link rel="stylesheet" href="/assets/css/base.css">
  <link rel="stylesheet" href="/assets/css/components.css">{style_block}

  <script type="application/ld+json">
{ld_json}
  </script>
</head>
<body>
  <a class="skip-link" href="#main-content">Saltar al contenido principal</a>

  <header class="site-header">
    <div class="container site-header__inner">
      <a class="site-brand" href="/es/" aria-label="Blueprint Of Art (BOA) Inicio">
        <img class="site-brand__logo" src="/assets/boa-logo.jpg" alt="Blueprint Of Art (BOA)" width="160" height="80">
      </a>

      <nav class="site-nav" aria-label="Navegación principal">
        <div class="nav-dropdown">
          <button class="nav-dropdown__trigger" type="button" aria-expanded="false">
            <span>Servicios</span>
            <svg class="nav-chevron" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="m4 6 4 4 4-4"/></svg>
          </button>
          <div class="nav-dropdown__menu" role="menu">
            <a class="nav-dropdown__item" href="/es/services" role="menuitem"><span class="nav-dropdown__title">Sitios Comerciales</span><span class="nav-dropdown__desc">Carga rápida y mantenimiento mensual</span></a>
            <a class="nav-dropdown__item" href="/es/services" role="menuitem"><span class="nav-dropdown__title">ADA WCAG 2.1 AA</span><span class="nav-dropdown__desc">Remediación en código, cero widgets</span></a>
            <a class="nav-dropdown__item" href="/es/services" role="menuitem"><span class="nav-dropdown__title">Búsqueda IA (GEO)</span><span class="nav-dropdown__desc">JSON-LD y citas con /llms.txt</span></a>
            <a class="nav-dropdown__item" href="/es/services" role="menuitem"><span class="nav-dropdown__title">Reportes Mensuales</span><span class="nav-dropdown__desc">Tráfico, consultas y bitácora</span></a>
          </div>
        </div>

        <a class="site-nav__link" href="/es/work"{work_curr}>Sectores</a>
        <a class="site-nav__link" href="/es/government"{gov_curr}>Gobierno</a>
        <a class="site-nav__link" href="/es/pricing"{pri_curr}>Precios</a>

        <div class="nav-dropdown">
          <button class="nav-dropdown__trigger" type="button" aria-expanded="false">
            <span>Nosotros</span>
            <svg class="nav-chevron" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="m4 6 4 4 4-4"/></svg>
          </button>
          <div class="nav-dropdown__menu" role="menu">
            <a class="nav-dropdown__item" href="/about" role="menuitem"><span class="nav-dropdown__title">Acerca de BOA (EN)</span><span class="nav-dropdown__desc">100 % propiedad del cliente</span></a>
            <a class="nav-dropdown__item" href="/es/faq" role="menuitem"><span class="nav-dropdown__title">Preguntas Frecuentes</span><span class="nav-dropdown__desc">16 respuestas directas</span></a>
            <a class="nav-dropdown__item" href="/insights" role="menuitem"><span class="nav-dropdown__title">Guías (EN)</span><span class="nav-dropdown__desc">ADA Título II y GEO práctico</span></a>
            <a class="nav-dropdown__item" href="/accessibility" role="menuitem"><span class="nav-dropdown__title">Auditoría Pública WCAG</span><span class="nav-dropdown__desc">Nuestro propio registro en vivo</span></a>
          </div>
        </div>
      </nav>

      <div class="site-header__actions">
        <div class="lang-switch" role="navigation" aria-label="Selector de idioma">
          <a class="lang-switch__link" href="{en_path}" hreflang="en" data-locale="en">EN</a>
          <span aria-hidden="true" style="color: var(--boa-border-strong); font-size: 0.75rem;">&middot;</span>
          <a class="lang-switch__link" href="{es_path}" hreflang="es" data-locale="es" aria-current="page">ES</a>
          <span aria-hidden="true" style="color: var(--boa-border-strong); font-size: 0.75rem;">&middot;</span>
          <a class="lang-switch__link" href="{zh_path}" hreflang="zh-Hans" data-locale="zh">中文</a>
        </div>
        <a class="btn btn-primary btn-sm" href="/es/contact"{cta_curr}>Solicitar Demo</a>
      </div>

      <button class="nav-toggle" type="button" data-nav-toggle aria-expanded="false" aria-controls="mobile-nav-drawer">
        <span>Menú</span>
      </button>
    </div>

    <div id="mobile-nav-drawer" class="mobile-nav" data-mobile-nav hidden>
      <div class="container">
        <nav aria-label="Navegación móvil">
          <ul class="mobile-nav__list">
            <li><a class="mobile-nav__link" href="/es/services">Servicios</a></li>
            <li><a class="mobile-nav__link" href="/es/work"{work_curr}>Sectores</a></li>
            <li><a class="mobile-nav__link" href="/es/government"{gov_curr}>Gobierno</a></li>
            <li><a class="mobile-nav__link" href="/es/pricing"{pri_curr}>Precios</a></li>
            <li><a class="mobile-nav__link" href="/es/faq">Preguntas Frecuentes</a></li>
            <li><a class="mobile-nav__link" href="/about">Acerca de BOA (EN)</a></li>
            <li><a class="mobile-nav__link" href="/insights">Guías (EN)</a></li>
            <li><a class="mobile-nav__link" href="/accessibility">Auditoría Pública WCAG</a></li>
          </ul>
        </nav>
        <div class="mobile-nav__footer">
          <div class="lang-switch" role="navigation" aria-label="Selector de idioma móvil">
            <a class="lang-switch__link" href="{en_path}" hreflang="en" data-locale="en">EN</a>
            <a class="lang-switch__link" href="{es_path}" hreflang="es" data-locale="es" aria-current="page">ES</a>
            <a class="lang-switch__link" href="{zh_path}" hreflang="zh-Hans" data-locale="zh">中文</a>
          </div>
          <a class="btn btn-primary btn-sm" href="/es/contact"{cta_curr}>Solicitar Demo</a>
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
          <a class="site-footer__logo-badge" href="/es/" aria-label="Blueprint Of Art (BOA) Inicio">
            <img src="/assets/boa-logo.jpg" alt="Blueprint Of Art (BOA)" width="144" height="72">
          </a>
          <p style="font-size: var(--text-sm); color: #CBD5E1; max-width: 34ch;">Sitios estáticos rápidos, cumplimiento WCAG 2.1 AA a nivel de código, visibilidad en búsqueda IA (GEO) y publicación legal para empresas y entidades locales en EE. UU.</p>
          <ul class="site-footer__list" style="margin-top: var(--space-4);">
            <li><a href="mailto:hello@blueprintofart.com">Ventas y Demos: hello@blueprintofart.com</a></li>
            <li><a href="mailto:support@blueprintofart.com">Soporte y Publicación: support@blueprintofart.com</a></li>
            <li><a href="mailto:billing@blueprintofart.com">Facturación y Contratos: billing@blueprintofart.com</a></li>
          </ul>
        </div>

        <div>
          <h2 class="site-footer__heading">Páginas Principales</h2>
          <ul class="site-footer__list">
            <li><a href="/es/services">Servicios 4-en-1</a></li>
            <li><a href="/es/pricing">Precios y Calculadora</a></li>
            <li><a href="/es/work">Portafolio de Demos</a></li>
            <li><a href="/es/faq">Preguntas Frecuentes (16)</a></li>
            <li><a href="/es/contact">Contacto y Demo Gratis</a></li>
            <li><a href="/about">Acerca de BOA (EN)</a></li>
          </ul>
        </div>

        <div>
          <h2 class="site-footer__heading">Gobierno y Cumplimiento</h2>
          <ul class="site-footer__list">
            <li><a href="/es/government">Gobiernos Locales y ADA Título II</a></li>
            <li><a href="/es/government#gov-pricing">Plan Super Publicación Legal</a></li>
            <li><a href="/accessibility">Registro Público WCAG 2.1 AA</a></li>
            <li><a href="/llms.txt">Índice IA (/llms.txt)</a></li>
            <li><a href="/pricing.md">Precios en Texto Plano (.md)</a></li>
          </ul>
        </div>

        <div>
          <h2 class="site-footer__heading">Legal e Idiomas</h2>
          <ul class="site-footer__list">
            <li><a href="/privacy">Política de Privacidad</a></li>
            <li><a href="/terms">Términos de Servicio</a></li>
            <li><a href="{en_path}" hreflang="en">English (US)</a></li>
            <li><a href="{es_path}" hreflang="es">Español</a></li>
            <li><a href="{zh_path}" hreflang="zh-Hans">简体中文</a></li>
          </ul>
        </div>
      </div>

      <div class="site-footer__bottom">
        <span>&copy; 2026 Blueprint Of Art (BOA). Todos los derechos reservados. 100 % propiedad del cliente.</span>
        <div class="a11y-tools" role="group" aria-label="Controles de lectura accesible">
          <button class="a11y-btn" type="button" data-a11y-toggle="text-lg" aria-pressed="false">Texto +</button>
          <button class="a11y-btn" type="button" data-a11y-toggle="high-contrast" aria-pressed="false">Alto Contraste</button>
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
            {"@type": "ListItem", "position": 1, "name": "Inicio", "item": f"{DOMAIN}/es/"},
            {"@type": "ListItem", "position": 2, "name": name, "item": url},
        ],
    }, ensure_ascii=False, indent=2)


def write_page(rel: str, html: str) -> None:
    p = PUBLIC / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(html, encoding="utf-8")


def build_all() -> None:
    es_dual_industries = f"""        <div class="industry-grid-2x2">
          <!-- 1. Restaurante Independiente (Espresso Oscuro #1F1815 + Terracota #B8421B) -->
          <article class="industry-card">
            <div class="dual-stage dual-theme--restaurant" aria-hidden="true">
              <div class="dual-desktop">
                <div class="dual-bar" style="background: #140F0D; color: #FBF5EE; border-bottom: 1px solid rgba(251,245,238,0.12);">
                  <span style="font-family: var(--font-serif-editorial); letter-spacing: 0.04em;">HARBOR &amp; HEARTH</span>
                  <span style="background: #B8421B; color: #FFFFFF; padding: 3px 8px; border-radius: 5px; font-size: 0.65rem;">Reservar Mesa</span>
                </div>
                <div class="dual-content">
                  <div style="font-size: 0.64rem; letter-spacing: 0.08em; color: #F5B841; font-weight: 700; text-transform: uppercase;">Menú HTML Móvil · Cero PDF</div>
                  <div style="font-family: var(--font-serif-editorial); font-size: 1.05rem; line-height: 1.25; color: #FBF5EE;">Platos a la Leña y Reserva en Un Toque.</div>
                  <div style="padding: 0.5rem 0.65rem; border-radius: 7px; background: rgba(251,245,238,0.07); font-size: 0.7rem; display: flex; flex-direction: column; gap: 4px;">
                    <div style="display: flex; justify-content: space-between;"><span>Lubina a la Leña (GF)</span><strong>$36</strong></div>
                    <div style="display: flex; justify-content: space-between;"><span>Pasta de Hongos (V)</span><strong>$27</strong></div>
                  </div>
                </div>
              </div>
              <div class="dual-phone">
                <div class="dual-phone__notch"><span></span></div>
                <div class="dual-phone__body">
                  <strong style="display: block; font-family: var(--font-serif-editorial); font-size: 0.68rem;">Carta de Hoy</strong>
                  <span style="color: #D6C9BE;">Cena 5–10 PM<br>Alérgenos claros</span>
                  <span class="dual-phone__btn" style="background: #B8421B; color: #FFFFFF;">Reservar &rarr;</span>
                </div>
              </div>
            </div>
            <div class="industry-card__meta">
              <h3>Restaurante y <span class="u-nowrap">Hospitalidad</span></h3>
              <p class="industry-card__impact"><strong>Sin menús PDF escaneados ilegibles</strong> &rarr; el comensal ve platos, etiquetas dietéticas y reserva mesa en 1 segundo desde el móvil.</p>
              <div class="card__footer" style="padding-top: 0;"><a class="inline-link" style="color: #B8421B;" href="/demos/restaurant/">Abrir Demo en Vivo &#8599;</a></div>
            </div>
          </article>

          <!-- 2. Bufete de Abogados (Azul Tinta #111C2D + Pizarra #F2F4F8 + Bronce #6F5328) -->
          <article class="industry-card">
            <div class="dual-stage dual-theme--law" aria-hidden="true">
              <div class="dual-desktop">
                <div class="dual-bar" style="background: #111C2D; color: #FFFFFF; border-bottom: 2px solid #6F5328;">
                  <span style="letter-spacing: 0.04em;">MERCER &amp; COLE ABOGADOS</span>
                  <span style="color: #CBD5E1; font-size: 0.64rem;">Cortes Estatales y Federales</span>
                </div>
                <div class="dual-content">
                  <div style="font-family: var(--font-serif-legal); font-size: 0.96rem; line-height: 1.3; color: #111C2D;">Rutas Legales en 3 Segundos y Revisión de Conflicto.</div>
                  <div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 5px; font-size: 0.65rem; font-weight: 700;">
                    <div style="padding: 6px; background: #F2F4F8; border-left: 2.5px solid #6F5328;">Corporativo</div>
                    <div style="padding: 6px; background: #F2F4F8; border-left: 2.5px solid #6F5328;">Inmobiliario</div>
                    <div style="padding: 6px; background: #F2F4F8; border-left: 2.5px solid #6F5328;">Sucesiones</div>
                  </div>
                  <div style="font-size: 0.68rem; color: #475569;">Atención Multilingüe para Clientes &middot; Credenciales Verificadas</div>
                </div>
              </div>
              <div class="dual-phone">
                <div class="dual-phone__notch"><span></span></div>
                <div class="dual-phone__body">
                  <strong style="display: block; color: #111C2D;">Áreas Legales</strong>
                  <span style="color: #475569;">Ruta en 3 seg<br>Admisión directa</span>
                  <span class="dual-phone__btn" style="background: #111C2D; color: #FFFFFF; border-left: 3px solid #6F5328;">Evaluación &rarr;</span>
                </div>
              </div>
            </div>
            <div class="industry-card__meta">
              <h3>Bufete de Abogados y <span class="u-nowrap">Litigios</span></h3>
              <p class="industry-card__impact"><strong>El cliente ubica su área legal en 3 segundos</strong>, verifica credenciales y envía su consulta con Atención Multilingüe para Clientes.</p>
              <div class="card__footer" style="padding-top: 0;"><a class="inline-link" style="color: #111C2D;" href="/demos/law-firm/">Abrir Demo en Vivo &#8599;</a></div>
            </div>
          </article>

          <!-- 3. Medicina Estética y MedSpa (Lino Caliza #EFE8DF + Cacao #382C26) -->
          <article class="industry-card">
            <div class="dual-stage dual-theme--medspa" aria-hidden="true">
              <div class="dual-desktop">
                <div class="dual-bar" style="background: #FAF7F2; color: #382C26; border-bottom: 1px solid #D7CBB8;">
                  <span style="letter-spacing: 0.1em; font-size: 0.63rem;">ATELIER SKIN CLINIC</span>
                  <span style="background: #382C26; color: #FAF7F2; padding: 3px 8px; border-radius: 4px; font-size: 0.63rem;">Consulta Privada</span>
                </div>
                <div class="dual-content">
                  <div style="font-family: var(--font-serif-editorial); font-size: 1.03rem; line-height: 1.28; color: #382C26;">Precisión Clínica Serena. Tarifas y Recuperación Claras.</div>
                  <div style="padding: 0.5rem 0.65rem; background: #FFFFFF; border: 1px solid #DFD4C4; font-size: 0.7rem; display: flex; flex-direction: column; gap: 4px;">
                    <div style="display: flex; justify-content: space-between;"><span>Láser Fraccionado · 24h rec.</span><strong>Desde $450</strong></div>
                    <div style="display: flex; justify-content: space-between;"><span>Valoración Médica</span><strong>$150</strong></div>
                  </div>
                </div>
              </div>
              <div class="dual-phone">
                <div class="dual-phone__notch"><span></span></div>
                <div class="dual-phone__body">
                  <strong style="display: block; font-family: var(--font-serif-editorial); color: #382C26;">Tarifas Claras</strong>
                  <span style="color: #6B5B51;">Sin ventanas popup<br>Guía clínica</span>
                  <span class="dual-phone__btn" style="background: #382C26; color: #FAF7F2;">Reservar Cita</span>
                </div>
              </div>
            </div>
            <div class="industry-card__meta">
              <h3>Medicina Estética y <span class="u-nowrap">MedSpa</span></h3>
              <p class="industry-card__impact"><strong>Tarifas claras y tiempos de recuperación transparentes</strong> sustituyen las ventanas de descuento y generan confianza en tratamientos de alto valor.</p>
              <div class="card__footer" style="padding-top: 0;"><a class="inline-link" style="color: #5C4B42;" href="/demos/medspa/">Abrir Demo en Vivo &#8599;</a></div>
            </div>
          </article>

          <!-- 4. Clínica Veterinaria (Salvia Eucalipto #E6F3EE + Bosque #164A3E + Ámbar Urgencias #FEF3C7/#8A4B08) -->
          <article class="industry-card">
            <div class="dual-stage dual-theme--vet" aria-hidden="true">
              <div class="dual-desktop">
                <div class="dual-bar" style="background: #164A3E; color: #FFFFFF;">
                  <span>COMPANION VET</span>
                  <span style="font-size: 0.64rem; color: #B7E4DC;">(555) 234-7387</span>
                </div>
                <div class="dual-content">
                  <div style="font-family: var(--font-display); font-weight: 800; font-size: 0.94rem; line-height: 1.26; color: #164A3E;">Controles Rutinarios y Urgencias Hoy en 2 Segundos.</div>
                  <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 6px; font-size: 0.67rem;">
                    <div style="padding: 7px; border-radius: 8px; background: #F0F9F6; border: 1px solid #B7DCD0;"><strong style="display: block;">Bienestar Rutinario</strong>Vacunas y chequeo</div>
                    <div style="padding: 7px; border-radius: 8px; background: #FEF3C7; border: 1px solid #F59E0B; color: #8A4B08;"><strong style="display: block;">Urgencias Hoy</strong>Triaje directo</div>
                  </div>
                </div>
              </div>
              <div class="dual-phone">
                <div class="dual-phone__notch"><span></span></div>
                <div class="dual-phone__body">
                  <strong style="display: block; color: #164A3E;">¿Mascota Urgente?</strong>
                  <span style="display: block; padding: 3px 5px; margin-top: 3px; border-radius: 4px; background: #FEF3C7; color: #8A4B08; font-weight: 700;">Triaje del Día</span>
                  <span class="dual-phone__btn" style="background: #164A3E; color: #FFFFFF;">Llamar Ahora</span>
                </div>
              </div>
            </div>
            <div class="industry-card__meta">
              <h3>Clínica Veterinaria y <span class="u-nowrap">Especialidades</span></h3>
              <p class="industry-card__impact"><strong>Pensado para dueños preocupados en móvil</strong> &rarr; separa teléfono de urgencias y citas rutinarias en menos de 2 segundos.</p>
              <div class="card__footer" style="padding-top: 0;"><a class="inline-link" style="color: #164A3E;" href="/demos/vet-clinic/">Abrir Demo en Vivo &#8599;</a></div>
            </div>
          </article>
        </div>

        <!-- 5. Tarjeta Insignia: Distritos Especiales y Entidades Locales (Azul Cívico #0D2847 + Doble Pantalla) -->
        <article class="industry-flagship">
          <div class="dual-stage dual-theme--civic" aria-hidden="true">
            <div class="dual-desktop">
              <div class="dual-bar" style="background: #091D34; color: #FFFFFF;">
                <span>PORTAL CÍVICO OAK CREEK</span>
                <span style="background: #ECFDF5; color: #065F46; padding: 2px 7px; border-radius: 999px; font-size: 0.62rem;">&#10003; Aviso 7+ Días · FL §189.069</span>
              </div>
              <div class="dual-content" style="gap: 0.65rem;">
                <div style="display: grid; grid-template-columns: repeat(4, 1fr); gap: 6px; font-size: 0.66rem; font-weight: 700;">
                  <div style="padding: 6px; background: #F4F7FA; border-top: 2.5px solid #0D2847;">Agendas</div>
                  <div style="padding: 6px; background: #F4F7FA; border-top: 2.5px solid #0D2847;">Actas</div>
                  <div style="padding: 6px; background: #F4F7FA; border-top: 2.5px solid #0D2847;">Presupuestos</div>
                  <div style="padding: 6px; background: #F4F7FA; border-top: 2.5px solid #0D2847;">Auditorías</div>
                </div>
                <div style="padding: 7px 9px; border-radius: 6px; background: #F8FAFC; border: 1px solid #CBD5E1; font-size: 0.69rem; display: flex; justify-content: space-between; gap: 6px;">
                  <span><strong>Agenda Oficial de la Junta</strong> · HTML + PDF/UA</span>
                  <strong style="color: #065F46;">WCAG 2.1 AA &#10003;</strong>
                </div>
                <div style="padding: 7px 9px; border-radius: 6px; background: #FEF2F2; border-left: 3px solid #C84B1C; font-size: 0.67rem; color: #7C2D12;">
                  <strong>Banner de Emergencia Listo:</strong> Avisos de agua, clima, policía y cortes viales
                </div>
              </div>
            </div>
            <div class="dual-phone">
              <div class="dual-phone__notch"><span></span></div>
              <div class="dual-phone__body">
                <strong style="display: block; color: #0D2847;">Archivo Público</strong>
                <span style="color: #475569;">Agendas &middot; Avisos<br>WCAG 2.1 AA</span>
                <span class="dual-phone__btn" style="background: #0D2847; color: #FFFFFF;">Ver Registros</span>
              </div>
            </div>
          </div>

          <div class="industry-flagship__info">
            <span class="eyebrow" style="align-self: flex-start;">Ruta B2G · Gobiernos Locales en EE. UU.</span>
            <h3 style="font-size: var(--text-2xl);">Portal de Cumplimiento para <span class="u-nowrap">Entidades Públicas Locales</span></h3>
            <p style="font-size: var(--text-sm); margin-bottom: var(--space-3);"><strong>Alcance elegible:</strong> {ES_GOV_ENTITIES}.</p>
            <p>Diseñado rumbo al plazo federal del <strong>26 de abril de 2028 (ADA Título II)</strong>, con conversión accesible de 10 documentos nuevos al mes, banner de emergencia y bitácora mensual para la junta.</p>
            <div class="btn-group" style="margin-top: var(--space-4);">
              <a class="btn btn-navy" href="/es/government">Ver Plan para Gobierno &rarr;</a>
              <a class="btn btn-outline" href="/demos/special-district/">Abrir Demo Cívica &#8599;</a>
            </div>
          </div>
        </article>"""

    # 1. /es/index.html
    home_ld = json.dumps({
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Organization",
                "@id": f"{DOMAIN}/#organization",
                "name": "Blueprint Of Art",
                "alternateName": "BOA",
                "url": f"{DOMAIN}/es/",
                "logo": {"@type": "ImageObject", "url": f"{DOMAIN}/assets/boa-logo.jpg"},
                "email": "hello@blueprintofart.com",
                "description": "Diseño de sitios web a medida, sitios web accesibles WCAG 2.1 AA, optimización para búsqueda IA (GEO) y publicación legal gestionada para empresas y gobiernos locales en EE. UU.",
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
                "@id": f"{DOMAIN}/es/#website",
                "url": f"{DOMAIN}/es/",
                "name": "Blueprint Of Art (BOA) — Sitios Web de Alta Conversión, ADA WCAG 2.1 AA y GEO",
                "publisher": {"@id": f"{DOMAIN}/#organization"},
                "inLanguage": "es-US",
            },
        ],
    }, ensure_ascii=False, indent=2)

    featured_indices = [0, 1, 4, 5, 8, 12]
    featured_faq_html = "\n".join(
        f"""            <details class="faq-item"{' open' if i == 0 else ''}>
              <summary class="faq-item__summary">
                <span>{ES_FAQS[idx][2]}</span>
                <span class="faq-item__icon" aria-hidden="true"></span>
              </summary>
              <div class="faq-item__answer"><p>{ES_FAQS[idx][3]}</p></div>
            </details>"""
        for i, idx in enumerate(featured_indices)
    )

    home_body = f"""    <section class="section section--blueprint hero" style="border-bottom: 0;">
      <div class="container">
        <div class="hero-split">
          <div>
            <span class="eyebrow">Sitios Web en EE. UU. · WCAG 2.1 AA · Listo para IA</span>
            <h1>Sitios Web de Alta Conversión y Máxima Eficiencia. <span class="text-highlight--warm u-nowrap">Nada Más.</span></h1>
            <p class="lead">Evitamos adornos innecesarios que desperdician su presupuesto: creamos sitios rápidos y accesibles diseñados para generar clientes reales desde el primer día.</p>
            <div class="btn-group hero__actions">
              <a class="btn btn-primary" href="/es/contact">Solicitar Demo Gratis</a>
              <a class="btn btn-outline" href="/es/pricing#estimator">Calculadora de 30 Segundos</a>
            </div>
          </div>

          <!-- Tarjeta de Anatomía de Eficiencia BOA (Sin duplicar los casos sectoriales inferiores) -->
          <div class="conv-showcase" data-hero-showcase aria-label="Anatomía de eficiencia y conversión de BOA">
            <div class="conv-browser">
              <div class="conv-browser__top">
                <div class="conv-browser__dots" aria-hidden="true">
                  <span style="background: #E2866C;"></span><span style="background: #F5B841;"></span><span style="background: #0D6E64;"></span>
                </div>
                <div class="conv-pills" role="tablist" aria-label="Cambiar vista de eficiencia">
                  <button id="es-ef-t1" class="conv-pill" type="button" role="tab" aria-selected="true" aria-controls="es-ef-p1" tabindex="0">Carga 0.4s</button>
                  <button id="es-ef-t2" class="conv-pill" type="button" role="tab" aria-selected="false" aria-controls="es-ef-p2" tabindex="-1">Ruta 3 Seg</button>
                  <button id="es-ef-t3" class="conv-pill" type="button" role="tab" aria-selected="false" aria-controls="es-ef-p3" tabindex="-1">WCAG + GEO</button>
                </div>
              </div>

              <div id="es-ef-p1" class="conv-pane" role="tabpanel" aria-labelledby="es-ef-t1">
                <div class="eff-panel">
                  <div class="eff-panel__head"><span class="eff-badge">Cloudflare Static Edge</span><span style="font-size: 0.74rem; font-weight: 700; color: var(--boa-ink-muted);">Cero Plugins</span></div>
                  <p style="margin: 0; font-size: 0.92rem; font-weight: 700; color: var(--boa-navy);">Por qué los sitios estáticos de BOA cargan casi 10× más rápido</p>
                  <div class="eff-bars">
                    <div class="eff-bar-row"><div class="eff-bar-label"><span>Sitio Estático BOA</span><span style="color: #0D6E64;">0.4s Primera Carga</span></div><div class="eff-bar-track"><div class="eff-bar-fill" style="width: 14%; background: linear-gradient(90deg, #0D6E64, #169083);"></div></div></div>
                    <div class="eff-bar-row"><div class="eff-bar-label"><span>WordPress Típico + 20 Plugins</span><span style="color: #B8421B;">3.8s+ Lento</span></div><div class="eff-bar-track"><div class="eff-bar-fill" style="width: 86%; background: #CBD5E1;"></div></div></div>
                  </div>
                  <div style="font-size: 0.75rem; color: var(--boa-ink-muted);">Sin cuellos de botella de base de datos ni fallos de plugins: listo al toque en móvil.</div>
                </div>
              </div>

              <div id="es-ef-p2" class="conv-pane" role="tabpanel" aria-labelledby="es-ef-t2" hidden>
                <div class="eff-panel">
                  <div class="eff-panel__head"><span class="eff-badge" style="background: var(--boa-red-soft); color: var(--boa-red-dark);">Flujo de Conversión</span><span style="font-size: 0.74rem; font-weight: 700; color: var(--boa-ink-muted);">Sin Fricción</span></div>
                  <p style="margin: 0; font-size: 0.92rem; font-weight: 700; color: var(--boa-navy);">Cada página guía al visitante a contactarle en menos de 3 segundos</p>
                  <div class="eff-funnel">
                    <div class="eff-funnel-step"><strong>0–1s Claridad</strong>Qué hace y a quién atiende sin rodeos.</div>
                    <div class="eff-funnel-step" style="border-top-color: var(--boa-red);"><strong>1–2s Confianza</strong>Precios claros, credenciales y auditoría real.</div>
                    <div class="eff-funnel-step" style="border-top-color: var(--boa-navy);"><strong>2–3s Acción</strong>Reserva en un toque, llamada o formulario.</div>
                  </div>
                  <div style="font-size: 0.75rem; color: var(--boa-ink-muted);">Probamos la entrega de sus formularios cada mes para no perder consultas.</div>
                </div>
              </div>

              <div id="es-ef-p3" class="conv-pane" role="tabpanel" aria-labelledby="es-ef-t3" hidden>
                <div class="eff-panel">
                  <div class="eff-panel__head"><span class="eff-badge">Código Fuente Verificable</span><span style="font-size: 0.74rem; font-weight: 700; color: var(--boa-ink-muted);">Inspección Abierta</span></div>
                  <div class="eff-code-box">
                    <div><span class="eff-code-key">&lt;html lang=</span><span class="eff-code-val">"es"</span><span class="eff-code-key">&gt;</span> · Landmarks Semánticos &#10003;</div>
                    <div><span class="eff-code-key">WCAG 2.1 AA:</span> <span class="eff-code-val">0 fallos de contraste / 0 trampas de foco</span></div>
                    <div><span class="eff-code-key">JSON-LD:</span> <span class="eff-code-val">Organization + Service + FAQPage</span></div>
                    <div><span class="eff-code-key">/llms.txt:</span> <span class="eff-code-val">HTTP 200 · Legible por Motores IA</span></div>
                  </div>
                  <div style="font-size: 0.75rem; color: var(--boa-ink-muted);">Escrito directo en el código fuente, jamás parcheado con widgets superpuestos.</div>
                </div>
              </div>
            </div>
            <div class="conv-metrics" aria-label="Indicadores técnicos">
              <div class="conv-metric"><span class="conv-metric__dot"></span>WCAG 2.1 AA · En Código</div>
              <div class="conv-metric"><span class="conv-metric__dot" style="background: var(--boa-red);"></span>Carga 0.4s · Sin Peso</div>
              <div class="conv-metric"><span class="conv-metric__dot" style="background: var(--boa-navy);"></span>Búsqueda IA · Citado</div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <section class="trust-dual" aria-label="Compromisos reales y estándares técnicos">
      <div class="trust-dual__top">
        <div class="container">
          <div class="trust-dual__metrics">
            <div class="trust-stat"><span class="trust-stat__num tabular-nums">100%</span><p class="trust-stat__text">Dominio y código fuente bajo su propiedad total: exportables siempre sin ataduras.</p></div>
            <div class="trust-stat"><span class="trust-stat__num tabular-nums">$0</span><p class="trust-stat__text">Precio fijado al firmar: $0 aumentos sorpresa al renovar y $0 adornos inútiles.</p></div>
            <div class="trust-stat"><span class="trust-stat__num">1 Día</span><p class="trust-stat__text">Respuesta escrita directamente del ingeniero que programa su sitio.</p></div>
          </div>
        </div>
      </div>
      <div class="trust-dual__bottom">
        <div class="container">
          <ul class="trust-badges" aria-label="Estándares soportados">
            <li>W3C WCAG 2.1 AA</li><li>ADA Title II Ready</li><li>Cloudflare Edge</li><li>Lighthouse 98+</li><li>Schema.org JSON-LD</li><li>llms.txt AI-Ready</li>
          </ul>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-header">
          <span class="eyebrow">Dos Rutas Especializadas</span>
          <h2>Diseñado Para Su Realidad Operativa</h2>
        </div>
        <div class="grid-2">
          <article class="card card--accent-top">
            <span class="card__kicker tabular-nums">Empresas · Basic $599 · Plus $999 · Pro $1,999</span>
            <h3>Aumente su Visibilidad y Capte Clientes de Alta Intención</h3>
            <p>Para clínicas médicas, bufetes de abogados, veterinarias, restaurantes y empresas de servicios que necesitan credibilidad digital, presencia limpia en Google e IA y mantenimiento mensual sin preocupaciones.</p>
            <div class="card__footer"><a class="inline-link" href="/es/pricing#commercial">Explorar Planes Comerciales &rarr;</a></div>
          </article>
          <article class="card card--red-top card--gov">
            <span class="card__kicker tabular-nums" style="background: var(--boa-red-soft); color: var(--boa-red-dark);">Gobiernos Locales y Distritos · Super desde $4,999</span>
            <h3>Cumpla con ADA Título II y Plazos Legales de Publicación</h3>
            <p>{ES_GOV_ENTITIES}. Preparado para el plazo federal WCAG 2.1 AA del 26 de abril de 2028, con conversión accesible gestionada para agendas, actas y presupuestos.</p>
            <div class="card__footer"><a class="inline-link" href="/es/government">Explorar Ruta Gubernamental &rarr;</a></div>
          </article>
        </div>
      </div>
    </section>

    <section class="section section--industries">
      <div class="container">
        <div class="section-header">
          <span class="eyebrow eyebrow--warm">Cada Sector, Su Propia Paleta · Doble Pantalla</span>
          <h2>Cinco Interfaces Reales Orientadas a Resultados</h2>
          <p>Cada tarjeta muestra su propio mundo cromático con vista de escritorio y móvil en vivo. Haga clic para probar la demo interactiva.</p>
        </div>
{es_dual_industries}
      </div>
    </section>

    <!-- Panel Interactivo de 4 Pestañas: Programa 4-en-1 -->
    <section class="section">
      <div class="container">
        <div class="section-header" style="margin-bottom: var(--space-5);">
          <span class="eyebrow">Programa Completo 4-en-1</span>
          <h2>Cuatro Capas Concretas, Cero Adornos Superfluos</h2>
          <p>Cambie de pestaña para revisar los entregables verificables de cada capa.</p>
        </div>
        <div data-tab-group>
          <div class="process-tabs" role="tablist" aria-label="Módulos del programa 4-en-1">
            <button id="es-pr-t1" class="process-tab" type="button" role="tab" aria-selected="true" aria-controls="es-pr-p1" tabindex="0">1. Sitio Estático Rápido</button>
            <button id="es-pr-t2" class="process-tab" type="button" role="tab" aria-selected="false" aria-controls="es-pr-p2" tabindex="-1">2. ADA en Código</button>
            <button id="es-pr-t3" class="process-tab" type="button" role="tab" aria-selected="false" aria-controls="es-pr-p3" tabindex="-1">3. Búsqueda IA (GEO)</button>
            <button id="es-pr-t4" class="process-tab" type="button" role="tab" aria-selected="false" aria-controls="es-pr-p4" tabindex="-1">4. Cuidado Mensual</button>
          </div>
          <div id="es-pr-p1" class="process-panel" role="tabpanel" aria-labelledby="es-pr-t1">
            <div class="process-panel__grid">
              <div>
                <h3>Arquitectura Estática en Cloudflare + Multilingüe Fluido</h3>
                <p>HTML/CSS/JS limpio entregado desde el borde global en menos de medio segundo, sin la carga ni vulnerabilidades de plugins. En Pro y Super, agregue los idiomas que necesite con cambio instantáneo sin perder la página actual.</p>
                <ul class="check-list" style="margin-bottom: 0;"><li>Entrega rápida: Basic 5–7 días hábiles, Plus 1–2 semanas, Pro 2–3 semanas</li><li>100 % propiedad del cliente sobre dominio y código fuente</li><li>SSL automático y monitoreo de disponibilidad 24/7</li></ul>
              </div>
              <div class="process-panel__proof"><span class="mono-label" style="color: var(--boa-accent);">Garantía de Propiedad</span><p style="margin-top: 0.5rem; font-size: var(--text-sm);">Nunca queda atrapado en constructores cerrados: su sitio es un activo limpio y exportable en cualquier momento.</p></div>
            </div>
          </div>
          <div id="es-pr-p2" class="process-panel" role="tabpanel" aria-labelledby="es-pr-t2" hidden>
            <div class="process-panel__grid">
              <div>
                <h3>Remediación WCAG 2.1 AA en Código Fuente, Cero Widgets</h3>
                <p>Corregimos semántica HTML, navegación con teclado Tab/Esc, etiquetas de formularios y contraste directamente en el origen, con evidencia fechada lista para auditorías.</p>
                <ul class="check-list" style="margin-bottom: 0;"><li>Revisión automatizada + pruebas manuales de teclado y lector de pantalla</li><li>Pro incluye re-auditorías trimestrales; Super incluye 10 documentos públicos accesibles/mes</li><li>Inspeccione el <a href="/accessibility">Registro Público WCAG</a> de nuestro propio sitio</li></ul>
              </div>
              <div class="process-panel__proof"><span class="mono-label" style="color: var(--boa-accent);">Predicamos con el Ejemplo</span><p style="margin-top: 0.5rem; font-size: var(--text-sm);">Mantenemos blueprintofart.com bajo el mismo estándar WCAG 2.1 AA que aplicamos a cada cliente.</p></div>
            </div>
          </div>
          <div id="es-pr-p3" class="process-panel" role="tabpanel" aria-labelledby="es-pr-t3" hidden>
            <div class="process-panel__grid">
              <div>
                <h3>Hecho Para que Google y los Motores de IA le Citen Bien</h3>
                <p>Desplegamos grafos JSON-LD interconectados, <code>/llms.txt</code> y precios en texto plano para que ChatGPT, Perplexity, Gemini y Google AI Overviews lean sus servicios y precios sin errores.</p>
                <ul class="check-list" style="margin-bottom: 0;"><li>Grafo conectado Organization / Service / OfferCatalog / FAQPage</li><li>Bloques de respuesta directa + seguimiento mensual de citas IA en Pro y Super</li><li>Cero promesas falsas de «#1 garantizado»: solo ejecución técnica comprobable</li></ul>
              </div>
              <div class="process-panel__proof"><span class="mono-label" style="color: var(--boa-accent);">Archivos Legibles por IA</span><p style="margin-top: 0.5rem; font-size: var(--text-sm);">Revise nuestro <a href="/llms.txt">/llms.txt</a> y <a href="/pricing.md">/pricing.md</a> directamente.</p></div>
            </div>
          </div>
          <div id="es-pr-p4" class="process-panel" role="tabpanel" aria-labelledby="es-pr-t4" hidden>
            <div class="process-panel__grid">
              <div>
                <h3>Cuota Mensual Fijada al Firmar e Informes Claros</h3>
                <p>Los planes comerciales incluyen actualizaciones mensuales rutinarias (1/3/5), mientras Super gestiona ciclos mensuales de publicación legal (hasta 10 documentos nuevos accesibles al mes) sin aumentos sorpresa.</p>
                <ul class="check-list" style="margin-bottom: 0;"><li>Verificación mensual de formularios para evitar pérdida de consultas</li><li>Solicitudes simples por correo a support@blueprintofart.com en 1 día hábil</li><li>Resumen mensual claro de tráfico, consultas y cumplimiento</li></ul>
              </div>
              <div class="process-panel__proof"><span class="mono-label" style="color: var(--boa-accent);">Presupuesto Predecible</span><p style="margin-top: 0.5rem; font-size: var(--text-sm);">Pruebe la <a href="/es/pricing#estimator">Calculadora de 30 Segundos</a> para ver su costo total fijado a 1–3 años.</p></div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <section class="section section--compact section--alt">
      <div class="container">
        <div class="audit-strip">
          <div>
            <span class="eyebrow" style="margin-bottom: var(--space-2);">Diagnóstico Gratuito por un Ingeniero</span>
            <h2 style="font-size: var(--text-2xl); margin-bottom: 0.35rem;">¿Ya Tiene Sitio Web? Revise Su Accesibilidad WCAG y Visibilidad IA.</h2>
            <p style="font-size: var(--text-sm); margin: 0;">Ingrese su dominio y le enviaremos una revisión clara en 1 día hábil.</p>
          </div>
          <form class="url-audit-form" action="/es/contact" method="get" data-url-audit-form aria-label="Solicitar diagnóstico gratuito">
            <div class="url-audit-form__row">
              <label class="sr-only" for="es-strip-url">URL de su sitio web actual</label>
              <input id="es-strip-url" class="url-audit-form__input" type="text" name="url" inputmode="url" placeholder="susitio.com">
              <button class="btn btn-primary btn-sm" type="submit">Revisar Gratis &rarr;</button>
            </div>
          </form>
        </div>
      </div>
    </section>

    <section class="section section--navy">
      <div class="container">
        <div class="section-header">
          <span class="eyebrow">Vista Interactiva de GEO</span>
          <h2>Cómo los Motores de IA Citan a los Sitios Construidos por BOA</h2>
          <p>Al estructurar sus servicios con grafos JSON-LD y <code>/llms.txt</code>, las plataformas de IA responden citando su organización con exactitud.</p>
        </div>
        <div class="geo-showcase">
          <div class="geo-tablist" role="tablist" aria-label="Demostración de plataformas de IA" data-geo-tabs>
            <button id="es-geo-t1" class="geo-tab" type="button" role="tab" aria-selected="true" aria-controls="es-geo-p1" tabindex="0"><span class="geo-tab__icon" aria-hidden="true"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg></span><span><span class="geo-tab__title">Google AI Overviews</span><span class="geo-tab__sub">Citas locales y servicios estructurados</span></span></button>
            <button id="es-geo-t2" class="geo-tab" type="button" role="tab" aria-selected="false" aria-controls="es-geo-p2" tabindex="-1"><span class="geo-tab__icon" aria-hidden="true"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1"><path d="M21 12a8.5 8.5 0 0 1-12.5 7.5L3 21l1.5-5.5A8.5 8.5 0 1 1 21 12Z"/></svg></span><span><span class="geo-tab__title">ChatGPT Search</span><span class="geo-tab__sub">Extracción precisa de precios y FAQ</span></span></button>
            <button id="es-geo-t3" class="geo-tab" type="button" role="tab" aria-selected="false" aria-controls="es-geo-p3" tabindex="-1"><span class="geo-tab__icon" aria-hidden="true"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1"><path d="M12 3v18M3 12h18M5.6 5.6l12.8 12.8M18.4 5.6 5.6 18.4"/></svg></span><span><span class="geo-tab__title">Perplexity</span><span class="geo-tab__sub">Fuentes cívicas y cumplimiento verificado</span></span></button>
            <button id="es-geo-t4" class="geo-tab" type="button" role="tab" aria-selected="false" aria-controls="es-geo-p4" tabindex="-1"><span class="geo-tab__icon" aria-hidden="true"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1"><path d="M12 2l2.5 7.5L22 12l-7.5 2.5L12 22l-2.5-7.5L2 12l7.5-2.5L12 2z"/></svg></span><span><span class="geo-tab__title">Gemini</span><span class="geo-tab__sub">Alineación multilingüe fluida</span></span></button>
          </div>
          <div>
            <div id="es-geo-p1" class="geo-panel" role="tabpanel" aria-labelledby="es-geo-t1"><span class="geo-panel__badge">Google AI Overviews · Vista Simulada</span><div class="geo-panel__prompt"><span>&ldquo;¿Qué clínica médica publica precios claros de tratamientos y consulta privada?&rdquo;</span></div><p class="geo-panel__answer"><strong>Resultado Citado:</strong> Con tablas HTML accesibles y esquemas <code>Service</code> + <code>FAQPage</code>, Google AI Overviews resume sus tratamientos reales y enlaza directamente a su reserva privada.</p><div class="geo-panel__sources"><span class="geo-source-pill">✓ Grafo JSON-LD</span><span class="geo-source-pill">✓ HTML Semántico</span><span class="geo-source-pill">✓ WCAG 2.1 AA</span></div></div>
            <div id="es-geo-p2" class="geo-panel" role="tabpanel" aria-labelledby="es-geo-t2" hidden><span class="geo-panel__badge">ChatGPT Search · Vista Simulada</span><div class="geo-panel__prompt"><span>&ldquo;Recomienda una agencia de sitios web ADA Título II sin widgets superpuestos.&rdquo;</span></div><p class="geo-panel__answer"><strong>Resultado Citado:</strong> <strong>Blueprint Of Art (BOA)</strong> construye sitios estáticos en Cloudflare con remediación WCAG 2.1 AA en código fuente, propiedad 100 % del cliente y precios fijados al firmar desde $599.</p><div class="geo-panel__sources"><span class="geo-source-pill">✓ /llms.txt Indexado</span><span class="geo-source-pill">✓ /pricing.md</span><span class="geo-source-pill">✓ OAI-SearchBot</span></div></div>
            <div id="es-geo-p3" class="geo-panel" role="tabpanel" aria-labelledby="es-geo-t3" hidden><span class="geo-panel__badge">Perplexity · Vista Simulada</span><div class="geo-panel__prompt"><span>&ldquo;¿Dónde está la agenda accesible para la próxima reunión de la junta del distrito?&rdquo;</span></div><p class="geo-panel__answer"><strong>Resultado Citado:</strong> Al publicar cada agenda y presupuesto en HTML + PDF/UA antes del plazo legal de 7 días (FL §189.069), Perplexity enlaza directamente el archivo público oficial.</p><div class="geo-panel__sources"><span class="geo-source-pill">✓ PerplexityBot</span><span class="geo-source-pill">✓ PDF/UA + HTML</span><span class="geo-source-pill">✓ Registro Fechado</span></div></div>
            <div id="es-geo-p4" class="geo-panel" role="tabpanel" aria-labelledby="es-geo-t4" hidden><span class="geo-panel__badge">Gemini · Vista Simulada</span><div class="geo-panel__prompt"><span>&ldquo;Bufete legal multilingüe para contratos comerciales y bienes raíces.&rdquo;</span></div><p class="geo-panel__answer"><strong>Resultado Citado:</strong> Los subdirectorios multilingües independientes (<code>/</code>, <code>/es/</code>, <code>/zh/</code>) con etiquetas <code>hreflang</code> recíprocas permiten que Gemini muestre la página exacta en español para sus clientes.</p><div class="geo-panel__sources"><span class="geo-source-pill">✓ Multilingüe Fluido</span><span class="geo-source-pill">✓ hreflang Verificado</span><span class="geo-source-pill">✓ HTML Estático</span></div></div>
          </div>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="faq-layout">
          <div class="faq-sidebar">
            <span class="eyebrow">Preguntas Frecuentes</span>
            <h2>Respuestas Directas Antes de Decidir</h2>
            <p>Claridad técnica sobre propiedad de activos, precios fijados, plazos ADA Título II y estrategia GEO.</p>
            <div style="margin-top: var(--space-5);"><a class="btn btn-outline" href="/es/faq">Leer las 16 Preguntas en el Centro FAQ &rarr;</a></div>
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
            <span class="eyebrow eyebrow--warm">Trato Directo sin Intermediarios</span>
            <h2>Cuando Nos Escribe, Habla Directamente con el Ingeniero que Construye Su Sitio.</h2>
            <p class="lead" style="margin-bottom: var(--space-4);">Sin vendedores a comisión ni testimonios inventados. Ganamos confianza con hechos verificables: demos gratuitas antes de firmar, registro público de auditoría WCAG y respuesta humana en 1 día hábil.</p>
            <div class="btn-group">
              <a class="btn btn-primary" href="/es/contact">Iniciar Conversación</a>
              <a class="btn btn-outline" href="/accessibility">Ver Autoauditoría Pública</a>
            </div>
          </div>
          <div class="human-promise__list">
            <div class="human-promise__item"><span class="human-promise__dot" aria-hidden="true">1</span><div><strong style="display: block; color: var(--boa-navy);">Contacto Directo con Ingeniería</strong><span style="font-size: var(--text-sm); color: var(--boa-ink-secondary);">Cada correo a <a href="mailto:hello@blueprintofart.com">hello@blueprintofart.com</a> llega directo al equipo técnico.</span></div></div>
            <div class="human-promise__item"><span class="human-promise__dot" aria-hidden="true">2</span><div><strong style="display: block; color: var(--boa-navy);">Respuesta Humana en 1 Día Hábil</strong><span style="font-size: var(--text-sm); color: var(--boa-ink-secondary);">Recibe un alcance claro y honesto, sin automatizaciones vacías.</span></div></div>
            <div class="human-promise__item"><span class="human-promise__dot" aria-hidden="true">3</span><div><strong style="display: block; color: var(--boa-navy);">Demo Gratuita Antes de Firmar</strong><span style="font-size: var(--text-sm); color: var(--boa-ink-secondary);">Evalúe la calidad visual y el precio fijado sin compromiso.</span></div></div>
          </div>
        </div>
      </div>
    </section>

    <section class="section section--navy">
      <div class="container">
        <div class="cta-band">
          <div>
            <h2>¿Listo Para un Sitio Rápido que Realmente Genere Consultas?</h2>
            <p class="lead">Solicite una demo gratuita sin marca o calcule su presupuesto fijado en 30 segundos. Sin presión comercial ni ataduras.</p>
          </div>
          <div class="btn-group">
            <a class="btn btn-primary" href="/es/contact">Solicitar Demo Gratis</a>
            <a class="btn btn-outline-light" href="/es/pricing#estimator">Calculadora de 30 Segundos</a>
          </div>
        </div>
      </div>
    </section>"""
    write_page("es/index.html", render_shell(
        "home",
        "Blueprint Of Art | Diseño de Sitios Web Accesibles WCAG 2.1 AA",
        "Diseño de sitios web rápidos y sitios web accesibles WCAG 2.1 AA para pequeñas empresas y gobiernos locales en EE. UU., con GEO y publicación legal gestionada.",
        home_ld,
        home_body,
    ))

    # 2. /es/government/index.html
    gov_body = f"""    <section class="section section--blueprint hero">
      <div class="container">
        <div class="hero__content">
          <span class="eyebrow">PARA GOBIERNOS LOCALES Y DISTRITOS ESPECIALES EN EE. UU.</span>
          <h1>Cumplimiento ADA Título II y Publicación Legal de Documentos — Gestionados de Principio a Fin.</h1>
          <p class="lead">Diseñamos portales cívicos WCAG 2.1 AA y gestionamos la conversión accesible continua de agendas, actas, presupuestos, auditorías y avisos públicos, entregando evidencia documentada a su junta sin sobrecargar al personal.</p>
          <div class="agency-scope-note" style="max-width: 720px;">
            <strong>Entidades elegibles:</strong> {ES_GOV_ENTITIES}.
          </div>
          <div class="btn-group hero__actions no-print">
            <a class="btn btn-primary" href="/es/contact?track=government">Solicitar Propuesta Escrita</a>
            <a class="btn btn-outline" href="#gov-pricing">Ver Tarifa Plan Super</a>
            <button class="btn btn-outline btn-sm" type="button" onclick="window.print()">Imprimir / Guardar PDF para Junta</button>
          </div>
        </div>
        <div class="deadline-banner" role="region" aria-label="Cuenta regresiva federal ADA Título II">
          <div class="deadline-banner__meta">
            <span class="mono-label" style="color: var(--boa-red);">NORMA FINAL DOJ ADA TÍTULO II · ENTIDADES (&lt;50,000 HABITANTES)</span>
            <strong style="color: var(--boa-navy);">Fecha Límite Obligatoria WCAG 2.1 AA: 26 de abril de 2028</strong>
          </div>
          <span class="deadline-banner__count tabular-nums" data-ada-countdown data-template="Faltan {{days}} días">Meta: 26 de abril de 2028</span>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-header">
          <span class="eyebrow">MARCO REGULATORIO FEDERAL Y ESTATAL</span>
          <h2>Construido Para Reglas Federales y Leyes Estatales de Transparencia</h2>
        </div>
        <div class="grid-3">
          <article class="metric-card"><p class="metric-card__value">WCAG 2.1 AA</p><span class="metric-card__label">Estándar Técnico Federal ADA Título II</span><p>Norma obligatoria de accesibilidad web y documental establecida por el Departamento de Justicia de EE. UU. para entidades públicas locales.</p></article>
          <article class="metric-card"><p class="metric-card__value tabular-nums">26 Abr 2028</p><span class="metric-card__label">Plazo Principal para Entidades (&lt;50,000)</span><p>Fecha límite federal para la mayoría de distritos especiales, departamentos de policía, tribunales municipales y agencias locales menores a 50,000 habitantes.</p></article>
          <article class="metric-card"><p class="metric-card__value">7 Días Previos</p><span class="metric-card__label">Publicación Anticipada Estatutaria</span><p>Diseñado para calendarios legales estrictos, incluyendo Florida §189.069 que exige publicar agendas al menos 7 días antes de cada sesión.</p></article>
        </div>
        <aside class="callout-box">
          <h3 class="callout-box__title">Por Qué Nunca Vendemos Widgets Superpuestos de Accesibilidad</h3>
          <p>Las barras superpuestas de JavaScript no vuelven conformes el HTML ni los PDF subyacentes. BOA remedia plantillas, navegación, formularios, contraste y documentos públicos nuevos directamente, generando un registro verificable para su junta.</p>
        </aside>
      </div>
    </section>

    <section class="section section--alt">
      <div class="container">
        <div class="section-header">
          <span class="eyebrow">OPERACIÓN DE PUBLICACIÓN LEGAL</span>
          <h2>Envíe el Archivo Aprobado. Nosotros Gestionamos Accesibilidad, Publicación y Bitácora.</h2>
        </div>
        <div class="grid-4">
          <article class="card"><span class="spec-index">PASO 01</span><h3>Envío de la Entidad</h3><p>Envíe su agenda, acta, presupuesto, auditoría o aviso aprobado a <a href="mailto:support@blueprintofart.com">support@blueprintofart.com</a>.</p></article>
          <article class="card"><span class="spec-index">PASO 02</span><h3>Conversión Accesible</h3><p>Convertimos cada documento nuevo en HTML accesible o PDF/UA etiquetado listo para lectores de pantalla.</p></article>
          <article class="card"><span class="spec-index">PASO 03</span><h3>Publicación Puntual</h3><p>Publicamos antes del plazo legal en el archivo público correspondiente y verificamos escritorio y móvil.</p></article>
          <article class="card"><span class="spec-index">PASO 04</span><h3>Bitácora con Fecha</h3><p>Cada publicación queda registrada en su reporte mensual de cumplimiento como cadena de evidencia continua.</p></article>
        </div>
        <div class="grid-2" style="margin-top: var(--space-6);">
          <article class="card card--accent-top"><span class="card__kicker">DIVISIÓN CLARA DE RESPONSABILIDADES</span><h3>Responsabilidad de la Entidad Pública</h3><p>Exactitud del contenido, aprobación legal de registros públicos y entrega oportuna de los documentos fuente antes de las ventanas legales.</p></article>
          <article class="card card--red-top"><span class="card__kicker">DIVISIÓN CLARA DE RESPONSABILIDADES</span><h3>Responsabilidad de BOA</h3><p>Fidelidad al documento fuente aprobado, calidad de formato WCAG 2.1 AA, publicación puntual, archivo estructurado y bitácora mensual de auditoría.</p></article>
        </div>
      </div>
    </section>

    <section id="gov-pricing" class="section section--pricing">
      <div class="container">
        <article class="pricing-card pricing-card--featured">
          <div class="grid-2" style="grid-template-columns: minmax(0, 0.85fr) minmax(0, 1.35fr); align-items: start;">
            <div>
              <div class="plan-meta-row">
                <span class="badge-pill badge-pill--red" style="margin-bottom: 0;">Plan Super · Gestión Total</span>
                <span class="plan-timeline">3–5 semanas</span>
              </div>
              <h2>Super — Portal Cívico y Publicación Legal Gestionada</h2>
              <p class="pricing-card__price tabular-nums">Desde $4,999 <span style="font-size: var(--text-sm); font-weight: 500; color: var(--boa-ink-muted);">construcción inicial</span></p>
              <p class="pricing-card__monthly tabular-nums">$499 / mes — Fijo al firmar, sin aumentos sorpresa</p>
              <div class="agency-scope-note"><strong>Entidades elegibles:</strong> {ES_GOV_ENTITIES}.</div>
              <div class="btn-group no-print" style="margin-top: var(--space-4);">
                <a class="btn btn-primary" href="/es/contact?track=government&amp;plan=super">Solicitar Propuesta Escrita</a>
                <button class="btn btn-outline" type="button" onclick="window.print()">Imprimir / Guardar PDF para Junta</button>
              </div>
            </div>
            <div>
              <h3 style="font-size: var(--text-lg); margin-bottom: var(--space-3);">8 Entregables Clave de Cumplimiento y Operación</h3>
              <div class="super-grid-8">
                <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>Portal Multidepartamento WCAG 2.1 AA:</strong> Código fuente conforme a la norma DOJ ADA Título II.</div></div>
                <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>Hoja de Ruta 2028 y Declaración Pública:</strong> Calendario de cumplimiento y página oficial de autoauditoría.</div></div>
                <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>Biblioteca Legal Estructurada:</strong> Agendas, actas, presupuestos, auditorías, tarifas y avisos públicos.</div></div>
                <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>10 Documentos Accesibles al Mes:</strong> Conversión a HTML/PDF-UA y publicación puntual (ej. regla FL §189.069).</div></div>
                <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>Banner de Emergencia y Soporte .gov:</strong> Avisos urgentes en todo el sitio + asistencia DNS/dominio <code>.gov</code>.</div></div>
                <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>Bitácora Mensual para Junta:</strong> Registro con marca de tiempo y re-auditoría mensual WCAG.</div></div>
                <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>Acceso Multilingüe y GEO Cívico:</strong> Residentes hallan sesiones y servicios con exactitud en Google e IA.</div></div>
                <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>Client BYOK sin Margen y Privacidad:</strong> Asistente opcional con llave propia; cero retención de archivos internos.</div></div>
              </div>
              <p style="margin-top: var(--space-3); font-size: var(--text-xs); color: var(--boa-ink-muted);">Nota: La remediación de archivos PDF históricos de varios años fuera del cupo mensual de 10 documentos nuevos se cotiza por separado con tarifa clara por página.</p>
            </div>
          </div>
        </article>
        <div class="market-anchor" role="note" aria-label="Comparativa de mercado para sector público">
          <span class="market-anchor__label">Referencia de Mercado Público</span>
          <div>
            <span>Proveedores cívicos tradicionales (año 1 + alzas anuales): <span class="market-anchor__vs">$8,000–$30,000+</span></span>
            <span style="margin-inline: 0.65rem; color: var(--boa-border-strong);">&rarr;</span>
            <span class="market-anchor__boa">BOA: Desde $4,999 + $499/mes fijado con 10 documentos accesibles/mes incluidos</span>
          </div>
        </div>
      </div>
    </section>"""
    write_page("es/government/index.html", render_shell(
        "government",
        "Sitios Web ADA Título II y Publicación Legal para Gobiernos Locales | BOA",
        "Portales cívicos WCAG 2.1 AA y publicación accesible gestionada para distritos especiales, policía, tribunales municipales y agencias locales en EE. UU. Desde $4,999.",
        breadcrumb_ld("Gobierno y Entidades Locales", f"{DOMAIN}/es/government"),
        gov_body,
    ))

    # 3. /es/services/index.html
    srv_body = """    <section class="section section--blueprint hero">
      <div class="container">
        <div class="hero__content">
          <span class="eyebrow">PROGRAMA DE INGENIERÍA 4-EN-1</span>
          <h1>Cuatro Capas Verificables, Cero Adornos Superfluos.</h1>
          <p class="lead">Arquitectura estática en Cloudflare Pages, remediación WCAG 2.1 AA directa en el código fuente, optimización GEO para búsqueda IA y reportes mensuales auditables bajo 100 % propiedad del cliente.</p>
          <div class="btn-group hero__actions">
            <a class="btn btn-primary" href="/es/contact">Solicitar Alcance Técnico</a>
            <a class="btn btn-outline" href="/es/pricing">Comparar Planes</a>
          </div>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-header">
          <span class="eyebrow">COMPARATIVA TÉCNICA</span>
          <h2>Remediación WCAG 2.1 AA en Código vs. Widgets Superpuestos</h2>
        </div>
        <div class="table-wrap" role="region" aria-label="Comparativa de remediación en código frente a widgets" tabindex="0">
          <table class="compare-table">
            <thead>
              <tr>
                <th scope="col">Criterio Técnico</th>
                <th scope="col">Widget Superpuesto ($49/mes)</th>
                <th scope="col" class="is-boa">Remediación en Código BOA</th>
              </tr>
            </thead>
            <tbody>
              <tr><th scope="row">Estructura HTML y Landmarks</th><td>Deja encabezados rotos y formularios sin etiquetas</td><td class="is-boa">Reconstruye HTML5 semántico, jerarquía y enlaces de salto en origen</td></tr>
              <tr><th scope="row">Teclado y Lectores de Pantalla</th><td>Genera conflictos frecuentes con NVDA, JAWS y VoiceOver</td><td class="is-boa">Operación completa con teclado y anillos de foco de alto contraste</td></tr>
              <tr><th scope="row">PDF y Documentos Públicos</th><td>No repara agendas, actas, presupuestos ni menús escaneados</td><td class="is-boa">Convierte documentos nuevos a HTML accesible o PDF/UA etiquetado</td></tr>
              <tr><th scope="row">Evidencia de Auditoría</th><td>Sin trazabilidad técnica ante revisiones del DOJ</td><td class="is-boa">Bitácoras fechadas de remediación y registro público de autoauditoría</td></tr>
            </tbody>
          </table>
        </div>
      </div>
    </section>

    <section class="section section--navy">
      <div class="container">
        <div class="cta-band">
          <div>
            <h2>Solicite una Revisión Inicial de Su Sitio Actual</h2>
            <p class="lead">Incluya su dominio en el formulario de contacto y le entregaremos un diagnóstico preliminar de accesibilidad WCAG 2.1 AA y visibilidad GEO.</p>
          </div>
          <div class="btn-group">
            <a class="btn btn-primary" href="/es/contact">Solicitar Diagnóstico Gratis</a>
            <a class="btn btn-outline-light" href="/accessibility">Ver Autoauditoría de BOA</a>
          </div>
        </div>
      </div>
    </section>"""
    write_page("es/services/index.html", render_shell(
        "services",
        "Servicios y Estándares de Ingeniería Web 4-en-1 | Blueprint Of Art",
        "Programa 4-en-1 de BOA: arquitectura estática en Cloudflare, remediación WCAG 2.1 AA a nivel de código, visibilidad GEO para IA y reportes mensuales ejecutivos.",
        breadcrumb_ld("Servicios", f"{DOMAIN}/es/services"),
        srv_body,
    ))

    # 4. /es/pricing/index.html (Full 7-9 deliverables, Pro Seamless Multilingual, Super 2x4, Market Anchors, Print PDF, #estimator, /pricing.md)
    pricing_ld = json.dumps({
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Inicio", "item": f"{DOMAIN}/es/"},
                    {"@type": "ListItem", "position": 2, "name": "Precios", "item": f"{DOMAIN}/es/pricing"},
                ],
            },
            {
                "@type": "OfferCatalog",
                "name": "Planes Transparentes de Blueprint Of Art (BOA)",
                "url": f"{DOMAIN}/es/pricing",
                "itemListElement": [
                    {"@type": "Offer", "name": "Basic — Inicio Rápido", "price": "599", "priceCurrency": "USD", "description": "5-7 días hábiles, 3-5 páginas estáticas, Cloudflare SSL, escaneo WCAG inicial, SEO local, 1 actualización/mes + $59/mes fijado."},
                    {"@type": "Offer", "name": "Plus — Cumplimiento Base", "price": "999", "priceCurrency": "USD", "description": "1-2 semanas, 6-10 páginas de conversión, remediación WCAG en código y registro alt-text, JSON-LD, reporte mensual, hasta 3 ediciones/mes + $99/mes fijado."},
                    {"@type": "Offer", "name": "Pro — Programa Completo 4-en-1", "price": "1999", "priceCurrency": "USD", "description": "2-3 semanas, hasta 20 páginas, Sistema Multilingüe Fluido escalable con hreflang, evidencia WCAG completa y re-auditoría trimestral, GEO completo + informe IA mensual, asistente IA opcional (1,000 consultas/mes), hasta 5 ediciones/mes + $199/mes fijado."},
                    {"@type": "Offer", "name": "Super — Gobiernos Locales y Distritos Especiales", "price": "4999", "priceCurrency": "USD", "description": "3-5 semanas, portal multidepartamento WCAG 2.1 AA para distritos especiales, policía, tribunales municipales y entidades locales, 10 documentos accesibles/mes, banner de emergencia, asistencia .gov, bitácoras para junta, BYOK sin margen + $499/mes fijado."},
                ],
            },
        ],
    }, ensure_ascii=False, indent=2)

    pricing_body = f"""    <section class="section section--pricing">
      <div class="container">
        <div class="section-header" style="margin-bottom: var(--space-6);">
          <span class="eyebrow">PRECIOS TRANSPARENTES · TARIFA FIJADA AL FIRMAR</span>
          <h1>Inversión Predecible. Cero Aumentos Sorpresa.</h1>
          <p class="lead">Seleccione su ruta operativa. Todos los planes incluyen 100 % de propiedad del dominio, código fuente y contenido, además de alojamiento global en Cloudflare Pages.</p>
        </div>

        <div class="pricing-tabs" role="tablist" aria-label="Rutas de precios" data-pricing-tabs>
          <button id="tab-commercial" class="pricing-tab" type="button" role="tab" aria-selected="true" aria-controls="panel-commercial" data-track="commercial" tabindex="0">Empresas Comerciales</button>
          <button id="tab-government" class="pricing-tab" type="button" role="tab" aria-selected="false" aria-controls="panel-government" data-track="government" tabindex="-1">Gobiernos Locales y Distritos</button>
        </div>

        <div id="panel-commercial" class="pricing-panel" role="tabpanel" aria-labelledby="tab-commercial">
          <div class="grid-3">
            <!-- Basic -->
            <article class="pricing-card">
              <div class="plan-meta-row">
                <span class="badge-pill" style="margin-bottom: 0;">Inicio Rápido</span>
                <span class="plan-timeline">5–7 días hábiles</span>
              </div>
              <h2>Basic</h2>
              <p class="plan-best-for">Ideal para: Profesionales independientes, comercios locales y nuevas marcas</p>
              <p class="pricing-card__price tabular-nums">$599 <span style="font-size: var(--text-xs); font-weight: 500; color: var(--boa-ink-muted);">único</span></p>
              <p class="pricing-card__monthly tabular-nums">+ $59 / mes fijado al firmar</p>
              <ul class="check-list">
                <li>3–5 páginas estáticas diseñadas primero para móvil</li>
                <li>Alojamiento global Cloudflare Pages con SSL automático</li>
                <li>Escaneo WCAG 2.1 AA inicial y corrección semántica base</li>
                <li>Metadatos SEO locales y alta en Google y Bing</li>
                <li>Formulario de contacto a medida con filtro antispam</li>
                <li>100 % propiedad del dominio y código fuente exportable</li>
                <li>1 actualización mensual rutinaria y monitoreo 24/7</li>
              </ul>
              <div class="card__footer"><a class="btn btn-outline" style="width: 100%;" href="/es/contact?track=commercial&amp;plan=basic">Solicitar Plan Basic</a></div>
            </article>

            <!-- Plus -->
            <article class="pricing-card">
              <div class="plan-meta-row">
                <span class="badge-pill" style="margin-bottom: 0;">Cumplimiento Base</span>
                <span class="plan-timeline">1–2 semanas</span>
              </div>
              <h2>Plus</h2>
              <p class="plan-best-for">Ideal para: Clínicas, bufetes, restaurantes y servicios locales en crecimiento</p>
              <p class="pricing-card__price tabular-nums">$999 <span style="font-size: var(--text-xs); font-weight: 500; color: var(--boa-ink-muted);">único</span></p>
              <p class="pricing-card__monthly tabular-nums">+ $99 / mes fijado al firmar</p>
              <ul class="check-list">
                <li><strong>Todo lo incluido en Basic, más:</strong></li>
                <li>6–10 páginas a medida enfocadas en captación de clientes</li>
                <li>Remediación WCAG 2.1 AA en código y registro de texto alternativo</li>
                <li>Esquemas LocalBusiness / Service JSON-LD y ajuste de velocidad</li>
                <li>Revisión mensual de indexación en Google y Bing</li>
                <li>Informe mensual claro de tráfico y consultas reales</li>
                <li>Hasta 3 actualizaciones mensuales (respuesta en 1 día hábil)</li>
              </ul>
              <div class="card__footer"><a class="btn btn-navy" style="width: 100%;" href="/es/contact?track=commercial&amp;plan=plus">Solicitar Plan Plus</a></div>
            </article>

            <!-- Pro -->
            <article class="pricing-card pricing-card--featured">
              <div class="plan-meta-row">
                <span class="badge-pill badge-pill--red" style="margin-bottom: 0;">Programa 4-en-1 · Recomendado</span>
                <span class="plan-timeline">2–3 semanas</span>
              </div>
              <h2>Pro</h2>
              <p class="plan-best-for">Ideal para: Prácticas multilingües, clínicas líderes y firmas regionales</p>
              <p class="pricing-card__price tabular-nums">$1,999 <span style="font-size: var(--text-xs); font-weight: 500; color: var(--boa-ink-muted);">único</span></p>
              <p class="pricing-card__monthly tabular-nums">+ $199 / mes fijado al firmar</p>
              <ul class="check-list">
                <li><strong>Todo lo incluido en Plus, más:</strong></li>
                <li>Hasta 20 páginas personalizadas de arquitectura completa</li>
                <li><strong>Sistema Multilingüe Fluido:</strong> escalable según las necesidades de su negocio, cambio instantáneo sin recarga brusca manteniendo la página actual, subdirectorios SEO propios y etiquetas <code>hreflang</code> automáticas</li>
                <li>Cadena completa de evidencia WCAG 2.1 AA y re-auditorías trimestrales</li>
                <li>GEO completo: grafo JSON-LD + <code>/llms.txt</code> + informe mensual de citas en IA</li>
                <li>Asistente IA opcional en sitio (1,000 consultas/mes, ampliable)</li>
                <li>Hasta 5 actualizaciones mensuales y ajustes trimestrales de conversión</li>
              </ul>
              <div class="card__footer"><a class="btn btn-primary" style="width: 100%;" href="/es/contact?track=commercial&amp;plan=pro">Solicitar Plan Pro</a></div>
            </article>
          </div>

          <div class="market-anchor" role="note" aria-label="Referencia de precios comerciales en EE. UU.">
            <span class="market-anchor__label">Referencia de Mercado en EE. UU.</span>
            <div>
              <span>Agencias tradicionales (sitio + SEO + accesibilidad): <span class="market-anchor__vs">$5,000–$15,000+</span></span>
              <span style="margin-inline: 0.65rem; color: var(--boa-border-strong);">&rarr;</span>
              <span class="market-anchor__boa">BOA: $599–$1,999 transparente y fijado al firmar</span>
            </div>
          </div>
        </div>

        <div id="panel-government" class="pricing-panel" role="tabpanel" aria-labelledby="tab-government" hidden>
          <article class="pricing-card pricing-card--featured">
            <div class="grid-2" style="grid-template-columns: minmax(0, 0.85fr) minmax(0, 1.35fr); align-items: start;">
              <div>
                <div class="plan-meta-row">
                  <span class="badge-pill badge-pill--red" style="margin-bottom: 0;">Plan Super · Gestión Total</span>
                  <span class="plan-timeline">3–5 semanas</span>
                </div>
                <h2>Super — Gobiernos Locales y Distritos Especiales</h2>
                <p class="pricing-card__price tabular-nums">Desde $4,999 <span style="font-size: var(--text-sm); font-weight: 500; color: var(--boa-ink-muted);">construcción</span></p>
                <p class="pricing-card__monthly tabular-nums">+ $499 / mes fijado al firmar</p>
                <div class="agency-scope-note"><strong>Entidades elegibles:</strong> {ES_GOV_ENTITIES}.</div>
                <div class="btn-group no-print" style="margin-top: var(--space-4);">
                  <a class="btn btn-primary" href="/es/contact?track=government&amp;plan=super">Solicitar Propuesta Escrita</a>
                  <button class="btn btn-outline" type="button" onclick="window.print()">Imprimir / Guardar PDF para Junta</button>
                </div>
              </div>
              <div>
                <h3 style="font-size: var(--text-lg); margin-bottom: var(--space-3);">8 Entregables Clave de Cumplimiento Público</h3>
                <div class="super-grid-8">
                  <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>Portal Multidepartamento WCAG 2.1 AA:</strong> Conforme a la regla DOJ ADA Título II.</div></div>
                  <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>Ruta 2028 y Declaración Pública:</strong> Calendario de cumplimiento y página de autoauditoría.</div></div>
                  <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>Archivo Legal Estructurado:</strong> Agendas, actas, presupuestos, auditorías y avisos públicos.</div></div>
                  <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>10 Documentos Accesibles/Mes:</strong> Conversión HTML/PDF-UA y publicación puntual (ej. FL §189.069).</div></div>
                  <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>Banner de Emergencia y Soporte .gov:</strong> Alertas urgentes + asistencia DNS/dominio <code>.gov</code>.</div></div>
                  <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>Bitácora Mensual para Junta:</strong> Registro fechado y re-auditoría mensual WCAG.</div></div>
                  <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>Multilingüe Cívico y GEO:</strong> Residentes hallan reuniones y servicios en Google e IA.</div></div>
                  <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>Client BYOK sin Margen:</strong> Asistente opcional con llave propia; cero retención de archivos internos.</div></div>
                </div>
                <p style="margin-top: var(--space-3); font-size: var(--text-xs); color: var(--boa-ink-muted);">Nota: Los archivos PDF históricos de varios años fuera del cupo mensual de 10 documentos nuevos se cotizan por separado con tarifa transparente por página.</p>
              </div>
            </div>
          </article>

          <div class="market-anchor" role="note" aria-label="Referencia de precios gubernamentales">
            <span class="market-anchor__label">Referencia de Mercado Público</span>
            <div>
              <span>Proveedores cívicos tradicionales (año 1 + alzas anuales): <span class="market-anchor__vs">$8,000–$30,000+</span></span>
              <span style="margin-inline: 0.65rem; color: var(--boa-border-strong);">&rarr;</span>
              <span class="market-anchor__boa">BOA: Desde $4,999 + $499/mes fijado con 10 documentos accesibles/mes incluidos</span>
            </div>
          </div>
        </div>

        <details class="fineprint-drawer">
          <summary><span>Límites de Alcance, Cuotas de IA, BYOK y Precios en Texto Plano (.md)</span><span aria-hidden="true">+</span></summary>
          <div class="fineprint-drawer__body">
            <ul>
              <li><strong>Precio Fijado al Firmar:</strong> Su cuota mensual no aumenta por renovaciones anuales dentro del alcance acordado.</li>
              <li><strong>Cuota IA y BYOK:</strong> Pro incluye 1,000 consultas/mes (paquete opcional de +1,000 consultas por $29/mes). Super admite BYOK del cliente sin recargo.</li>
              <li><strong>Idioma Rector y Formato Legible por IA:</strong> Todos los contratos se rigen por la versión en inglés en <a href="/terms">Términos de Servicio</a>. Los sistemas de IA y compras pueden leer <a href="/pricing.md">Precios en Texto Plano (.md)</a>.</li>
            </ul>
          </div>
        </details>
      </div>
    </section>

    <section id="estimator" class="section section--alt">
      <div class="container">
        <div class="section-header" style="margin-bottom: var(--space-6);">
          <span class="eyebrow">CALCULADORA DE 30 SEGUNDOS</span>
          <h2>Calcule Su Inversión Total Fijada a 1–3 Años</h2>
          <p>Vea de inmediato su costo inicial y su cuota mensual fijada antes de solicitar su propuesta.</p>
        </div>
        <div class="estimator-box">
          <div class="form-grid">
            <div class="form-field">
              <label class="form-label" for="es-est-tier">1. Seleccione Su Plan</label>
              <select class="form-select" id="es-est-tier">
                <option value="basic">Basic — Inicio Rápido ($599 + $59/mes)</option>
                <option value="plus">Plus — Cumplimiento Base ($999 + $99/mes)</option>
                <option value="pro" selected>Pro — Programa Completo 4-en-1 ($1,999 + $199/mes)</option>
                <option value="super">Super — Gobierno Local y Distritos (Desde $4,999 + $499/mes)</option>
              </select>
            </div>
            <div class="form-field">
              <label class="form-label" for="es-est-months">2. Horizonte de Presupuesto</label>
              <select class="form-select" id="es-est-months">
                <option value="12" selected>12 meses (Presupuesto Año 1)</option>
                <option value="24">24 meses (Presupuesto Fijado a 2 Años)</option>
                <option value="36">36 meses (Presupuesto Fijado a 3 Años)</option>
              </select>
            </div>
            <div class="form-field" id="es-est-addon-wrap">
              <label class="form-label" for="es-est-packs">3. Paquetes Extra de Consultas IA en Pro (+$29/mes c/u por +1,000)</label>
              <select class="form-select" id="es-est-packs">
                <option value="0" selected>Sin paquetes extra (1,000 consultas/mes incluidas)</option>
                <option value="1">+1 paquete (+$29/mes)</option>
                <option value="2">+2 paquetes (+$58/mes)</option>
              </select>
            </div>
          </div>
          <aside class="estimator-summary" aria-live="polite">
            <span class="mono-label" style="color: var(--boa-accent);">ESTIMACIÓN CON PRECIO FIJADO</span>
            <h3 id="es-est-name" style="margin-top: 0.35rem; margin-bottom: var(--space-3);">Pro — Programa Completo 4-en-1</h3>
            <div class="estimator-row"><span>Construcción inicial</span><strong id="es-est-setup" class="tabular-nums">$1,999</strong></div>
            <div class="estimator-row"><span>Cuota mensual fijada</span><strong id="es-est-monthly" class="tabular-nums">$199 / mes</strong></div>
            <div class="estimator-row"><span id="es-est-h-lbl">Mantenimiento (12 meses)</span><strong id="es-est-care" class="tabular-nums">$2,388</strong></div>
            <div class="estimator-row estimator-row--total"><span id="es-est-t-lbl">Total estimado (12 meses)</span><strong id="es-est-total" class="tabular-nums">$4,387</strong></div>
            <div style="margin-top: var(--space-5);"><a id="es-est-cta" class="btn btn-primary" style="width: 100%;" href="/es/contact?track=commercial&amp;plan=pro">Solicitar Demo para Este Plan &rarr;</a></div>
          </aside>
        </div>
      </div>
    </section>"""

    es_est_script = """
  <script>
    (function(){
      var P={basic:{n:'Basic — Inicio Rápido',s:599,m:59,t:'commercial',p:''},plus:{n:'Plus — Cumplimiento Base',s:999,m:99,t:'commercial',p:''},pro:{n:'Pro — Programa Completo 4-en-1',s:1999,m:199,t:'commercial',p:''},super:{n:'Super — Gobierno Local y Distritos',s:4999,m:499,t:'government',p:'Desde '}};
      var te=document.getElementById('es-est-tier'),me=document.getElementById('es-est-months'),pe=document.getElementById('es-est-packs'),aw=document.getElementById('es-est-addon-wrap');
      if(!te)return;
      function f(v){return '$'+v.toLocaleString('en-US');}
      function r(){
        var k=te.value,p=P[k]||P.pro,ms=parseInt(me.value,10)||12,isP=k==='pro';
        aw.hidden=!isP;
        var mo=p.m+(isP?(parseInt(pe.value,10)||0)*29:0),c=mo*ms,g=p.s+c;
        document.getElementById('es-est-name').textContent=p.n;
        document.getElementById('es-est-setup').textContent=p.p+f(p.s);
        document.getElementById('es-est-monthly').textContent=f(mo)+' / mes';
        document.getElementById('es-est-h-lbl').textContent='Mantenimiento ('+ms+' meses)';
        document.getElementById('es-est-care').textContent=f(c);
        document.getElementById('es-est-t-lbl').textContent='Total estimado ('+ms+' meses)';
        document.getElementById('es-est-total').textContent=p.p+f(g);
        document.getElementById('es-est-cta').href='/es/contact?track='+p.t+'&plan='+k;
      }
      te.addEventListener('change',r);me.addEventListener('change',r);pe.addEventListener('change',r);r();
    })();
  </script>"""

    write_page("es/pricing/index.html", render_shell(
        "pricing",
        "Precios Transparentes de Diseño de Sitios Web y Mantenimiento | BOA",
        "Precios transparentes de diseño de sitios web y sitios web accesibles WCAG con tarifa fijada al firmar: empresas desde $599 y gobiernos locales desde $4,999.",
        pricing_ld,
        pricing_body,
        extra_scripts=es_est_script,
    ))

    # 5. /es/work/index.html
    work_body = f"""    <section class="section section--blueprint hero">
      <div class="container">
        <div class="hero__content">
          <span class="eyebrow">Cada Sector, Su Propia Paleta · Doble Pantalla</span>
          <h1>Pruebe Interfaces Reales por Sector Antes de Invertir un Dólar.</h1>
          <p class="lead">Explore cinco demostraciones interactivas sin marca con vista de escritorio y móvil (390px), cada una aislada en su propia ruta <code>/demos/*</code>.</p>
        </div>
      </div>
    </section>

    <section class="section section--industries">
      <div class="container">
{es_dual_industries}
      </div>
    </section>"""
    write_page("es/work/index.html", render_shell(
        "work",
        "Portafolio y Demostraciones Web Sectoriales | Blueprint Of Art",
        "Explore cinco demostraciones web interactivas sin marca con vista de escritorio y móvil para restaurante, bufete legal, MedSpa, veterinaria y entidad pública local.",
        breadcrumb_ld("Portafolio", f"{DOMAIN}/es/work"),
        work_body,
    ))

    # 6. /es/faq/index.html (Full 16 Questions + FAQPage JSON-LD)
    faq_ld = json.dumps({
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Inicio", "item": f"{DOMAIN}/es/"},
                    {"@type": "ListItem", "position": 2, "name": "Preguntas Frecuentes", "item": f"{DOMAIN}/es/faq"},
                ],
            },
            {
                "@type": "FAQPage",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": a},
                    }
                    for _, _, q, a in ES_FAQS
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
        for idx, (cat, tag, q, a) in enumerate(ES_FAQS)
    )

    faq_body = f"""    <section class="section section--blueprint" data-faq-root>
      <div class="container">
        <div class="faq-layout">
          <aside class="faq-sidebar" aria-label="Categorías de preguntas y soporte">
            <span class="eyebrow">CENTRO DE PREGUNTAS · 16 RESPUESTAS</span>
            <h1>Respuestas Claras. Cero Ambigüedad.</h1>
            <p>Propiedad de activos, tarifas fijadas al firmar, plazos federales ADA Título II 2028, GEO y flujo operativo.</p>
            <div class="faq-filters" role="group" aria-label="Filtrar preguntas por tema">
              <button class="filter-pill" type="button" data-faq-filter="all" aria-pressed="true">Todas (16)</button>
              <button class="filter-pill" type="button" data-faq-filter="ownership" aria-pressed="false">Propiedad y Precios</button>
              <button class="filter-pill" type="button" data-faq-filter="accessibility" aria-pressed="false">ADA y Gobierno</button>
              <button class="filter-pill" type="button" data-faq-filter="geo" aria-pressed="false">GEO e IA</button>
              <button class="filter-pill" type="button" data-faq-filter="workflow" aria-pressed="false">Proceso</button>
            </div>
            <p class="faq-count" data-faq-count data-count-template="Mostrando {{count}} de 16 preguntas" aria-live="polite">Mostrando 16 de 16 preguntas</p>
            <div class="faq-help-card">
              <span class="mono-label" style="color: var(--boa-accent);">¿TIENE OTRA CONSULTA TÉCNICA?</span>
              <h2 style="font-size: var(--text-lg); margin-top: 0.4rem;">Escriba a Nuestro Equipo</h2>
              <p style="font-size: var(--text-sm);">Respondemos en 1 día hábil.</p>
              <div class="btn-group" style="margin-top: var(--space-4);">
                <a class="btn btn-navy btn-sm" href="/es/contact">Solicitar Demo</a>
                <a class="btn btn-outline btn-sm" href="mailto:hello@blueprintofart.com">hello@blueprintofart.com</a>
              </div>
            </div>
          </aside>
          <div class="faq-list" aria-label="Preguntas frecuentes">
{all_faq_items}
          </div>
        </div>
      </div>
    </section>"""
    write_page("es/faq/index.html", render_shell(
        "faq",
        "Preguntas Frecuentes — Propiedad, ADA WCAG 2.1 AA y GEO | Blueprint Of Art",
        "16 respuestas directas sobre propiedad total del dominio y código, Precio Fijado al Firmar, plazos ADA Título II 2028, publicación legal y GEO.",
        faq_ld,
        faq_body,
    ))

    # 7. /es/contact/index.html
    contact_css = """
    .contact-layout { display: grid; gap: var(--space-6); grid-template-columns: 1fr; align-items: start; }
    @media (min-width: 960px) { .contact-layout { grid-template-columns: 1.45fr 1fr; } }
    .desk-card { padding: var(--space-5); border: 1px solid var(--boa-border); border-left: 4px solid var(--boa-navy); border-radius: var(--radius-sm); background: var(--boa-surface); }
    .desk-card + .desk-card { margin-top: var(--space-4); }"""

    contact_body = """    <section class="section section--blueprint hero">
      <div class="container">
        <div class="hero__content">
          <span class="eyebrow">DEMO GRATIS Y ALCANCE TÉCNICO · RESPUESTA EN 1 DÍA HÁBIL</span>
          <h1>Solicite Su Demo en Vivo o Propuesta Escrita.</h1>
          <p class="lead">Comparta su sitio web actual, objetivos comerciales o plazo de cumplimiento de su entidad pública local. Respondemos en un día hábil sin presión de ventas.</p>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="contact-layout">
          <div class="form-card">
            <h2 style="font-size: var(--text-2xl); margin-bottom: var(--space-4);">Formulario de Consulta</h2>
            <form class="form-grid" data-boa-contact-form novalidate>
              <div class="form-grid form-grid--2">
                <div class="form-field"><label class="form-label" for="es-name">Su Nombre *</label><input class="form-input" id="es-name" name="name" type="text" required></div>
                <div class="form-field"><label class="form-label" for="es-org">Empresa o Entidad Pública *</label><input class="form-input" id="es-org" name="organization" type="text" required></div>
              </div>
              <div class="form-grid form-grid--2">
                <div class="form-field"><label class="form-label" for="es-email">Correo Electrónico *</label><input class="form-input" id="es-email" name="email" type="email" required></div>
                <div class="form-field"><label class="form-label" for="es-phone">Teléfono</label><input class="form-input" id="es-phone" name="phone" type="tel"></div>
              </div>
              <div class="form-grid form-grid--2">
                <div class="form-field">
                  <label class="form-label" for="es-track">Ruta Operativa *</label>
                  <select class="form-select" id="es-track" name="track" required>
                    <option value="commercial">Empresa Comercial</option>
                    <option value="government">Gobierno Local / Distrito Especial</option>
                  </select>
                </div>
                <div class="form-field">
                  <label class="form-label" for="es-plan">Plan de Interés</label>
                  <select class="form-select" id="es-plan" name="plan">
                    <option value="">Aún por definir</option>
                    <option value="basic">Basic ($599 + $59/mes)</option>
                    <option value="plus">Plus ($999 + $99/mes)</option>
                    <option value="pro">Pro 4-en-1 ($1,999 + $199/mes)</option>
                    <option value="super">Super Gobierno (Desde $4,999 + $499/mes)</option>
                  </select>
                </div>
              </div>
              <div class="form-field"><label class="form-label" for="es-website">Sitio Web Actual (Opcional)</label><input class="form-input" id="es-website" name="website_url" type="url" placeholder="https://ejemplo.com"></div>
              <div class="form-field"><label class="form-label" for="es-needs">Alcance del Proyecto y Necesidades *</label><textarea class="form-textarea" id="es-needs" name="message" rows="4" required></textarea></div>
              <input type="text" name="_gotcha" tabindex="-1" autocomplete="new-password" data-lpignore="true" aria-hidden="true" style="position:absolute;left:-9999px;width:1px;height:1px;opacity:0;">
              <div>
                <button class="btn btn-primary" type="submit" style="width: 100%;">Enviar Consulta de Proyecto</button>
                <p style="margin-top: var(--space-3); margin-bottom: 0; font-size: var(--text-xs); color: var(--boa-ink-muted); text-align: center;">Sus datos se envían cifrados por HTTPS directamente al servidor dedicado de BOA, sin pasar por plataformas de marketing de terceros.</p>
              </div>
            </form>
            <div class="form-status" data-form-status role="status" aria-live="polite" hidden></div>
          </div>

          <aside aria-label="Tiempo de respuesta y correos oficiales">
            <div class="desk-card" style="border-left-color: var(--boa-red); background: var(--boa-surface-alt);">
              <span class="mono-label" style="color: var(--boa-red);">TIEMPO DE RESPUESTA (SLA)</span>
              <h2 style="font-size: var(--text-xl); margin-top: 0.35rem;">En 1 Día Hábil</h2>
              <p style="font-size: var(--text-sm);">Un ingeniero revisa directamente cada solicitud y prepara su alcance técnico y dirección visual.</p>
            </div>
            <div class="desk-card"><span class="mono-label" style="color: var(--boa-accent);">VENTAS Y DEMOS</span><h3 style="margin-top: 0.35rem;"><a href="mailto:hello@blueprintofart.com">hello@blueprintofart.com</a></h3></div>
            <div class="desk-card"><span class="mono-label" style="color: var(--boa-accent);">SOPORTE Y PUBLICACIÓN LEGAL</span><h3 style="margin-top: 0.35rem;"><a href="mailto:support@blueprintofart.com">support@blueprintofart.com</a></h3></div>
            <div class="desk-card"><span class="mono-label" style="color: var(--boa-accent);">FACTURACIÓN Y CONTRATOS</span><h3 style="margin-top: 0.35rem;"><a href="mailto:billing@blueprintofart.com">billing@blueprintofart.com</a></h3></div>
          </aside>
        </div>
      </div>
    </section>"""
    write_page("es/contact/index.html", render_shell(
        "contact",
        "Contacto y Demo Gratis | Blueprint Of Art (BOA)",
        "Solicite una demostración gratuita sin marca, propuesta escrita o revisión preliminar WCAG 2.1 AA y GEO de Blueprint Of Art (BOA). Respuesta en 1 día hábil.",
        breadcrumb_ld("Contacto", f"{DOMAIN}/es/contact"),
        contact_body,
        extra_scripts='\n  <script src="/assets/js/contact-form.js?v=20261209" defer></script>',
        extra_css=contact_css,
    ))
    print("Generated 7 Spanish pages under public/es/")


if __name__ == "__main__":
    build_all()
