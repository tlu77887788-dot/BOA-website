#!/usr/bin/env python3
"""Generate 7 natural Spanish static HTML mirror pages under public/es/."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"
DOMAIN = "https://blueprintofart.com"

ES_GOV_ENTITIES = (
    "Distritos Especiales en EE. UU. (agua, bomberos, parques y servicios comunitarios), "
    "municipios, departamentos de policía municipal, tribunales municipales y demás entidades públicas locales"
)

ES_FAQS = [
    ("ownership", "Propiedad y Precios", "¿Realmente conservo la propiedad total de mi dominio, código fuente y contenido?",
     "Sí. Su dominio siempre permanece en su propia cuenta de registrador y el sitio se entrega en HTML, CSS y JavaScript estándar sin plataformas propietarias cerradas. Si algún día decide trabajar con otro equipo, le entregamos todo el paquete de código y archivos sin cargos de salida."),
    ("ownership", "Propiedad y Precios", "¿Qué cubre exactamente el Precio Fijado al Firmar?",
     "Significa que su tarifa mensual acordada dentro del alcance contratado no sube por renovaciones anuales ni inflación. Mientras el plan siga activo, el importe mensual permanece igual, lo que facilita planificar presupuestos tanto en empresas privadas como en juntas públicas."),
    ("ownership", "Propiedad y Precios", "¿Dónde se aloja mi sitio y cómo se mantiene rápido y seguro?",
     "Desplegamos cada sitio en la red global de Cloudflare Pages con arquitectura estática. Al eliminar bases de datos expuestas y decenas de plugins frágiles, las páginas abren de inmediato con SSL automático y requieren mucha menos intervención de emergencia."),
    ("ownership", "Propiedad y Precios", "¿Existen cargos ocultos por funciones de IA o archivos PDF antiguos?",
     "No. Cada límite queda escrito antes de comenzar. En el plan Pro, el asistente opcional incluye 1,000 consultas al mes (ampliable por $29/mes por cada 1,000 consultas adicionales). En el plan Super admitimos clave propia del cliente (BYOK) sin recargo, y los archivos PDF históricos de varios años fuera del cupo mensual de 10 documentos nuevos se cotizan por separado con tarifa clara por página."),
    ("accessibility", "ADA y Gobierno", "¿Basta con instalar un widget superpuesto de accesibilidad para cumplir con la ADA?",
     "No por sí solo. Bajo la Subparte H de la norma ADA Título II del Departamento de Justicia (DOJ), el contenido subyacente —estructura HTML, navegación por teclado, formularios y PDF públicos— debe cumplir con WCAG 2.1 AA, y las barras superpuestas no otorgan puerto seguro legal. Además, en abril de 2025 la FTC impuso una orden final de $1 millón contra accessiBe (Expediente C-4817) por afirmaciones engañosas de cumplimiento automático. En BOA corregimos el código fuente directamente y documentamos cada revisión."),
    ("accessibility", "ADA y Gobierno", "¿Cuáles son las fechas límite vigentes de ADA Título II (WCAG 2.1 AA) para gobiernos locales y distritos especiales?",
     "Conforme a la Regla Final Provisional del DOJ publicada el 20 de abril de 2026 (Federal Register 2026-07663): todos los distritos especiales independientes (sin importar su población) y las entidades públicas locales con menos de 50,000 habitantes según el censo tienen fecha límite del 26 de abril de 2028. Las entidades estatales o locales con 50,000 habitantes o más —y sus departamentos integrantes como policía municipal o tribunales municipales— tienen fecha límite del 26 de abril de 2027. La norma contempla excepciones específicas para ciertos archivos históricos y contenido de terceros; esta información es de referencia técnica y no constituye asesoría legal."),
    ("accessibility", "ADA y Gobierno", "¿Cómo funciona la publicación gestionada de agendas, actas y presupuestos?",
     "Su personal envía el archivo aprobado a support@blueprintofart.com. Nosotros lo preparamos en HTML accesible o PDF/UA etiquetado, lo publicamos antes del plazo estatal correspondiente (por ejemplo, Florida §189.069 exige publicar agendas de distritos especiales al menos 7 días antes de cada reunión y conservarlas 1 año; en California, la Ley Brown suele exigir 72 horas para sesiones ordinarias) y enviamos un registro mensual fechado."),
    ("accessibility", "ADA y Gobierno", "¿BOA valida el contenido legal de los documentos públicos?",
     "No. La exactitud legal y aprobación formal de cada registro siempre corresponde a la entidad pública. BOA responde por reproducir fielmente el documento aprobado, aplicar formato accesible WCAG 2.1 AA, publicar a tiempo y mantener el registro mensual."),
    ("geo", "SEO y Búsqueda IA", "¿En qué se diferencia GEO del SEO tradicional y hacen ambos?",
     "El SEO ayuda a que su sitio aparezca con claridad en los resultados de Google y Bing; GEO estructura sus páginas para que motores de respuesta como ChatGPT, Perplexity, Gemini y Google AI Overviews citen con precisión sus servicios, horarios, tarifas o fechas de juntas. En BOA construimos ambas bases juntas desde el primer día."),
    ("geo", "SEO y Búsqueda IA", "¿Qué trabajo técnico real hacen para que Google y los motores de IA lean bien el sitio?",
     "Nos centramos en cuatro piezas verificables: datos estructurados Schema.org JSON-LD válidos (Organization, Service, OfferCatalog y FAQPage), archivos legibles por máquina /llms.txt y /pricing.md, contenido clave en HTML claro (nunca atrapado en imágenes borrosas) y URLs canónicas limpias sin redirecciones innecesarias."),
    ("geo", "SEO y Búsqueda IA", "¿Cómo funciona el soporte multilingüe del plan Pro?",
     "Si atiende audiencias en inglés, español, chino u otros idiomas, creamos subdirectorios independientes con etiquetas hreflang recíprocas. Al cambiar de idioma, la persona sigue en la misma página en lugar de volver al inicio, y cada versión cuenta con redacción natural."),
    ("geo", "SEO y Búsqueda IA", "¿Puede BOA garantizar el puesto número 1 en Google o en respuestas de IA?",
     "Ningún equipo honesto puede garantizar algoritmos propiedad de terceros. Lo que sí garantizamos es una ejecución técnica impecable: código estático rápido y accesible, arquitectura sin errores 404 ocultos, JSON-LD limpio y reportes mensuales transparentes."),
    ("workflow", "Equipo y Proceso", "¿Cómo trabaja su equipo con los clientes? ¿Podemos ver ejemplos antes de decidir?",
     "En BOA usted trata directamente con los ingenieros senior que diseñan y programan su sitio, sin vendedores intermediarios ni subcontratación opaca. Somos exigentes con el detalle técnico y muy pacientes en la colaboración: escuchamos cada ajuste de diseño o texto hasta que quede a su gusto. Puede revisar hoy nuestras demos conceptuales internacionales o solicitar una demostración adaptada sin costo."),
    ("workflow", "Equipo y Proceso", "¿Cuánto tarda diseñar y lanzar un sitio nuevo?",
     "Una vez recibidos sus materiales, Basic suele estar listo en 5 a 7 días hábiles, Plus en 1 a 2 semanas y Pro en 2 a 3 semanas. Los portales gubernamentales Super multidepartamento suelen tomar de 3 a 5 semanas según las rondas de revisión de la junta."),
    ("workflow", "Equipo y Proceso", "¿Cómo funcionan las actualizaciones mensuales tras el lanzamiento?",
     "Los planes comerciales incluyen actualizaciones rutinarias cada mes (1 en Basic, hasta 3 en Plus y hasta 5 en Pro): basta con enviar sus cambios a support@blueprintofart.com y un ingeniero responde en 1 día hábil. El plan gubernamental Super cubre hasta 10 documentos públicos nuevos accesibles al mes."),
    ("workflow", "Equipo y Proceso", "¿Cómo empiezo o solicito una revisión gratuita de mi sitio actual?",
     "Envíe su dominio y objetivos desde nuestra página de Contacto, escriba a hello@blueprintofart.com o abra el asistente en la esquina inferior derecha y elija «Hablar con Humano». Un ingeniero revisará su caso y responderá con paciencia en 1 día hábil."),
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
            "government": "Gobierno y Cumplimiento ADA",
            "services": "Servicios y Estándares",
            "pricing": "Planes y Precios",
            "work": "Demos Conceptuales",
            "faq": "Preguntas Frecuentes",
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
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap" media="print" onload="this.media='all'">
  <noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap"></noscript>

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
        <img class="site-brand__logo" src="/assets/boa-wordmark.svg" alt="Blueprint Of Art (BOA)" width="264" height="56">
      </a>

      <nav class="site-nav" aria-label="Navegación principal">
        <div class="nav-dropdown">
          <button class="nav-dropdown__trigger" type="button" aria-expanded="false">
            <span>Servicios</span>
            <svg class="nav-chevron" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="m4 6 4 4 4-4"/></svg>
          </button>
          <div class="nav-dropdown__menu" role="menu">
            <a class="nav-dropdown__item" href="/es/services/" role="menuitem"><span class="nav-dropdown__title">Sitios Comerciales</span><span class="nav-dropdown__desc">Arquitectura estática rápida y cuidado mensual</span></a>
            <a class="nav-dropdown__item" href="/es/services/" role="menuitem"><span class="nav-dropdown__title">WCAG 2.1 AA en Código</span><span class="nav-dropdown__desc">Accesibilidad real en origen, sin widgets parche</span></a>
            <a class="nav-dropdown__item" href="/es/services/" role="menuitem"><span class="nav-dropdown__title">SEO y Búsqueda IA (GEO)</span><span class="nav-dropdown__desc">Datos JSON-LD y /llms.txt legibles por IA</span></a>
            <a class="nav-dropdown__item" href="/es/services/" role="menuitem"><span class="nav-dropdown__title">Informes Mensuales</span><span class="nav-dropdown__desc">Seguimiento claro de visitas y consultas</span></a>
          </div>
        </div>

        <a class="site-nav__link" href="/es/work/"{work_curr}>Demos</a>
        <a class="site-nav__link" href="/es/government/"{gov_curr}>Gobierno</a>
        <a class="site-nav__link" href="/es/pricing/"{pri_curr}>Precios</a>

        <div class="nav-dropdown">
          <button class="nav-dropdown__trigger" type="button" aria-expanded="false">
            <span>Nosotros</span>
            <svg class="nav-chevron" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="m4 6 4 4 4-4"/></svg>
          </button>
          <div class="nav-dropdown__menu" role="menu">
            <a class="nav-dropdown__item" href="/es/faq/" role="menuitem"><span class="nav-dropdown__title">Preguntas Frecuentes (16)</span><span class="nav-dropdown__desc">Propiedad, plazos ADA y proceso</span></a>
            <a class="nav-dropdown__item" href="/about/" role="menuitem"><span class="nav-dropdown__title">Acerca de BOA (EN)</span><span class="nav-dropdown__desc">Nuestro equipo de ingeniería y filosofía</span></a>
            <a class="nav-dropdown__item" href="/insights/" role="menuitem"><span class="nav-dropdown__title">Guías y Notas (EN)</span><span class="nav-dropdown__desc">ADA Título II y búsqueda práctica</span></a>
            <a class="nav-dropdown__item" href="/accessibility/" role="menuitem"><span class="nav-dropdown__title">Registro Público WCAG (EN)</span><span class="nav-dropdown__desc">Auditoría abierta de este sitio</span></a>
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
        <a class="btn btn-primary btn-sm" href="/es/contact/"{cta_curr}>Solicitar Demo</a>
      </div>

      <button class="nav-toggle" type="button" data-nav-toggle aria-expanded="false" aria-controls="mobile-nav-drawer">
        <span>Menú</span>
      </button>
    </div>

    <div id="mobile-nav-drawer" class="mobile-nav" data-mobile-nav hidden>
      <div class="container">
        <nav aria-label="Navegación móvil">
          <ul class="mobile-nav__list">
            <li><a class="mobile-nav__link" href="/es/services/">Servicios</a></li>
            <li><a class="mobile-nav__link" href="/es/work/"{work_curr}>Demos Conceptuales</a></li>
            <li><a class="mobile-nav__link" href="/es/government/"{gov_curr}>Gobierno</a></li>
            <li><a class="mobile-nav__link" href="/es/pricing/"{pri_curr}>Precios</a></li>
            <li><a class="mobile-nav__link" href="/es/faq/">Preguntas Frecuentes</a></li>
            <li><a class="mobile-nav__link" href="/about/">Acerca de BOA (EN)</a></li>
            <li><a class="mobile-nav__link" href="/accessibility/">Registro Público WCAG (EN)</a></li>
          </ul>
        </nav>
        <div class="mobile-nav__footer">
          <div class="lang-switch" role="navigation" aria-label="Selector de idioma móvil">
            <a class="lang-switch__link" href="{en_path}" hreflang="en" data-locale="en">EN</a>
            <a class="lang-switch__link" href="{es_path}" hreflang="es" data-locale="es" aria-current="page">ES</a>
            <a class="lang-switch__link" href="{zh_path}" hreflang="zh-Hans" data-locale="zh">中文</a>
          </div>
          <a class="btn btn-primary btn-sm" href="/es/contact/"{cta_curr}>Solicitar Demo</a>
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
            <img src="/assets/boa-wordmark-light.svg" alt="Blueprint Of Art (BOA)" width="232" height="49">
          </a>
          <p style="font-size: var(--text-sm); color: #DCE6F2; max-width: 34ch;">Estudio de ingeniería web, accesibilidad WCAG 2.1 AA a nivel de código, SEO/GEO y publicación legal para empresas y entidades locales en EE. UU.</p>
          <ul class="site-footer__list" style="margin-top: var(--space-4);">
            <li><a href="mailto:hello@blueprintofart.com">Consultas y Demos: hello@blueprintofart.com</a></li>
            <li><a href="mailto:support@blueprintofart.com">Soporte y Publicación: support@blueprintofart.com</a></li>
            <li><a href="mailto:billing@blueprintofart.com">Facturación y Contratos: billing@blueprintofart.com</a></li>
          </ul>
        </div>

        <div>
          <h2 class="site-footer__heading">Páginas Principales</h2>
          <ul class="site-footer__list">
            <li><a href="/es/services/">Servicios y Estándares</a></li>
            <li><a href="/es/pricing/">Planes y Calculadora</a></li>
            <li><a href="/es/work/">Demos Conceptuales</a></li>
            <li><a href="/es/faq/">Preguntas Frecuentes (16)</a></li>
            <li><a href="/es/contact/">Contacto y Demo Gratis</a></li>
            <li><a href="/about/">Acerca de BOA (EN)</a></li>
          </ul>
        </div>

        <div>
          <h2 class="site-footer__heading">Gobierno e Índice</h2>
          <ul class="site-footer__list">
            <li><a href="/es/government/">Gobiernos Locales y ADA Título II</a></li>
            <li><a href="/es/government/#gov-pricing">Plan Super Publicación Legal</a></li>
            <li><a href="/accessibility/">Registro Público WCAG (EN)</a></li>
            <li><a href="/llms.txt">Índice IA (/llms.txt)</a></li>
            <li><a href="/pricing.md">Precios en Texto Plano (.md)</a></li>
          </ul>
        </div>

        <div>
          <h2 class="site-footer__heading">Legal e Idiomas</h2>
          <ul class="site-footer__list">
            <li><a href="/privacy/">Política de Privacidad (EN)</a></li>
            <li><a href="/terms/">Términos de Servicio (rige inglés)</a></li>
            <li><a href="{en_path}" hreflang="en">English (US)</a></li>
            <li><a href="{es_path}" hreflang="es">Español</a></li>
            <li><a href="{zh_path}" hreflang="zh-Hans">简体中文</a></li>
          </ul>
        </div>
      </div>

      <div class="site-footer__bottom">
        <span>&copy; 2026 Blueprint Of Art (BOA). Todos los derechos reservados · Propiedad total del cliente.</span>
        <div class="a11y-tools" role="group" aria-label="Controles de lectura accesible">
          <button class="a11y-btn" type="button" data-a11y-toggle="text-lg" aria-pressed="false">Texto +</button>
          <button class="a11y-btn" type="button" data-a11y-toggle="high-contrast" aria-pressed="false">Alto Contraste</button>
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
            {"@type": "ListItem", "position": 1, "name": "Inicio", "item": f"{DOMAIN}/es/"},
            {"@type": "ListItem", "position": 2, "name": name, "item": url},
        ],
    }, ensure_ascii=False, indent=2)


def write_page(rel: str, html: str) -> None:
    p = PUBLIC / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(html, encoding="utf-8")


def build_all() -> None:
    # 4 Featured Non-U.S. Fictional Concept Demos + U.S. Civic Portal Flagship
    es_dual_industries = f"""        <div class="industry-grid-2x2">
          <!-- 1. Kioto, Japón · Tostadero y Cocina (Concepto ficticio) -->
          <article class="industry-card">
            <div class="dual-stage dual-theme--restaurant" aria-hidden="true">
              <div class="dual-desktop">
                <div class="dual-bar" style="background: #140F0D; color: #FBF5EE; border-bottom: 1px solid rgba(251,245,238,0.12);">
                  <span style="font-family: var(--font-serif-editorial); letter-spacing: 0.04em;">KAMO ROASTERS · KIOTO</span>
                  <span style="background: #B8421B; color: #FFFFFF; padding: 3px 8px; border-radius: 5px; font-size: 0.65rem;">Reservar Barra</span>
                </div>
                <div class="dual-content">
                  <div style="font-size: 0.64rem; letter-spacing: 0.08em; color: #F5B841; font-weight: 700; text-transform: uppercase;">Concepto Internacional · Japón</div>
                  <div style="font-family: var(--font-serif-editorial); font-size: 1.04rem; line-height: 1.25; color: #FBF5EE;">Café de Pequeño Lote, Cocina al Carbón y Cerámica.</div>
                  <div style="padding: 0.5rem 0.65rem; border-radius: 7px; background: rgba(251,245,238,0.07); font-size: 0.72rem; display: flex; flex-direction: column; gap: 4px;">
                    <div style="display: flex; justify-content: space-between;"><span>Dorada al Carbón con Yuzu (GF)</span><strong>&yen;2,800</strong></div>
                    <div style="display: flex; justify-content: space-between;"><span>Soba de Hongos de Kioto (V)</span><strong>&yen;1,950</strong></div>
                  </div>
                </div>
              </div>
              <div class="dual-phone">
                <div class="dual-phone__notch"><span></span></div>
                <div class="dual-phone__body">
                  <strong style="display: block; font-family: var(--font-serif-editorial); font-size: 0.68rem;">Carta de Kioto</strong>
                  <span style="color: #D6C9BE;">Alérgenos en HTML<br>Lectura cómoda móvil</span>
                  <span class="dual-phone__btn" style="background: #B8421B; color: #FFFFFF;">Reservar &rarr;</span>
                </div>
              </div>
            </div>
            <div class="industry-card__meta">
              <h3>Kioto, Japón · Tostadero y Cocina (Concepto)</h3>
              <p class="industry-card__impact">Sustituye los menús PDF difíciles de ampliar por cartas HTML claras con alérgenos visibles y reserva directa desde el teléfono.</p>
              <div class="card__footer" style="padding-top: 0;"><a class="inline-link" style="color: #B8421B;" href="/demos/restaurant/">Abrir Demo de Kioto &#8599;</a></div>
            </div>
          </article>

          <!-- 2. Londres, Reino Unido · Despacho Mercantil (Concepto ficticio) -->
          <article class="industry-card">
            <div class="dual-stage dual-theme--law" aria-hidden="true">
              <div class="dual-desktop">
                <div class="dual-bar" style="background: #111C2D; color: #FFFFFF; border-bottom: 2px solid #8A6B38;">
                  <span style="letter-spacing: 0.04em;">ALDER &amp; FINCH · LONDRES</span>
                  <span style="color: #CBD5E1; font-size: 0.64rem;">Derecho Mercantil</span>
                </div>
                <div class="dual-content">
                  <div style="font-family: var(--font-serif-legal); font-size: 0.96rem; line-height: 1.3; color: #111C2D;">Áreas Legales Claras y Evaluación Confidencial.</div>
                  <div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 5px; font-size: 0.65rem; font-weight: 700;">
                    <div style="padding: 6px; background: #F2F4F8; border-left: 2.5px solid #8A6B38;">Fusiones</div>
                    <div style="padding: 6px; background: #F2F4F8; border-left: 2.5px solid #8A6B38;">Arbitraje</div>
                    <div style="padding: 6px; background: #F2F4F8; border-left: 2.5px solid #8A6B38;">Inmuebles</div>
                  </div>
                  <div style="font-size: 0.7rem; color: #475569;">Concepto Internacional · Reino Unido · Atención Multilingüe</div>
                </div>
              </div>
              <div class="dual-phone">
                <div class="dual-phone__notch"><span></span></div>
                <div class="dual-phone__body">
                  <strong style="display: block; color: #111C2D;">Áreas de Práctica</strong>
                  <span style="color: #475569;">Credenciales claras<br>Revisión de conflicto</span>
                  <span class="dual-phone__btn" style="background: #111C2D; color: #FFFFFF; border-left: 3px solid #8A6B38;">Consulta &rarr;</span>
                </div>
              </div>
            </div>
            <div class="industry-card__meta">
              <h3>Londres, Reino Unido · Despacho Legal (Concepto)</h3>
              <p class="industry-card__impact">Ayuda a cada cliente potencial a identificar la práctica adecuada, revisar experiencia de socios y enviar una consulta ordenada sin rodeos.</p>
              <div class="card__footer" style="padding-top: 0;"><a class="inline-link" style="color: #111C2D;" href="/demos/law-firm/">Abrir Demo de Londres &#8599;</a></div>
            </div>
          </article>

          <!-- 3. Singapur · Clínica Dermatológica y Estética (Concepto ficticio) -->
          <article class="industry-card">
            <div class="dual-stage dual-theme--medspa" aria-hidden="true">
              <div class="dual-desktop">
                <div class="dual-bar" style="background: #FAF7F2; color: #382C26; border-bottom: 1px solid #D7CBB8;">
                  <span style="letter-spacing: 0.1em; font-size: 0.63rem;">ORCHARD LUMINA · SINGAPUR</span>
                  <span style="background: #382C26; color: #FAF7F2; padding: 3px 8px; border-radius: 4px; font-size: 0.63rem;">Consulta Privada</span>
                </div>
                <div class="dual-content">
                  <div style="font-family: var(--font-serif-editorial); font-size: 1.02rem; line-height: 1.28; color: #382C26;">Dermatología Dirigida por Médicos. Tarifas Claras.</div>
                  <div style="padding: 0.5rem 0.65rem; background: #FFFFFF; border: 1px solid #DFD4C4; font-size: 0.72rem; display: flex; flex-direction: column; gap: 4px;">
                    <div style="display: flex; justify-content: space-between;"><span>Láser Fraccionado · 24–48h</span><strong>Desde S$580</strong></div>
                    <div style="display: flex; justify-content: space-between;"><span>Evaluación Clínica Cutánea</span><strong>S$160</strong></div>
                  </div>
                </div>
              </div>
              <div class="dual-phone">
                <div class="dual-phone__notch"><span></span></div>
                <div class="dual-phone__body">
                  <strong style="display: block; font-family: var(--font-serif-editorial); color: #382C26;">Tarifas Claras</strong>
                  <span style="color: #6B5B51;">Sin ventanas intrusivas<br>Guía de recuperación</span>
                  <span class="dual-phone__btn" style="background: #382C26; color: #FAF7F2;">Reservar Cita</span>
                </div>
              </div>
            </div>
            <div class="industry-card__meta">
              <h3>Singapur · Clínica de Piel y Estética (Concepto)</h3>
              <p class="industry-card__impact">Transmite serenidad clínica con tarifas en dólares de Singapur y tiempos reales de recuperación, sin ventanas de descuento agresivas.</p>
              <div class="card__footer" style="padding-top: 0;"><a class="inline-link" style="color: #5C4B42;" href="/demos/medspa/">Abrir Demo de Singapur &#8599;</a></div>
            </div>
          </article>

          <!-- 4. Zúrich, Suiza · Estudio de Arquitectura (Concepto ficticio) -->
          <article class="industry-card">
            <div class="dual-stage dual-theme--swiss" aria-hidden="true">
              <div class="dual-desktop">
                <div class="dual-bar" style="background: #FFFFFF; color: #141413; border-top: 3px solid #B84216; border-bottom: 1px solid #DFDDD6;">
                  <span style="letter-spacing: 0.08em;">VOGEL &amp; PARTNER · ZÚRICH</span>
                  <span style="font-size: 0.64rem; color: #4A4945;">Arquitectura</span>
                </div>
                <div class="dual-content">
                  <div style="font-family: var(--font-display); font-weight: 800; font-size: 0.96rem; line-height: 1.26; color: #141413;">Arquitectura Pública en Madera y Retícula Suiza.</div>
                  <div style="padding: 0.5rem 0.65rem; background: #F6F5F1; border: 1px solid #DFDDD6; font-size: 0.7rem; display: flex; flex-direction: column; gap: 4px;">
                    <div style="display: flex; justify-content: space-between;"><span>Pabellón de Lectura Limmat</span><strong>2,450 m&sup2;</strong></div>
                    <div style="display: flex; justify-content: space-between;"><span>Invernadero de Basilea</span><strong>1,820 m&sup2;</strong></div>
                  </div>
                </div>
              </div>
              <div class="dual-phone">
                <div class="dual-phone__notch"><span></span></div>
                <div class="dual-phone__body">
                  <strong style="display: block; color: #141413;">Archivo Zúrich</strong>
                  <span style="color: #4A4945;">Retícula editorial<br>Brief DE / EN / FR</span>
                  <span class="dual-phone__btn" style="background: #141413; color: #FFFFFF;">Encargo &rarr;</span>
                </div>
              </div>
            </div>
            <div class="industry-card__meta">
              <h3>Zúrich, Suiza · Estudio de Arquitectura (Concepto)</h3>
              <p class="industry-card__impact">Muestra disciplina tipográfica y archivo de obra limpio; en nuestra página de Demos también puede probar el <a href="/demos/vet-clinic/" style="color: var(--boa-accent); font-weight: 600;">concepto veterinario de Toronto</a>.</p>
              <div class="card__footer" style="padding-top: 0;"><a class="inline-link" style="color: #141413;" href="/demos/architecture/">Abrir Demo de Zúrich &#8599;</a></div>
            </div>
          </article>
        </div>

        <!-- 5. Portal Cívico de EE. UU. -->
        <article class="industry-flagship">
          <div class="dual-stage dual-theme--civic" aria-hidden="true">
            <div class="dual-desktop">
              <div class="dual-bar" style="background: #091D34; color: #FFFFFF;">
                <span>PORTAL CÍVICO OAK CREEK (CONCEPTO EE. UU.)</span>
                <span style="background: #ECFDF5; color: #065F46; padding: 2px 7px; border-radius: 999px; font-size: 0.62rem;">&#10003; WCAG 2.1 AA</span>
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
                  <strong style="color: #065F46;">Accesible &#10003;</strong>
                </div>
                <div style="padding: 7px 9px; border-radius: 6px; background: #FEF2F2; border-left: 3px solid #B84216; font-size: 0.67rem; color: #7C2D12;">
                  <strong>Banner de Emergencia:</strong> Avisos de agua, clima, policía y cortes viales en todo el sitio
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
            <span class="eyebrow" style="align-self: flex-start;">Sector Público Local en EE. UU.</span>
            <h3 style="font-size: var(--text-2xl);">Portal de Cumplimiento para Distritos Especiales y Gobiernos Locales</h3>
            <p style="font-size: var(--text-sm); margin-bottom: var(--space-3);"><strong>Alcance elegible:</strong> {ES_GOV_ENTITIES}.</p>
            <p>Alineado con la <strong>Regla Final Provisional del DOJ del 20 de abril de 2026</strong>: fecha límite del <strong>26 de abril de 2028</strong> para todos los distritos especiales y gobiernos locales menores de 50,000 habitantes, y del <strong>26 de abril de 2027</strong> para jurisdicciones de 50,000+ habitantes y sus departamentos.</p>
            <div class="btn-group" style="margin-top: var(--space-4);">
              <a class="btn btn-navy" href="/es/government/">Ver Plan para Gobierno &rarr;</a>
              <a class="btn btn-outline" href="/es/work/">Explorar las 6 Demos &#8599;</a>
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
                "url": f"{DOMAIN}/",
                "logo": {"@type": "ImageObject", "url": f"{DOMAIN}/assets/boa-logo.jpg"},
                "email": "hello@blueprintofart.com",
                "description": "Diseño de sitios web a medida, accesibilidad WCAG 2.1 AA en código fuente, optimización para Google y búsqueda IA (GEO) y publicación legal gestionada para empresas y gobiernos locales en EE. UU.",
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
                "@id": f"{DOMAIN}/es/#website",
                "url": f"{DOMAIN}/es/",
                "name": "Blueprint Of Art (BOA) — Sitios Web Rápidos, Accesibles WCAG 2.1 AA y GEO",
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
            <span class="eyebrow">Ingeniería Web · WCAG 2.1 AA · SEO y GEO</span>
            <h1>Sitios Web Rápidos, Accesibles y Hechos Para <span class="text-highlight--warm">Generar Clientes.</span></h1>
            <p class="lead">Ya sea un sitio nuevo, un rediseño, la reconstrucción de una web desactualizada o una migración de WordPress, nuestro equipo senior crea páginas rápidas y accesibles en código fuente (WCAG 2.1 AA y ADA). Vea una demo a medida antes de firmar o pagar.</p>
            <div class="btn-group hero__actions">
              <a class="btn btn-primary" href="/es/contact/">Solicitar Demo Gratis</a>
              <a class="btn btn-outline" href="/es/pricing/#estimator">Calcular Presupuesto</a>
            </div>
          </div>

          <div class="conv-showcase" data-hero-showcase aria-label="Resumen de ingeniería y conversión BOA">
            <div class="conv-browser">
              <div class="conv-browser__top">
                <div class="conv-browser__dots" aria-hidden="true">
                  <span style="background: #E2866C;"></span><span style="background: #F5B841;"></span><span style="background: #0B635A;"></span>
                </div>
                <div class="conv-pills" role="tablist" aria-label="Cambiar vista técnica">
                  <button id="es-ef-t1" class="conv-pill" type="button" role="tab" aria-selected="true" aria-controls="es-ef-p1" tabindex="0">Velocidad</button>
                  <button id="es-ef-t2" class="conv-pill" type="button" role="tab" aria-selected="false" aria-controls="es-ef-p2" tabindex="-1">Conversión</button>
                  <button id="es-ef-t3" class="conv-pill" type="button" role="tab" aria-selected="false" aria-controls="es-ef-p3" tabindex="-1">WCAG + GEO</button>
                </div>
              </div>

              <div id="es-ef-p1" class="conv-pane" role="tabpanel" aria-labelledby="es-ef-t1">
                <div class="eff-panel">
                  <div class="eff-panel__head"><span class="eff-badge">Cloudflare Static Edge</span><span style="font-size: 0.74rem; font-weight: 700; color: var(--boa-ink-muted);">Sin Plugins Pesados</span></div>
                  <p style="margin: 0; font-size: 0.94rem; font-weight: 700; color: var(--boa-navy);">Por qué una arquitectura estática abre en una fracción de segundo</p>
                  <div class="eff-bars">
                    <div class="eff-bar-row"><div class="eff-bar-label"><span>Sitio Estático BOA</span><span style="color: #0B635A;">~0.4s Carga Inicial</span></div><div class="eff-bar-track"><div class="eff-bar-fill" style="width: 15%; background: linear-gradient(90deg, #0B635A, #148578);"></div></div></div>
                    <div class="eff-bar-row"><div class="eff-bar-label"><span>Sitio Pesado con 20+ Plugins</span><span style="color: #B84216;">3.5s+ Espera</span></div><div class="eff-bar-track"><div class="eff-bar-fill" style="width: 85%; background: #CBD5E1;"></div></div></div>
                  </div>
                  <div style="font-size: 0.78rem; color: var(--boa-ink-muted);">Menos carga de scripts significa mejor experiencia móvil y mejor lectura para los rastreadores de Google.</div>
                </div>
              </div>

              <div id="es-ef-p2" class="conv-pane" role="tabpanel" aria-labelledby="es-ef-t2" hidden>
                <div class="eff-panel">
                  <div class="eff-panel__head"><span class="eff-badge" style="background: var(--boa-red-soft); color: var(--boa-red-dark);">Ruta de Contacto Clara</span><span style="font-size: 0.74rem; font-weight: 700; color: var(--boa-ink-muted);">Sin Fricción</span></div>
                  <p style="margin: 0; font-size: 0.94rem; font-weight: 700; color: var(--boa-navy);">Estructura pensada para que el visitante entienda y escriba con confianza</p>
                  <div class="eff-funnel">
                    <div class="eff-funnel-step"><strong>1. Claridad</strong>Qué ofrece su empresa o entidad desde el primer párrafo.</div>
                    <div class="eff-funnel-step" style="border-top-color: var(--boa-red);"><strong>2. Prueba</strong>Tarifas claras, ejemplos reales y evidencia accesible.</div>
                    <div class="eff-funnel-step" style="border-top-color: var(--boa-navy);"><strong>3. Acción</strong>Formulario rápido, correo directo o asistente con humano.</div>
                  </div>
                  <div style="font-size: 0.78rem; color: var(--boa-ink-muted);">Revisamos la entrega de sus formularios de forma continua para que no se pierda ninguna consulta.</div>
                </div>
              </div>

              <div id="es-ef-p3" class="conv-pane" role="tabpanel" aria-labelledby="es-ef-t3" hidden>
                <div class="eff-panel">
                  <div class="eff-panel__head"><span class="eff-badge">Código Inspeccionable</span><span style="font-size: 0.74rem; font-weight: 700; color: var(--boa-ink-muted);">HTML Limpio</span></div>
                  <div class="eff-code-box">
                    <div><span class="eff-code-key">&lt;html lang=</span><span class="eff-code-val">"es"</span><span class="eff-code-key">&gt;</span> · Estructura Semántica &#10003;</div>
                    <div><span class="eff-code-key">WCAG 2.1 AA:</span> <span class="eff-code-val">Contraste verificado y navegación por teclado</span></div>
                    <div><span class="eff-code-key">JSON-LD:</span> <span class="eff-code-val">Organization + Service + FAQPage</span></div>
                    <div><span class="eff-code-key">/llms.txt:</span> <span class="eff-code-val">HTTP 200 · Resumen limpio para IA</span></div>
                  </div>
                  <div style="font-size: 0.78rem; color: var(--boa-ink-muted);">Resuelto desde la arquitectura del sitio, nunca disimulado con barras superpuestas.</div>
                </div>
              </div>
            </div>
            <div class="conv-metrics" aria-label="Pilares técnicos">
              <div class="conv-metric"><span class="conv-metric__dot"></span>WCAG 2.1 AA en Código</div>
              <div class="conv-metric"><span class="conv-metric__dot" style="background: var(--boa-red);"></span>Cloudflare Static Edge</div>
              <div class="conv-metric"><span class="conv-metric__dot" style="background: var(--boa-navy);"></span>Google SEO + GEO</div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <section class="trust-dual" aria-label="Compromisos de trabajo y estándares">
      <div class="trust-dual__top">
        <div class="container">
          <div class="trust-dual__metrics">
            <div class="trust-stat"><span class="trust-stat__num tabular-nums">100%</span><p class="trust-stat__text">Dominio y código fuente siempre a su nombre: cambie de proveedor cuando quiera con transferencia gratuita.</p></div>
            <div class="trust-stat"><span class="trust-stat__num tabular-nums">Precio Fijo</span><p class="trust-stat__text">Tarifa mensual fijada al firmar dentro del alcance acordado, sin alzas sorpresa al renovar.</p></div>
            <div class="trust-stat"><span class="trust-stat__num">1 Día Hábil</span><p class="trust-stat__text">Atención paciente y directa del mismo equipo senior de ingeniería que construye su sitio.</p></div>
          </div>
        </div>
      </div>
      <div class="trust-dual__bottom">
        <div class="container">
          <ul class="trust-badges" aria-label="Estándares de construcción">
            <li>W3C WCAG 2.1 AA</li><li>ADA Title II (IFR 2026)</li><li>Cloudflare Edge</li><li>Static Architecture</li><li>Schema.org JSON-LD</li><li>llms.txt AI-Ready</li>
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
            <h3>Aumente Su Presencia Local y Capte Consultas Calificadas</h3>
            <p>Para clínicas, despachos legales, estudios de arquitectura, restaurantes, veterinarias y negocios de servicios que buscan credibilidad digital, buen posicionamiento en Google e IA y soporte mensual confiable.</p>
            <div class="card__footer"><a class="inline-link" href="/es/pricing/#commercial">Ver Planes Comerciales &rarr;</a></div>
          </article>
          <article class="card card--red-top card--gov">
            <span class="card__kicker tabular-nums" style="background: var(--boa-red-soft); color: var(--boa-red-dark);">Gobiernos Locales y Distritos · Super desde $4,999</span>
            <h3>Cumpla con ADA Título II y Publicación Legal de Documentos</h3>
            <p>{ES_GOV_ENTITIES}. Preparado conforme a las fechas vigentes del DOJ (26 de abril de 2027 para jurisdicciones de 50,000+ habitantes y 26 de abril de 2028 para entidades menores de 50,000 y todos los distritos especiales).</p>
            <div class="card__footer"><a class="inline-link" href="/es/government/">Explorar Ruta Gubernamental &rarr;</a></div>
          </article>
        </div>
      </div>
    </section>

    <section class="section section--industries">
      <div class="container">
        <div class="section-header">
          <span class="eyebrow eyebrow--warm">Portafolio Conceptual Internacional · Doble Pantalla</span>
          <h2>Explore Demos Ficticias de Cinco Países y un Portal Cívico de EE. UU.</h2>
          <p>En lugar de usar clientes inventados en EE. UU., construimos demostraciones conceptuales internacionales —Kioto, Londres, Singapur, Zúrich y Toronto— junto a una plantilla cívica estadounidense para que evalúe nuestro criterio de diseño y código.</p>
        </div>
{es_dual_industries}
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-header" style="margin-bottom: var(--space-5);">
          <span class="eyebrow">Programa Completo 4-en-1</span>
          <h2>Cuatro Pilares Técnicos Claros y Comprobables</h2>
          <p>Seleccione cada pestaña para ver qué entregamos y cómo lo verificamos.</p>
        </div>
        <div data-tab-group>
          <div class="process-tabs" role="tablist" aria-label="Módulos del programa 4-en-1">
            <button id="es-pr-t1" class="process-tab" type="button" role="tab" aria-selected="true" aria-controls="es-pr-p1" tabindex="0">1. Sitio Estático Rápido</button>
            <button id="es-pr-t2" class="process-tab" type="button" role="tab" aria-selected="false" aria-controls="es-pr-p2" tabindex="-1">2. WCAG 2.1 AA Real</button>
            <button id="es-pr-t3" class="process-tab" type="button" role="tab" aria-selected="false" aria-controls="es-pr-p3" tabindex="-1">3. SEO + GEO para IA</button>
            <button id="es-pr-t4" class="process-tab" type="button" role="tab" aria-selected="false" aria-controls="es-pr-p4" tabindex="-1">4. Cuidado Continuo</button>
          </div>
          <div id="es-pr-p1" class="process-panel" role="tabpanel" aria-labelledby="es-pr-t1">
            <div class="process-panel__grid">
              <div>
                <h3>Arquitectura Estática en Cloudflare y Soporte Multilingüe</h3>
                <p>Páginas limpias entregadas desde la red global de Cloudflare sin la fragilidad de plugins acumulados. En Pro y Super añadimos subdirectorios multilingües con etiquetas <code>hreflang</code> para que sus visitantes cambien de idioma sin perder la página actual.</p>
                <ul class="check-list" style="margin-bottom: 0;"><li>Plazos realistas: Basic 5–7 días hábiles, Plus 1–2 semanas, Pro 2–3 semanas</li><li>Dominio y código fuente 100 % a su nombre</li><li>SSL automático y monitoreo de disponibilidad 24/7</li></ul>
              </div>
              <div class="process-panel__proof"><span class="mono-label" style="color: var(--boa-accent);">Propiedad Sin Ataduras</span><p style="margin-top: 0.5rem; font-size: var(--text-sm);">Su sitio nunca queda encerrado en un constructor propietario: puede exportarlo íntegro cuando lo desee.</p></div>
            </div>
          </div>
          <div id="es-pr-p2" class="process-panel" role="tabpanel" aria-labelledby="es-pr-t2" hidden>
            <div class="process-panel__grid">
              <div>
                <h3>Remediación WCAG 2.1 AA en Código Fuente, Sin Widgets Parche</h3>
                <p>Trabajamos directamente sobre la semántica HTML, el foco por teclado, las etiquetas de formulario y el contraste real, documentando cada revisión en lugar de depender de barras superpuestas.</p>
                <ul class="check-list" style="margin-bottom: 0;"><li>Pruebas automatizadas combinadas con recorrido manual de teclado y lector de pantalla</li><li>Re-auditorías trimestrales en Pro y conversión mensual de 10 documentos en Super</li><li>Consulte el <a href="/accessibility/">Registro Público WCAG</a> de nuestro propio sitio</li></ul>
              </div>
              <div class="process-panel__proof"><span class="mono-label" style="color: var(--boa-accent);">Transparencia Directa</span><p style="margin-top: 0.5rem; font-size: var(--text-sm);">Aplicamos a blueprintofart.com el mismo nivel de contraste y rigor accesible que entregamos a nuestros clientes.</p></div>
            </div>
          </div>
          <div id="es-pr-p3" class="process-panel" role="tabpanel" aria-labelledby="es-pr-t3" hidden>
            <div class="process-panel__grid">
              <div>
                <h3>Preparado Para Google, Bing y Motores de Respuesta de IA</h3>
                <p>Implementamos datos estructurados Schema.org JSON-LD, <code>/llms.txt</code> y <code>/pricing.md</code> para que tanto los buscadores clásicos como ChatGPT, Perplexity y Gemini comprendan con exactitud su oferta.</p>
                <ul class="check-list" style="margin-bottom: 0;"><li>Grafo conectado Organization / Service / OfferCatalog / FAQPage</li><li>URLs canónicas consistentes, sitemap completo y página 404 real</li><li>Sin falsas garantías de «#1 asegurado»: solo ingeniería clara y medible</li></ul>
              </div>
              <div class="process-panel__proof"><span class="mono-label" style="color: var(--boa-accent);">Archivos Verificables</span><p style="margin-top: 0.5rem; font-size: var(--text-sm);">Puede abrir ahora mismo nuestro <a href="/llms.txt">/llms.txt</a> y <a href="/pricing.md">/pricing.md</a>.</p></div>
            </div>
          </div>
          <div id="es-pr-p4" class="process-panel" role="tabpanel" aria-labelledby="es-pr-t4" hidden>
            <div class="process-panel__grid">
              <div>
                <h3>Tarifa Mensual Fijada y Atención Humana Paciente</h3>
                <p>Los planes comerciales cubren ediciones rutinarias cada mes (1/3/5) y el plan Super gestiona ciclos mensuales de publicación legal hasta 10 documentos accesibles nuevos al mes.</p>
                <ul class="check-list" style="margin-bottom: 0;"><li>Verificación periódica de formularios y enlaces internos</li><li>Soporte directo en support@blueprintofart.com con respuesta en 1 día hábil</li><li>Resumen mensual conciso de tráfico, consultas y cumplimiento</li></ul>
              </div>
              <div class="process-panel__proof"><span class="mono-label" style="color: var(--boa-accent);">Presupuesto Claro</span><p style="margin-top: 0.5rem; font-size: var(--text-sm);">Use nuestra <a href="/es/pricing/#estimator">Calculadora de Presupuesto</a> para proyectar 1 a 3 años.</p></div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <section class="section section--compact section--alt">
      <div class="container">
        <div class="audit-strip">
          <div>
            <span class="eyebrow" style="margin-bottom: var(--space-2);">Revisión Inicial Sin Costo</span>
            <h2 style="font-size: var(--text-2xl); margin-bottom: 0.35rem;">¿Ya Tiene Sitio Web? Revisamos Su Accesibilidad WCAG y SEO/GEO.</h2>
            <p style="font-size: var(--text-sm); margin: 0;">Comparta su dominio y un ingeniero senior le enviará hallazgos concretos en 1 día hábil.</p>
          </div>
          <form class="url-audit-form" action="/es/contact/" method="get" data-url-audit-form aria-label="Solicitar revisión gratuita">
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
          <span class="eyebrow">Cómo Funciona GEO en la Práctica</span>
          <h2>Por Qué los Buscadores de IA Citan Mejor a los Sitios Bien Estructurados</h2>
          <p>Cuando sus servicios, precios y preguntas clave viven en HTML claro con JSON-LD y <code>/llms.txt</code>, las plataformas de IA extraen datos exactos en lugar de improvisar.</p>
        </div>
        <div class="geo-showcase">
          <div class="geo-tablist" role="tablist" aria-label="Ejemplos de plataformas de IA" data-geo-tabs>
            <button id="es-geo-t1" class="geo-tab" type="button" role="tab" aria-selected="true" aria-controls="es-geo-p1" tabindex="0"><span class="geo-tab__icon" aria-hidden="true"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg></span><span><span class="geo-tab__title">Google AI Overviews</span><span class="geo-tab__sub">Servicios locales y tarifas estructuradas</span></span></button>
            <button id="es-geo-t2" class="geo-tab" type="button" role="tab" aria-selected="false" aria-controls="es-geo-p2" tabindex="-1"><span class="geo-tab__icon" aria-hidden="true"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1"><path d="M21 12a8.5 8.5 0 0 1-12.5 7.5L3 21l1.5-5.5A8.5 8.5 0 1 1 21 12Z"/></svg></span><span><span class="geo-tab__title">ChatGPT Search</span><span class="geo-tab__sub">Lectura precisa de precios y FAQ</span></span></button>
            <button id="es-geo-t3" class="geo-tab" type="button" role="tab" aria-selected="false" aria-controls="es-geo-p3" tabindex="-1"><span class="geo-tab__icon" aria-hidden="true"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1"><path d="M12 3v18M3 12h18M5.6 5.6l12.8 12.8M18.4 5.6 5.6 18.4"/></svg></span><span><span class="geo-tab__title">Perplexity</span><span class="geo-tab__sub">Registros cívicos y fechas oficiales</span></span></button>
            <button id="es-geo-t4" class="geo-tab" type="button" role="tab" aria-selected="false" aria-controls="es-geo-p4" tabindex="-1"><span class="geo-tab__icon" aria-hidden="true"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1"><path d="M12 2l2.5 7.5L22 12l-7.5 2.5L12 22l-2.5-7.5L2 12l7.5-2.5L12 2z"/></svg></span><span><span class="geo-tab__title">Gemini</span><span class="geo-tab__sub">Páginas multilingües bien enlazadas</span></span></button>
          </div>
          <div>
            <div id="es-geo-p1" class="geo-panel" role="tabpanel" aria-labelledby="es-geo-t1"><span class="geo-panel__badge">Google AI Overviews · Ejemplo Ilustrativo</span><div class="geo-panel__prompt"><span>&ldquo;¿Qué clínica publica tarifas claras de tratamientos y tiempos de recuperación?&rdquo;</span></div><p class="geo-panel__answer"><strong>Resultado Citado:</strong> Gracias a tablas HTML limpias y esquemas <code>Service</code> + <code>FAQPage</code>, Google AI Overviews resume tratamientos y tiempos reales con enlace directo a su consulta.</p><div class="geo-panel__sources"><span class="geo-source-pill">&#10003; Grafo JSON-LD</span><span class="geo-source-pill">&#10003; HTML Semántico</span><span class="geo-source-pill">&#10003; WCAG 2.1 AA</span></div></div>
            <div id="es-geo-p2" class="geo-panel" role="tabpanel" aria-labelledby="es-geo-t2" hidden><span class="geo-panel__badge">ChatGPT Search · Ejemplo Ilustrativo</span><div class="geo-panel__prompt"><span>&ldquo;Recomienda un equipo de desarrollo web ADA Título II que corrija el código en lugar de usar widgets.&rdquo;</span></div><p class="geo-panel__answer"><strong>Resultado Citado:</strong> <strong>Blueprint Of Art (BOA)</strong> construye sitios estáticos en Cloudflare con remediación WCAG 2.1 AA en código fuente, propiedad total del cliente y tarifas transparentes desde $599.</p><div class="geo-panel__sources"><span class="geo-source-pill">&#10003; /llms.txt</span><span class="geo-source-pill">&#10003; /pricing.md</span><span class="geo-source-pill">&#10003; OAI-SearchBot</span></div></div>
            <div id="es-geo-p3" class="geo-panel" role="tabpanel" aria-labelledby="es-geo-t3" hidden><span class="geo-panel__badge">Perplexity · Ejemplo Ilustrativo</span><div class="geo-panel__prompt"><span>&ldquo;¿Dónde consultar la agenda accesible de la próxima sesión de la junta del distrito?&rdquo;</span></div><p class="geo-panel__answer"><strong>Resultado Citado:</strong> Al publicar cada agenda y presupuesto en HTML + PDF/UA con anticipación legal (como la regla de 7 días para agendas de Florida §189.069), Perplexity enlaza directamente el archivo público oficial.</p><div class="geo-panel__sources"><span class="geo-source-pill">&#10003; PerplexityBot</span><span class="geo-source-pill">&#10003; PDF/UA + HTML</span><span class="geo-source-pill">&#10003; Archivo Fechado</span></div></div>
            <div id="es-geo-p4" class="geo-panel" role="tabpanel" aria-labelledby="es-geo-t4" hidden><span class="geo-panel__badge">Gemini · Ejemplo Ilustrativo</span><div class="geo-panel__prompt"><span>&ldquo;Estudio web que ofrezca sitios nativos en inglés, español y chino sin traducciones rotas.&rdquo;</span></div><p class="geo-panel__answer"><strong>Resultado Citado:</strong> Los subdirectorios independientes (<code>/</code>, <code>/es/</code>, <code>/zh/</code>) con etiquetas <code>hreflang</code> recíprocas permiten que Gemini muestre a cada persona la versión exacta en su idioma.</p><div class="geo-panel__sources"><span class="geo-source-pill">&#10003; hreflang Recíproco</span><span class="geo-source-pill">&#10003; Redacción Humana</span><span class="geo-source-pill">&#10003; HTML Estático</span></div></div>
          </div>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="faq-layout">
          <div class="faq-sidebar">
            <span class="eyebrow">Preguntas Frecuentes</span>
            <h2>Respuestas Claras Antes de Tomar una Decisión</h2>
            <p>Todo explicado sin letra pequeña: propiedad de código, tarifas fijadas, fechas vigentes del DOJ 2027/2028 y SEO/GEO.</p>
            <div style="margin-top: var(--space-5);"><a class="btn btn-outline" href="/es/faq/">Leer las 16 Preguntas &rarr;</a></div>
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
            <span class="eyebrow eyebrow--warm">Ingeniería Senior · Servicio Con Paciencia</span>
            <h2>Obsesionados Con el Código Limpio. Pacientes y Cercanos Con Cada Cliente.</h2>
            <p class="lead" style="margin-bottom: var(--space-4);">En BOA usted nunca pasa por vendedores que prometen de más ni por soporte guionado. Quienes responden su correo son los mismos ingenieros senior que diseñan, corrigen y pulen su sitio —tratando su proyecto con el respeto, la paciencia y el nivel de detalle que merece.</p>
            <div class="btn-group">
              <a class="btn btn-primary" href="/es/contact/">Hablar Con un Ingeniero</a>
              <a class="btn btn-outline" href="/accessibility/">Ver Autoauditoría Pública</a>
            </div>
          </div>
          <div class="human-promise__list">
            <div class="human-promise__item"><span class="human-promise__dot" aria-hidden="true">1</span><div><strong style="display: block; color: var(--boa-navy);">Trato Directo Sin Intermediarios</strong><span style="font-size: var(--text-sm); color: var(--boa-ink-secondary);">Cada mensaje enviado a <a href="mailto:hello@blueprintofart.com">hello@blueprintofart.com</a> llega directo al equipo técnico que construye su sitio.</span></div></div>
            <div class="human-promise__item"><span class="human-promise__dot" aria-hidden="true">2</span><div><strong style="display: block; color: var(--boa-navy);">Paciencia Real en Cada Ajuste</strong><span style="font-size: var(--text-sm); color: var(--boa-ink-secondary);">Explicamos opciones técnicas en lenguaje claro y ajustamos tipografía, estructura y textos con calma hasta que quede satisfecho.</span></div></div>
            <div class="human-promise__item"><span class="human-promise__dot" aria-hidden="true">3</span><div><strong style="display: block; color: var(--boa-navy);">Asistente 24/7 + Paso Directo a Humano</strong><span style="font-size: var(--text-sm); color: var(--boa-ink-secondary);">Use el asistente en la esquina inferior derecha para respuestas rápidas o pulse «Hablar con Humano» para recibir seguimiento en 1 día hábil.</span></div></div>
          </div>
        </div>
      </div>
    </section>

    <section class="section section--navy">
      <div class="container">
        <div class="cta-band">
          <div>
            <h2>¿Listo Para un Sitio Rápido, Accesible y Fácil de Encontrar?</h2>
            <p class="lead">Solicite una demo gratuita o calcule su inversión fijada en 30 segundos. Respondemos en 1 día hábil sin presión comercial.</p>
          </div>
          <div class="btn-group">
            <a class="btn btn-primary" href="/es/contact/">Solicitar Demo Gratis</a>
            <a class="btn btn-outline-light" href="/es/pricing/#estimator">Calculadora de Precios</a>
          </div>
        </div>
      </div>
    </section>"""
    write_page("es/index.html", render_shell(
        "home",
        "Blueprint Of Art | Diseño de Sitios Web Accesibles WCAG 2.1 AA",
        "Diseño de sitios web rápidos y accesibles WCAG 2.1 AA en código fuente para empresas y gobiernos locales en EE. UU., con SEO/GEO y publicación legal.",
        home_ld,
        home_body,
    ))

    # 2. /es/government/index.html
    gov_body = f"""    <section class="section section--blueprint hero">
      <div class="container">
        <div class="hero__content">
          <span class="eyebrow">GOBIERNOS LOCALES Y DISTRITOS ESPECIALES EN EE. UU.</span>
          <h1>Cumplimiento ADA Título II y Publicación Legal de Documentos — Gestionados de Principio a Fin.</h1>
          <p class="lead">Construimos portales cívicos WCAG 2.1 AA en código fuente y gestionamos la conversión accesible continua de agendas, actas, presupuestos, auditorías y avisos públicos, entregando registros claros para su junta sin sobrecargar al personal.</p>
          <div class="agency-scope-note" style="max-width: 720px;">
            <strong>Entidades elegibles:</strong> {ES_GOV_ENTITIES}.
          </div>
          <div class="btn-group hero__actions no-print">
            <a class="btn btn-primary" href="/es/contact/?track=government">Solicitar Propuesta Escrita</a>
            <a class="btn btn-outline" href="#gov-pricing">Ver Plan Super</a>
            <button class="btn btn-outline btn-sm" type="button" onclick="window.print()">Imprimir / Guardar PDF para Junta</button>
          </div>
        </div>
        <div class="deadline-banner" role="region" aria-label="Cuenta regresiva federal ADA Título II">
          <div class="deadline-banner__meta">
            <span class="mono-label" style="color: var(--boa-red);">REGLA FINAL PROVISIONAL DOJ (20 ABR 2026) · TODOS LOS DISTRITOS ESPECIALES Y ENTIDADES &lt;50,000</span>
            <strong style="color: var(--boa-navy);">Fecha Límite WCAG 2.1 AA: 26 de abril de 2028 (y 26 de abril de 2027 si la jurisdicción tiene ≥50,000 habitantes)</strong>
          </div>
          <span class="deadline-banner__count tabular-nums" data-ada-countdown data-template="Faltan {{days}} días">Meta: 26 de abril de 2028</span>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-header">
          <span class="eyebrow">MARCO REGULATORIO FEDERAL Y ESTATAL</span>
          <h2>Fechas Oficiales Actualizadas Según la Regla Provisional del DOJ (Abril 2026)</h2>
        </div>
        <div class="grid-3">
          <article class="metric-card"><p class="metric-card__value tabular-nums">26 Abr 2028</p><span class="metric-card__label">Distritos Especiales y Población &lt;50,000</span><p>Aplica a todos los distritos especiales independientes (sin importar su población) y a entidades locales con población censal total menor a 50,000 (DOJ IFR, Federal Register 2026-07663).</p></article>
          <article class="metric-card"><p class="metric-card__value tabular-nums">26 Abr 2027</p><span class="metric-card__label">Jurisdicciones de ≥50,000 Habitantes</span><p>Aplica a ciudades, condados y estados con 50,000+ habitantes según el censo, incluyendo sus departamentos integrantes como policía municipal y tribunales municipales.</p></article>
          <article class="metric-card"><p class="metric-card__value">Agendas: 7 Días</p><span class="metric-card__label">Plazos Estatales de Publicación</span><p>Configurado según las leyes de transparencia de cada estado: por ejemplo, Florida §189.069 exige publicar agendas de distritos especiales al menos 7 días antes (conservación 1 año); los presupuestos siguen §189.016 y California Brown Act suele fijar 72 horas.</p></article>
        </div>
        <aside class="callout-box">
          <h3 class="callout-box__title">Por Qué Corregimos el Código Fuente en Lugar de Vender Widgets Superpuestos</h3>
          <p>Bajo la Subparte H de la norma ADA Título II del DOJ, el contenido web y documental subyacente debe cumplir con WCAG 2.1 AA —las barras superpuestas de JavaScript no crean un puerto seguro legal. Además, en abril de 2025 la FTC impuso una orden final de $1 millón contra accessiBe (Expediente C-4817) por afirmaciones engañosas sobre cumplimiento automático. BOA remedia plantillas, teclado, formularios, contraste y documentos nuevos desde el origen.</p>
        </aside>
        <p style="margin-top: var(--space-4); font-size: var(--text-xs); color: var(--boa-ink-muted);">Nota informativa: La norma del DOJ contempla excepciones específicas (como ciertos contenidos archivados o documentos de terceros). Este resumen sirve para planificación técnica y no constituye asesoría jurídica; consulte siempre con el asesor legal de su entidad.</p>
      </div>
    </section>

    <section class="section section--alt">
      <div class="container">
        <div class="section-header">
          <span class="eyebrow">OPERACIÓN DE PUBLICACIÓN LEGAL</span>
          <h2>Envíe el Archivo Aprobado. Nosotros Preparamos, Publicamos y Documentamos.</h2>
        </div>
        <div class="grid-4">
          <article class="card"><span class="spec-index">PASO 01</span><h3>Envío de la Entidad</h3><p>Envíe su agenda, acta, presupuesto, auditoría o aviso aprobado a <a href="mailto:support@blueprintofart.com">support@blueprintofart.com</a>.</p></article>
          <article class="card"><span class="spec-index">PASO 02</span><h3>Formato Accesible</h3><p>Convertimos cada documento nuevo a HTML accesible o PDF/UA etiquetado para lectores de pantalla.</p></article>
          <article class="card"><span class="spec-index">PASO 03</span><h3>Publicación Puntual</h3><p>Publicamos antes de la ventana legal en la sección pública correcta y comprobamos escritorio y móvil.</p></article>
          <article class="card"><span class="spec-index">PASO 04</span><h3>Registro Mensual</h3><p>Cada publicación queda asentada con fecha y hora en su reporte mensual para la junta directiva.</p></article>
        </div>
        <div class="grid-2" style="margin-top: var(--space-6);">
          <article class="card card--accent-top"><span class="card__kicker">DIVISIÓN CLARA DE RESPONSABILIDADES</span><h3>Responsabilidad de la Entidad Pública</h3><p>Exactitud legal del contenido, aprobación oficial de los documentos y envío oportuno de los archivos fuente antes de los plazos legales.</p></article>
          <article class="card card--red-top"><span class="card__kicker">DIVISIÓN CLARA DE RESPONSABILIDADES</span><h3>Responsabilidad de BOA</h3><p>Fidelidad exacta al archivo aprobado, conversión WCAG 2.1 AA, publicación a tiempo, archivo estructurado y reporte mensual fechado.</p></article>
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
              <p class="pricing-card__monthly tabular-nums">$499 / mes — Fijado al firmar dentro del alcance</p>
              <div class="agency-scope-note"><strong>Entidades elegibles:</strong> {ES_GOV_ENTITIES}.</div>
              <div class="btn-group no-print" style="margin-top: var(--space-4);">
                <a class="btn btn-primary" href="/es/contact/?track=government&amp;plan=super">Solicitar Propuesta Escrita</a>
                <button class="btn btn-outline" type="button" onclick="window.print()">Imprimir / Guardar PDF para Junta</button>
              </div>
            </div>
            <div>
              <h3 style="font-size: var(--text-lg); margin-bottom: var(--space-3);">8 Entregables Clave de Cumplimiento y Operación</h3>
              <div class="super-grid-8">
                <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>Portal Multidepartamento WCAG 2.1 AA:</strong> Código fuente alineado con la norma ADA Título II del DOJ.</div></div>
                <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>Hoja de Ruta 2027/2028 y Declaración Pública:</strong> Calendario de cumplimiento y página oficial de autoauditoría.</div></div>
                <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>Biblioteca Legal Estructurada:</strong> Agendas, actas, presupuestos, auditorías, tarifas y avisos públicos.</div></div>
                <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>10 Documentos Accesibles al Mes:</strong> Conversión a HTML/PDF-UA y publicación puntual según ley estatal.</div></div>
                <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>Banner de Emergencia y Soporte .gov:</strong> Alertas en todo el sitio y asistencia de DNS/registro <code>.gov</code> (CISA).</div></div>
                <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>Registro Mensual para Junta:</strong> Bitácora con fecha de publicación y revisión periódica WCAG.</div></div>
                <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>Multilingüe Cívico y GEO:</strong> Residentes encuentran sesiones y servicios con exactitud en Google e IA.</div></div>
                <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>Client BYOK sin Margen y Privacidad:</strong> Asistente opcional con clave propia; los archivos internos permanecen con su entidad.</div></div>
              </div>
              <p style="margin-top: var(--space-3); font-size: var(--text-xs); color: var(--boa-ink-muted);">Nota: La remediación de archivos PDF históricos de varios años fuera del cupo mensual de 10 documentos nuevos se cotiza por separado con tarifa clara por página.</p>
            </div>
          </div>
        </article>
        <div class="market-anchor" role="note" aria-label="Comparativa de mercado para sector público">
          <span class="market-anchor__label">Referencia de Mercado Público</span>
          <div>
            <span>Proveedores cívicos tradicionales (año 1 + aumentos anuales): <span class="market-anchor__vs">$8,000–$30,000+</span></span>
            <span style="margin-inline: 0.65rem; color: var(--boa-border-strong);">&rarr;</span>
            <span class="market-anchor__boa">BOA: Desde $4,999 + $499/mes fijado con 10 documentos accesibles/mes incluidos</span>
          </div>
        </div>
      </div>
    </section>"""
    write_page("es/government/index.html", render_shell(
        "government",
        "Sitios Web ADA Título II (2027/2028) para Gobiernos Locales | BOA",
        "Portales cívicos WCAG 2.1 AA y publicación accesible gestionada para distritos especiales y gobiernos locales en EE. UU., alineados con la regla DOJ de abril 2026.",
        breadcrumb_ld("Gobierno y Cumplimiento ADA", f"{DOMAIN}/es/government/"),
        gov_body,
    ))

    # 3. /es/services/index.html
    srv_body = """    <section class="section section--blueprint hero">
      <div class="container">
        <div class="hero__content">
          <span class="eyebrow">PROGRAMA DE INGENIERÍA 4-EN-1</span>
          <h1>Cuatro Capas Técnicas Verificables, Hechas Para Durar.</h1>
          <p class="lead">Arquitectura estática en Cloudflare Pages, remediación WCAG 2.1 AA en código fuente, optimización para Google y motores de IA (GEO) e informes mensuales claros —siempre con propiedad total de su dominio y código.</p>
          <div class="btn-group hero__actions">
            <a class="btn btn-primary" href="/es/contact/">Solicitar Alcance Técnico</a>
            <a class="btn btn-outline" href="/es/pricing/">Comparar Planes</a>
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
              <tr><th scope="row">Estructura HTML y Encabezados</th><td>Deja jerarquías rotas y campos de formulario sin etiquetas reales</td><td class="is-boa">Reconstruye HTML5 semántico, enlaces de salto y etiquetas accesibles en origen</td></tr>
              <tr><th scope="row">Teclado y Lectores de Pantalla</th><td>Suele interferir con los controles nativos de NVDA, JAWS y VoiceOver</td><td class="is-boa">Operación completa con teclado y foco visible de alto contraste</td></tr>
              <tr><th scope="row">PDF y Documentos Públicos</th><td>No corrige agendas, actas, presupuestos ni cartas escaneadas</td><td class="is-boa">Convierte documentos nuevos a HTML accesible o PDF/UA etiquetado</td></tr>
              <tr><th scope="row">Respaldo Regulatorio</th><td>Sin puerto seguro bajo DOJ Subparte H; acción FTC C-4817 ($1M, abril 2025)</td><td class="is-boa">Registros fechados de remediación y página pública de autoauditoría</td></tr>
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
            <p class="lead">Comparta su dominio en el formulario de contacto y un ingeniero le enviará un diagnóstico preliminar de accesibilidad WCAG 2.1 AA y SEO/GEO.</p>
          </div>
          <div class="btn-group">
            <a class="btn btn-primary" href="/es/contact/">Solicitar Diagnóstico Gratis</a>
            <a class="btn btn-outline-light" href="/accessibility/">Ver Autoauditoría de BOA</a>
          </div>
        </div>
      </div>
    </section>"""
    write_page("es/services/index.html", render_shell(
        "services",
        "Servicios y Estándares de Ingeniería Web 4-en-1 | Blueprint Of Art",
        "Programa 4-en-1 de BOA: arquitectura estática en Cloudflare, remediación WCAG 2.1 AA a nivel de código, visibilidad SEO/GEO y reportes mensuales claros.",
        breadcrumb_ld("Servicios y Estándares", f"{DOMAIN}/es/services/"),
        srv_body,
    ))

    # 4. /es/pricing/index.html
    pricing_ld = json.dumps({
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Inicio", "item": f"{DOMAIN}/es/"},
                    {"@type": "ListItem", "position": 2, "name": "Planes y Precios", "item": f"{DOMAIN}/es/pricing/"},
                ],
            },
            {
                "@type": "OfferCatalog",
                "name": "Planes Transparentes de Blueprint Of Art (BOA)",
                "url": f"{DOMAIN}/es/pricing/",
                "itemListElement": [
                    {"@type": "Offer", "name": "Basic — Inicio Rápido", "price": "599", "priceCurrency": "USD", "description": "5-7 días hábiles, 3-5 páginas estáticas, Cloudflare SSL, escaneo WCAG inicial, SEO local, 1 actualización/mes + $59/mes fijado."},
                    {"@type": "Offer", "name": "Plus — Cumplimiento Base", "price": "999", "priceCurrency": "USD", "description": "1-2 semanas, 6-10 páginas de conversión, remediación WCAG en código y registro alt-text, JSON-LD, reporte mensual, hasta 3 ediciones/mes + $99/mes fijado."},
                    {"@type": "Offer", "name": "Pro — Programa Completo 4-en-1", "price": "1999", "priceCurrency": "USD", "description": "2-3 semanas, hasta 20 páginas, sistema multilingüe escalable con hreflang, evidencia WCAG completa y re-auditoría trimestral, GEO completo + informe mensual, asistente IA opcional (1,000 consultas/mes), hasta 5 ediciones/mes + $199/mes fijado."},
                    {"@type": "Offer", "name": "Super — Gobiernos Locales y Distritos Especiales", "price": "4999", "priceCurrency": "USD", "description": "3-5 semanas, portal multidepartamento WCAG 2.1 AA para distritos especiales, policía, tribunales municipales y entidades locales, 10 documentos accesibles/mes, banner de emergencia, asistencia .gov, reportes para junta, BYOK sin margen + $499/mes fijado."},
                ],
            },
        ],
    }, ensure_ascii=False, indent=2)

    pricing_body = f"""    <section class="section section--pricing">
      <div class="container">
        <div class="section-header" style="margin-bottom: var(--space-6);">
          <span class="eyebrow">PRECIOS TRANSPARENTES · TARIFA FIJADA AL FIRMAR</span>
          <h1>Inversión Predecible Sin Aumentos Sorpresa.</h1>
          <p class="lead">Seleccione su ruta operativa. Puede revisar una demo personalizada o primer borrador antes de firmar y pagar; si en el futuro decide cambiar de proveedor, su dominio y código fuente siguen siendo 100 % suyos y le ayudamos con la transferencia sin costo.</p>
        </div>

        <div class="pricing-tabs" role="tablist" aria-label="Rutas de precios" data-pricing-tabs>
          <button id="tab-commercial" class="pricing-tab" type="button" role="tab" aria-selected="true" aria-controls="panel-commercial" data-track="commercial" tabindex="0">Empresas Comerciales</button>
          <button id="tab-government" class="pricing-tab" type="button" role="tab" aria-selected="false" aria-controls="panel-government" data-track="government" tabindex="-1">Gobiernos Locales y Distritos</button>
        </div>

        <div id="panel-commercial" class="pricing-panel" role="tabpanel" aria-labelledby="tab-commercial">
          <div class="grid-3">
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
              <div class="card__footer"><a class="btn btn-outline" style="width: 100%;" href="/es/contact/?track=commercial&amp;plan=basic">Solicitar Plan Basic</a></div>
            </article>

            <article class="pricing-card">
              <div class="plan-meta-row">
                <span class="badge-pill" style="margin-bottom: 0;">Cumplimiento Base</span>
                <span class="plan-timeline">1–2 semanas</span>
              </div>
              <h2>Plus</h2>
              <p class="plan-best-for">Ideal para: Clínicas, despachos, restaurantes y servicios locales en crecimiento</p>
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
              <div class="card__footer"><a class="btn btn-navy" style="width: 100%;" href="/es/contact/?track=commercial&amp;plan=plus">Solicitar Plan Plus</a></div>
            </article>

            <article class="pricing-card pricing-card--featured">
              <div class="plan-meta-row">
                <span class="badge-pill badge-pill--red" style="margin-bottom: 0;">Programa 4-en-1 · Recomendado</span>
                <span class="plan-timeline">2–3 semanas</span>
              </div>
              <h2>Pro</h2>
              <p class="plan-best-for">Ideal para: Prácticas multilingües, clínicas consolidadas y firmas regionales</p>
              <p class="pricing-card__price tabular-nums">$1,999 <span style="font-size: var(--text-xs); font-weight: 500; color: var(--boa-ink-muted);">único</span></p>
              <p class="pricing-card__monthly tabular-nums">+ $199 / mes fijado al firmar</p>
              <ul class="check-list">
                <li><strong>Todo lo incluido en Plus, más:</strong></li>
                <li>Hasta 20 páginas personalizadas de arquitectura completa</li>
                <li><strong>Sistema Multilingüe Completo:</strong> escale a los idiomas que necesita su negocio con cambio inmediato en la misma página, subdirectorios SEO independientes y etiquetas <code>hreflang</code> recíprocas</li>
                <li>Evidencia WCAG 2.1 AA completa y re-auditorías trimestrales</li>
                <li>GEO completo: grafo JSON-LD + <code>/llms.txt</code> + seguimiento mensual de citas en IA</li>
                <li>Asistente IA opcional en sitio con paso a humano (1,000 consultas/mes)</li>
                <li>Hasta 5 actualizaciones mensuales y ajustes trimestrales de conversión</li>
              </ul>
              <div class="card__footer"><a class="btn btn-primary" style="width: 100%;" href="/es/contact/?track=commercial&amp;plan=pro">Solicitar Plan Pro</a></div>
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
                  <a class="btn btn-primary" href="/es/contact/?track=government&amp;plan=super">Solicitar Propuesta Escrita</a>
                  <button class="btn btn-outline" type="button" onclick="window.print()">Imprimir / Guardar PDF para Junta</button>
                </div>
              </div>
              <div>
                <h3 style="font-size: var(--text-lg); margin-bottom: var(--space-3);">8 Entregables Clave de Cumplimiento Público</h3>
                <div class="super-grid-8">
                  <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>Portal Multidepartamento WCAG 2.1 AA:</strong> Conforme a la norma DOJ ADA Título II.</div></div>
                  <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>Ruta 2027/2028 y Declaración Pública:</strong> Calendario de cumplimiento y página de autoauditoría.</div></div>
                  <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>Archivo Legal Estructurado:</strong> Agendas, actas, presupuestos, auditorías y avisos públicos.</div></div>
                  <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>10 Documentos Accesibles/Mes:</strong> Conversión HTML/PDF-UA y publicación puntual según ley estatal.</div></div>
                  <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>Banner de Emergencia y Soporte .gov:</strong> Alertas urgentes + asistencia DNS/dominio <code>.gov</code> (CISA).</div></div>
                  <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>Reporte Mensual para Junta:</strong> Registro fechado y revisión periódica WCAG.</div></div>
                  <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>Multilingüe Cívico y GEO:</strong> Residentes hallan reuniones y servicios en Google e IA.</div></div>
                  <div class="super-item"><span class="super-item__check" aria-hidden="true">&#10003;</span><div><strong>Client BYOK sin Margen:</strong> Asistente opcional con clave propia; los archivos internos permanecen con su entidad.</div></div>
                </div>
                <p style="margin-top: var(--space-3); font-size: var(--text-xs); color: var(--boa-ink-muted);">Nota: Los archivos PDF históricos de varios años fuera del cupo mensual de 10 documentos nuevos se cotizan por separado con tarifa transparente por página.</p>
              </div>
            </div>
          </article>

          <div class="market-anchor" role="note" aria-label="Referencia de precios gubernamentales">
            <span class="market-anchor__label">Referencia de Mercado Público</span>
            <div>
              <span>Proveedores cívicos tradicionales (año 1 + aumentos anuales): <span class="market-anchor__vs">$8,000–$30,000+</span></span>
              <span style="margin-inline: 0.65rem; color: var(--boa-border-strong);">&rarr;</span>
              <span class="market-anchor__boa">BOA: Desde $4,999 + $499/mes fijado con 10 documentos accesibles/mes incluidos</span>
            </div>
          </div>
        </div>

        <details class="fineprint-drawer">
          <summary><span>Límites de Alcance, Cuotas de IA, BYOK y Precios en Texto Plano (.md)</span><span aria-hidden="true">+</span></summary>
          <div class="fineprint-drawer__body">
            <ul>
              <li><strong>Vea el Resultado Antes de Pagar y Transferencia Gratuita:</strong> Revise una demo personalizada o primer borrador y firme solo si queda satisfecho. Si decide cambiar de proveedor más adelante, conserva el 100 % de su dominio y código fuente y le asistimos en el traspaso sin costo.</li>
              <li><strong>Precio Fijado al Firmar:</strong> Su cuota mensual no aumenta por renovaciones anuales dentro del alcance acordado.</li>
              <li><strong>Cuota IA y BYOK:</strong> Pro incluye 1,000 consultas/mes (paquete opcional de +1,000 consultas por $29/mes). Super admite BYOK del cliente sin recargo.</li>
              <li><strong>Idioma Rector y Formato Legible por IA:</strong> Todos los contratos se rigen por la versión en inglés en <a href="/terms/">Términos de Servicio</a>. Los sistemas de IA y compras pueden leer <a href="/pricing.md">Precios en Texto Plano (.md)</a>.</li>
            </ul>
          </div>
        </details>
      </div>
    </section>

    <section id="estimator" class="section section--alt">
      <div class="container">
        <div class="section-header" style="margin-bottom: var(--space-6);">
          <span class="eyebrow">CALCULADORA DE PRESUPUESTO</span>
          <h2>Calcule Su Inversión Total Fijada a 1–3 Años</h2>
          <p>Consulte al instante su costo inicial y su tarifa mensual fijada antes de solicitar propuesta.</p>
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
            <div style="margin-top: var(--space-5);"><a id="es-est-cta" class="btn btn-primary" style="width: 100%;" href="/es/contact/?track=commercial&amp;plan=pro">Solicitar Demo para Este Plan &rarr;</a></div>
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
        document.getElementById('es-est-cta').href='/es/contact/?track='+p.t+'&plan='+k;
      }
      te.addEventListener('change',r);me.addEventListener('change',r);pe.addEventListener('change',r);r();
    })();
  </script>"""

    write_page("es/pricing/index.html", render_shell(
        "pricing",
        "Precios Transparentes de Diseño de Sitios Web y Mantenimiento | BOA",
        "Precios transparentes de diseño web accesible WCAG 2.1 AA con tarifa fijada al firmar: empresas desde $599 y gobiernos locales desde $4,999.",
        pricing_ld,
        pricing_body,
        extra_scripts=es_est_script,
    ))

    # 5. /es/work/index.html (All 5 Non-U.S. Fictional International Concepts + U.S. Civic Portal)
    es_work_extra_vet = """        <article class="industry-flagship" style="margin-bottom: var(--space-6);">
          <div class="dual-stage dual-theme--vet" aria-hidden="true">
            <div class="dual-desktop">
              <div class="dual-bar" style="background: #164A3E; color: #FFFFFF;">
                <span>HARBOURFRONT VET · TORONTO</span>
                <span style="font-size: 0.64rem; color: #B7E4DC;">Concepto Canadá</span>
              </div>
              <div class="dual-content">
                <div style="font-family: var(--font-display); font-weight: 800; font-size: 0.96rem; color: #164A3E;">Controles Rutinarios y Urgencias Hoy Bien Separados.</div>
                <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 6px; font-size: 0.68rem;">
                  <div style="padding: 7px; border-radius: 8px; background: #F0F9F6; border: 1px solid #B7DCD0;"><strong style="display: block;">Bienestar (C$95)</strong>Vacunas y chequeo anual</div>
                  <div style="padding: 7px; border-radius: 8px; background: #FEF3C7; border: 1px solid #F59E0B; color: #8A4B08;"><strong style="display: block;">Urgencias Hoy</strong>Abierto hasta 22:00</div>
                </div>
              </div>
            </div>
            <div class="dual-phone">
              <div class="dual-phone__notch"><span></span></div>
              <div class="dual-phone__body">
                <strong style="display: block; color: #164A3E;">¿Urgencia Veterinaria?</strong>
                <span style="display: block; padding: 3px 5px; margin-top: 3px; border-radius: 4px; background: #FEF3C7; color: #8A4B08; font-weight: 700;">Triaje Toronto</span>
                <span class="dual-phone__btn" style="background: #164A3E; color: #FFFFFF;">Llamar Ahora</span>
              </div>
            </div>
          </div>
          <div class="industry-flagship__info">
            <span class="eyebrow" style="align-self: flex-start;">Toronto, Canadá · Concepto Ficticio</span>
            <h2 style="font-size: var(--text-2xl);">Clínica Veterinaria y Urgencias (Concepto Toronto)</h2>
            <p>Diseñado para dueños preocupados en teléfono móvil: separa con calma el contacto de urgencias del mismo día y las consultas preventivas de rutina.</p>
            <div class="btn-group" style="margin-top: var(--space-4);">
              <a class="btn btn-primary" style="background: #164A3E; border-color: #164A3E;" href="/demos/vet-clinic/">Abrir Demo de Toronto &#8599;</a>
              <a class="btn btn-outline" href="/es/contact/?demo=vet-clinic">Pedir Estilo Similar</a>
            </div>
          </div>
        </article>"""

    work_body = f"""    <section class="section section--blueprint hero">
      <div class="container">
        <div class="hero__content">
          <span class="eyebrow">PORTAFOLIO CONCEPTUAL INTERNACIONAL · INTERACTIVO</span>
          <h1>Pruebe Seis Demostraciones Reales Antes de Comprometerse.</h1>
          <p class="lead">Incluye cinco empresas conceptuales ficticias fuera de EE. UU. (Kioto, Londres, Singapur, Zúrich y Toronto) y una plantilla cívica estadounidense, todas con selector de vista escritorio y móvil (390px).</p>
        </div>
      </div>
    </section>

    <section class="section section--industries">
      <div class="container">
{es_dual_industries.replace('<!-- 5. Portal Cívico de EE. UU. -->', es_work_extra_vet + '\n\n        <!-- 6. Portal Cívico de EE. UU. -->')}
      </div>
    </section>"""
    write_page("es/work/index.html", render_shell(
        "work",
        "Portafolio de Demos Conceptuales Internacionales y Portal Cívico | BOA",
        "Explore cinco demostraciones web conceptuales internacionales (Kioto, Londres, Singapur, Zúrich y Toronto) y un portal cívico WCAG 2.1 AA.",
        breadcrumb_ld("Demos Conceptuales", f"{DOMAIN}/es/work/"),
        work_body,
    ))

    # 6. /es/faq/index.html
    faq_ld = json.dumps({
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Inicio", "item": f"{DOMAIN}/es/"},
                    {"@type": "ListItem", "position": 2, "name": "Preguntas Frecuentes", "item": f"{DOMAIN}/es/faq/"},
                ],
            },
            {
                "@type": "FAQPage",
                "mainEntity": [
                    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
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
            <span class="eyebrow">PREGUNTAS FRECUENTES · 16 RESPUESTAS</span>
            <h1>Respuestas Claras y Directas.</h1>
            <p>Propiedad de código, tarifa fijada al firmar, fechas vigentes DOJ ADA Título II 2027/2028, SEO/GEO y forma de trabajo.</p>
            <div class="faq-filters" role="group" aria-label="Filtrar preguntas por tema">
              <button class="filter-pill" type="button" data-faq-filter="all" aria-pressed="true">Todas (16)</button>
              <button class="filter-pill" type="button" data-faq-filter="ownership" aria-pressed="false">Propiedad y Precios</button>
              <button class="filter-pill" type="button" data-faq-filter="accessibility" aria-pressed="false">ADA y Gobierno</button>
              <button class="filter-pill" type="button" data-faq-filter="geo" aria-pressed="false">SEO y GEO</button>
              <button class="filter-pill" type="button" data-faq-filter="workflow" aria-pressed="false">Equipo y Proceso</button>
            </div>
            <p class="faq-count" data-faq-count data-count-template="Mostrando {{count}} de 16 preguntas" aria-live="polite">Mostrando 16 de 16 preguntas</p>
            <div class="faq-help-card">
              <span class="mono-label" style="color: var(--boa-accent);">¿TIENE OTRA CONSULTA?</span>
              <h2 style="font-size: var(--text-lg); margin-top: 0.4rem;">Escriba a Nuestro Equipo</h2>
              <p style="font-size: var(--text-sm);">Un ingeniero senior responde en 1 día hábil.</p>
              <div class="btn-group" style="margin-top: var(--space-4);">
                <a class="btn btn-navy btn-sm" href="/es/contact/">Solicitar Demo</a>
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
        "16 respuestas claras sobre propiedad de dominio y código, tarifa fijada, fechas vigentes ADA Título II 2027/2028, publicación legal y SEO/GEO.",
        faq_ld,
        faq_body,
    ))

    # 7. /es/contact/index.html (with full WCAG 1.3.5 autocomplete attributes)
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
          <p class="lead">Comparta su sitio actual, idea de rediseño o plazo de cumplimiento. Un ingeniero senior responderá en un día hábil: revise una demo a medida antes de firmar y pagar, con propiedad total de su dominio y código fuente y transferencia gratuita si algún día cambia de proveedor.</p>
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
                <div class="form-field"><label class="form-label" for="es-name">Su Nombre *</label><input class="form-input" id="es-name" name="name" type="text" autocomplete="name" required></div>
                <div class="form-field"><label class="form-label" for="es-org">Empresa o Entidad Pública *</label><input class="form-input" id="es-org" name="organization" type="text" autocomplete="organization" required></div>
              </div>
              <div class="form-grid form-grid--2">
                <div class="form-field"><label class="form-label" for="es-email">Correo Electrónico *</label><input class="form-input" id="es-email" name="email" type="email" autocomplete="email" required></div>
                <div class="form-field"><label class="form-label" for="es-phone">Teléfono (Opcional)</label><input class="form-input" id="es-phone" name="phone" type="tel" autocomplete="tel"></div>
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
              <div class="form-field"><label class="form-label" for="es-website">Sitio Web Actual (Opcional)</label><input class="form-input" id="es-website" name="website_url" type="url" autocomplete="url" placeholder="https://ejemplo.com"></div>
              <div class="form-field"><label class="form-label" for="es-needs">Alcance del Proyecto y Necesidades *</label><textarea class="form-textarea" id="es-needs" name="message" rows="4" required></textarea></div>
              <input type="text" name="_gotcha" tabindex="-1" autocomplete="new-password" data-lpignore="true" aria-hidden="true" style="position:absolute;left:-9999px;width:1px;height:1px;opacity:0;">
              <div>
                <button class="btn btn-primary" type="submit" style="width: 100%;">Enviar Consulta de Proyecto</button>
                <p style="margin-top: var(--space-3); margin-bottom: 0; font-size: var(--text-xs); color: var(--boa-ink-muted); text-align: center;">Sus datos se envían con cifrado HTTPS de extremo a extremo a la infraestructura privada de BOA y llegan directamente a nuestro equipo de ingeniería, sin plataformas publicitarias de terceros.</p>
              </div>
            </form>
            <div class="form-status" data-form-status role="status" aria-live="polite" hidden></div>
          </div>

          <aside aria-label="Tiempo de respuesta y correos oficiales">
            <div class="desk-card" style="border-left-color: var(--boa-red); background: var(--boa-surface-alt);">
              <span class="mono-label" style="color: var(--boa-red);">TIEMPO DE RESPUESTA</span>
              <h2 style="font-size: var(--text-xl); margin-top: 0.35rem;">En 1 Día Hábil</h2>
              <p style="font-size: var(--text-sm);">Un ingeniero senior revisa directamente cada solicitud y prepara una propuesta clara y honesta. También puede usar el asistente abajo a la derecha y pulsar «Hablar con Humano».</p>
            </div>
            <div class="desk-card"><span class="mono-label" style="color: var(--boa-accent);">CONSULTAS Y DEMOS</span><h3 style="margin-top: 0.35rem;"><a href="mailto:hello@blueprintofart.com">hello@blueprintofart.com</a></h3></div>
            <div class="desk-card"><span class="mono-label" style="color: var(--boa-accent);">SOPORTE Y PUBLICACIÓN LEGAL</span><h3 style="margin-top: 0.35rem;"><a href="mailto:support@blueprintofart.com">support@blueprintofart.com</a></h3></div>
            <div class="desk-card"><span class="mono-label" style="color: var(--boa-accent);">FACTURACIÓN Y CONTRATOS</span><h3 style="margin-top: 0.35rem;"><a href="mailto:billing@blueprintofart.com">billing@blueprintofart.com</a></h3></div>
          </aside>
        </div>
      </div>
    </section>"""
    write_page("es/contact/index.html", render_shell(
        "contact",
        "Contacto y Demo Gratis | Blueprint Of Art (BOA)",
        "Solicite una demostración gratuita, propuesta escrita o revisión preliminar WCAG 2.1 AA y SEO/GEO de Blueprint Of Art (BOA). Respuesta en 1 día hábil.",
        breadcrumb_ld("Contacto y Demo Gratis", f"{DOMAIN}/es/contact/"),
        contact_body,
        extra_scripts='\n  <script src="/assets/js/contact-form.js?v=20261216" defer></script>',
        extra_css=contact_css,
    ))
    print("Generated 7 clean Spanish pages under public/es/")


if __name__ == "__main__":
    build_all()
