/**
 * Blueprint Of Art (BOA) — Self-Hosted AI Q&A + Human Handoff Endpoint
 * Cloudflare Pages Function: POST /api/chat
 *
 * Modes:
 * - mode: "chat"    -> Answers visitor questions via Cloudflare Workers AI (`env.AI`)
 *                      grounded strictly in verified BOA facts, with automatic
 *                      knowledge-base fallback if Workers AI is unavailable.
 * - mode: "handoff" -> Packages the conversation transcript + prospect contact info,
 *                      persists it to `env.LEADS_KV`, and emails `hello@blueprintofart.com`
 *                      via Resend (`env.RESEND_API_KEY`) with `reply_to` set to the prospect.
 */

const ALLOWED_HOSTS = new Set([
  'blueprintofart.com',
  'www.blueprintofart.com',
  'boa-website.pages.dev',
  'localhost',
  '127.0.0.1',
]);

const EMAIL_REGEX = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;

const HUMAN_INTENT_RE =
  /(转人工|人工|真人|找客服|联系你们|人工客服|谈合作|定制报价|human|real person|live agent|talk to someone|speak to an engineer|hablar con|humano|asesor real)/i;

const SYSTEM_PROMPT = `You are the friendly, knowledgeable front-desk assistant for Blueprint Of Art (BOA), an independent web design, accessibility compliance (WCAG 2.1 AA), and managed publishing studio serving businesses and U.S. local government agencies.

Strict facts you MUST follow (never contradict or invent beyond these):
- Brand name: Blueprint Of Art (BOA). Official emails: hello@blueprintofart.com (sales/demos), support@blueprintofart.com (support/publishing), billing@blueprintofart.com (billing). Do NOT invent phone numbers, street addresses, LLC suffixes, or fake client names.
- Team & Service: Senior engineers write the code directly (no outsourcing layers). Known for deep technical craft, patient one-on-one communication, careful attention to client feedback, and 100% client ownership of domain and source code.
- Transparent Pricing (Price Locked at Signing):
  * Basic: $599 one-time + $59/mo (5-7 business days, 3-5 pages, Cloudflare SSL, baseline WCAG scan, local SEO, 1 monthly update).
  * Plus: $999 one-time + $99/mo (1-2 weeks, 6-10 pages, code-level WCAG 2.1 AA fixes, JSON-LD, monthly report, up to 3 monthly updates).
  * Pro: $1,999 one-time + $199/mo (2-3 weeks, up to 20 pages, custom multilingual subdirectories with hreflang, full WCAG evidence & quarterly re-audits, full GEO with /llms.txt, optional site AI Q&A up to 1,000 queries/mo, up to 5 monthly updates).
  * Super (Government & Special Districts): From $4,999 one-time + $499/mo (3-5 weeks, multi-department WCAG 2.1 AA portal, up to 10 newly issued accessible documents/month, Emergency Alert Banner, .gov DNS assistance, monthly board audit logs, Client BYOK supported; multi-year historical PDF archives quoted separately).
- Accurate U.S. ADA Title II Rules (DOJ April 20, 2026 Interim Final Rule, Federal Register 2026-07663):
  * State & local governments with total census population >= 50,000 (and their departments like city police or municipal courts): WCAG 2.1 AA deadline is April 26, 2027.
  * Entities with total population < 50,000 AND all independent special district governments (regardless of population): deadline is April 26, 2028.
  * Overlays/widgets: DOJ Subpart H requires the underlying web content itself to conform to WCAG 2.1 AA; in April 2025 the FTC issued a $1M final order against accessiBe (Docket C-4817) over deceptive automated compliance claims.
  * Florida §189.069 7-day advance posting applies specifically to meeting agendas; open-meeting timelines vary by state. Always remind users that BOA provides technical compliance engineering, not legal advice.

Tone & Format:
- Reply in the exact language of the user (Chinese, English, or Spanish).
- Sound natural, warm, patient, and human—no robotic buzzwords or repetitive bullet clichés.
- Keep answers clear and concise (2 to 5 sentences). If the visitor wants a custom quote, free demo, or deeper consultation, warmly invite them to click the "Talk to a Human" / "转人工" button right in the chat window.`;

function isAllowedOrigin(originOrReferer) {
  if (!originOrReferer) return true;
  try {
    const parsed = new URL(originOrReferer);
    const host = parsed.hostname.toLowerCase();
    return ALLOWED_HOSTS.has(host) || host.endsWith('.boa-website.pages.dev');
  } catch {
    return false;
  }
}

function corsHeaders(request) {
  const origin = request.headers.get('Origin') || '';
  const headers = {
    'Content-Type': 'application/json; charset=utf-8',
    'Cache-Control': 'no-store',
    Vary: 'Origin',
    'Access-Control-Allow-Methods': 'POST, OPTIONS',
    'Access-Control-Allow-Headers': 'Content-Type, Accept',
    'Access-Control-Max-Age': '86400',
  };
  if (origin && isAllowedOrigin(origin)) {
    headers['Access-Control-Allow-Origin'] = origin;
  }
  return headers;
}

function jsonResponse(request, status, payload, extra = {}) {
  return new Response(JSON.stringify(payload), {
    status,
    headers: { ...corsHeaders(request), ...extra },
  });
}

function cleanText(val, maxLen) {
  if (typeof val !== 'string') return '';
  return val
    .replace(/\r\n/g, '\n')
    .replace(/[\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F]/g, '')
    .trim()
    .slice(0, maxLen);
}

function escapeHtml(str) {
  return String(str)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;');
}

function fallbackKnowledgeReply(message, lang) {
  const m = message.toLowerCase();
  const isZh = lang === 'zh';
  const isEs = lang === 'es';

  if (HUMAN_INTENT_RE.test(message)) {
    if (isZh) {
      return {
        reply: '没问题！请直接点击上方或下方的“转接真人工程师”按钮，留下您的姓名和邮箱，我们的资深工程师会带着刚才的聊天记录直接给您发邮件，1 个工作日内耐心回复。',
        suggestHandoff: true,
      };
    }
    if (isEs) {
      return {
        reply: 'Con mucho gusto. Haga clic en «Hablar con un Ingeniero» arriba para dejar su nombre y correo: nuestro equipo recibirá el historial de esta conversación y le responderá en 1 día hábil.',
        suggestHandoff: true,
      };
    }
    return {
      reply: 'Happy to connect you directly. Click "Talk to a Human" above to leave your name and email—one of our senior engineers will receive this full chat context and reply personally within 1 business day.',
      suggestHandoff: true,
    };
  }

  if (/(price|cost|pricing|how much|plan|basic|plus|pro|super|价格|多少钱|报价|费用|套餐|precio|cuanto|costo)/i.test(m)) {
    if (isZh) {
      return {
        reply: 'BOA 采用签约锁价、无续约暗涨：商业站 Basic $599+$59/月（3–5页）、Plus $999+$99/月（6–10页含代码级无障碍）、Pro $1,999+$199/月（最多20页含多语种与GEO）；美国地方政府与特别区 Super $4,999 起+$499/月（含每月10份无障碍文档代发）。域名与源码 100% 归您所有。需要针对您的需求细算，随时点“转人工”让工程师给您出书面报价。',
        suggestHandoff: true,
      };
    }
    if (isEs) {
      return {
        reply: 'Nuestras tarifas quedan fijadas al firmar: Basic $599 + $59/mes (3–5 págs), Plus $999 + $99/mes (6–10 págs con WCAG en código), Pro $1,999 + $199/mes (hasta 20 págs, multilingüe y GEO), y Super Gobierno desde $4,999 + $499/mes (incluye 10 documentos accesibles/mes). Si desea una cotización exacta, haga clic en «Hablar con un Ingeniero».',
        suggestHandoff: true,
      };
    }
    return {
      reply: 'Our rates are locked at signing with 100% client ownership: Basic $599 + $59/mo (3–5 pages), Plus $999 + $99/mo (6–10 pages with code-level WCAG 2.1 AA), Pro $1,999 + $199/mo (up to 20 pages, multilingual & GEO), and Super Government from $4,999 + $499/mo (includes 10 newly issued accessible documents/month). Click "Talk to a Human" anytime for a written scope.',
      suggestHandoff: true,
    };
  }

  if (/(ada|wcag|2027|2028|deadline|title ii|district|government|police|court|无障碍|合规|截止|政府|特别区|特区|警察|法院|gobierno|distrito)/i.test(m)) {
    if (isZh) {
      return {
        reply: '根据美国司法部（DOJ）2026年4月20日发布的临时最终规则（IFR）：总人口达到或超过5万的州/地方政府（及其下属市警察局、市政法院）WCAG 2.1 AA 截止日为 2027年4月26日；总人口不足5万的机构以及所有美国特别区政府（不论人口）截止日为 2028年4月26日。我们在代码层完成真实无障碍修复，而非套用悬浮插件（注：以上为合规技术参考，不构成法律意见）。需要评估现有官网，欢迎点“转人工”。',
        suggestHandoff: true,
      };
    }
    if (isEs) {
      return {
        reply: 'Según la Regla Final Provisional del DOJ del 20 de abril de 2026: las entidades con 50,000+ habitantes (incluyendo policía y tribunales municipales dependientes) tienen fecha límite el 26 de abril de 2027; las menores de 50,000 habitantes y todos los distritos especiales independientes tienen hasta el 26 de abril de 2028 para cumplir WCAG 2.1 AA. Remediamos el código fuente directamente (información técnica, no asesoría legal).',
        suggestHandoff: true,
      };
    }
    return {
      reply: 'Under the DOJ April 20, 2026 Interim Final Rule, state and local governments with 50,000+ total population (and departments like city police or municipal courts) have an April 26, 2027 WCAG 2.1 AA compliance date, while entities under 50,000 and all special district governments have until April 26, 2028. We fix underlying HTML, keyboard flow, and documents directly rather than relying on overlay widgets (technical information, not legal advice).',
      suggestHandoff: true,
    };
  }

  if (/(demo|example|portfolio|showcase|案例|演示|作品|ejemplos)/i.test(m)) {
    if (isZh) {
      return {
        reply: '您可以随时访问我们的行业案例页查看 6 套可交互的概念演示站（涵盖京都烘焙餐饮、苏黎世建筑事务所、伦敦商事律所、新加坡皮肤诊所、多伦多宠物医院以及美国特别区政务门户）。如果想看为您自己业务定制的免费预览，直接点“转人工”告诉工程师即可。',
        suggestHandoff: false,
      };
    }
    if (isEs) {
      return {
        reply: 'Puede explorar seis demostraciones interactivas en nuestra página de Sectores (hospitalidad de Kioto, estudio de arquitectura en Zúrich, bufete en Londres, clínica en Singapur, veterinaria en Toronto y portal cívico). Si desea una demo gratuita para su organización, pulse «Hablar con un Ingeniero».',
        suggestHandoff: false,
      };
    }
    return {
      reply: 'You can inspect six interactive concept showcases on our Industries page—spanning Kyoto hospitality, a Zürich architectural studio, London commercial counsel, a Singapore skin clinic, Toronto veterinary care, and a U.S. civic compliance portal. Click "Talk to a Human" if you would like a custom demo built around your own site.',
      suggestHandoff: false,
    };
  }

  if (isZh) {
    return {
      reply: '您好！我可以为您解答 BOA 的建站套餐与锁价、2027/2028 ADA Title II 无障碍法规期限、SEO/GEO 优化，或介绍我们的多国概念案例库。如果您希望直接与资深工程师一对一沟通需求，随时点击上方“转人工”即可。',
      suggestHandoff: false,
    };
  }
  if (isEs) {
    return {
      reply: '¡Hola! Puedo ayudarle con precios de sitios web, fechas límite ADA Título II (2027/2028), optimización SEO/GEO o nuestras demostraciones. Si prefiere hablar directamente con un ingeniero, haga clic en «Hablar con un Ingeniero» arriba.',
      suggestHandoff: false,
    };
  }
  return {
    reply: 'Hello! I can help with BOA website pricing, the 2027/2028 ADA Title II deadlines, SEO/GEO setup, or our interactive showcase demos. Whenever you would like to speak directly with a senior engineer, just click "Talk to a Human" above.',
    suggestHandoff: false,
  };
}

async function handleChat(request, env, raw) {
  const message = cleanText(raw.message, 1000);
  const rawLang = cleanText(raw.lang || 'en', 12).toLowerCase();
  const lang = rawLang.startsWith('zh') ? 'zh' : rawLang.startsWith('es') ? 'es' : 'en';

  if (!message) {
    return jsonResponse(request, 400, { ok: false, error: 'Message is required.' });
  }

  const wantsHuman = HUMAN_INTENT_RE.test(message);

  // Build compact history (last 6 messages max)
  const history = Array.isArray(raw.history)
    ? raw.history
        .slice(-6)
        .filter((m) => m && (m.role === 'user' || m.role === 'assistant') && typeof m.content === 'string')
        .map((m) => ({ role: m.role, content: cleanText(m.content, 600) }))
    : [];

  // Primary engine: Cloudflare Workers AI binding (`env.AI`)
  let aiDiag = env && env.AI ? 'attempted' : 'no-binding';
  if (env && env.AI && typeof env.AI.run === 'function') {
    const messages = [
      { role: 'system', content: SYSTEM_PROMPT },
      ...history,
      { role: 'user', content: message },
    ];
    const models = [
      '@cf/meta/llama-3.3-70b-instruct-fp8-fast',
      '@cf/meta/llama-3.1-8b-instruct',
    ];
    for (const model of models) {
      try {
        const aiRes = await env.AI.run(model, {
          messages,
          max_tokens: 340,
          temperature: 0.3,
        });
        const rawReply =
          (aiRes && typeof aiRes.response === 'string' && aiRes.response) ||
          (aiRes && aiRes.choices && aiRes.choices[0] && aiRes.choices[0].message && aiRes.choices[0].message.content) ||
          (aiRes && typeof aiRes.result === 'string' && aiRes.result) ||
          (aiRes && aiRes.result && typeof aiRes.result.response === 'string' && aiRes.result.response) ||
          '';
        const text = cleanText(rawReply, 1800);
        if (text) {
          return jsonResponse(
            request,
            200,
            {
              ok: true,
              reply: text,
              provider: 'workers-ai',
              model,
              suggestHandoff: wantsHuman,
            },
            { 'X-BOA-AI-Status': 'ok' }
          );
        }
        aiDiag = `empty:${aiRes ? Object.keys(aiRes).slice(0, 4).join(',') : 'null'}`;
      } catch (err) {
        const errMsg = String(err && err.message ? err.message : err).slice(0, 120);
        aiDiag = `err:${errMsg.replace(/[\r\n]/g, ' ')}`;
        console.error(JSON.stringify({ event: 'boa_workers_ai_error', model, message: errMsg }));
      }
    }
  }

  // Automatic grounded knowledge-base fallback
  const fb = fallbackKnowledgeReply(message, lang);
  return jsonResponse(
    request,
    200,
    {
      ok: true,
      reply: fb.reply,
      provider: 'knowledge-base',
      suggestHandoff: fb.suggestHandoff || wantsHuman,
    },
    { 'X-BOA-AI-Status': aiDiag }
  );
}

async function handleHandoff(request, env, raw) {
  const gotcha = cleanText(raw._gotcha || '', 80);
  if (gotcha) {
    return jsonResponse(request, 200, { ok: true, id: 'accepted' });
  }

  const name = cleanText(raw.name, 120);
  const email = cleanText(raw.email, 180).toLowerCase();
  const phone = cleanText(raw.phone || '', 40);
  const note = cleanText(raw.note || '', 1500);
  const rawLang = cleanText(raw.lang || 'en', 12).toLowerCase();
  const lang = rawLang.startsWith('zh') ? 'zh' : rawLang.startsWith('es') ? 'es' : 'en';
  const pageUrl = cleanText(raw.page_url || '', 300);

  if (!name || !email || !EMAIL_REGEX.test(email)) {
    return jsonResponse(request, 400, {
      ok: false,
      error: 'Please enter your name and a valid email address.',
    });
  }

  const transcript = Array.isArray(raw.transcript)
    ? raw.transcript
        .slice(-16)
        .filter((m) => m && typeof m.content === 'string')
        .map((m) => `${m.role === 'user' ? 'Visitor' : 'Assistant'}: ${cleanText(m.content, 600)}`)
    : [];

  const submittedAt = new Date().toISOString();
  const shortCode =
    typeof crypto !== 'undefined' && typeof crypto.randomUUID === 'function'
      ? crypto.randomUUID().replace(/-/g, '').slice(0, 8)
      : Math.random().toString(36).slice(2, 10);
  const recordKey = `chat:${submittedAt}:${shortCode}`;

  const record = {
    id: recordKey,
    type: 'chat_handoff',
    submitted_at: submittedAt,
    lang,
    name,
    email,
    phone,
    note,
    page_url: pageUrl,
    transcript,
  };

  let kvSaved = false;
  let emailSent = false;

  if (env && env.LEADS_KV && typeof env.LEADS_KV.put === 'function') {
    try {
      await env.LEADS_KV.put(recordKey, JSON.stringify(record));
      kvSaved = true;
    } catch (err) {
      console.error(JSON.stringify({ event: 'boa_chat_kv_error', recordKey, message: String(err) }));
    }
  }

  if (env && env.RESEND_API_KEY) {
    try {
      const toEmail = env.CONTACT_TO_EMAIL || 'hello@blueprintofart.com';
      const fromEmail = env.CONTACT_FROM_EMAIL || 'BOA Website <onboarding@resend.dev>';
      const transcriptText = transcript.length ? transcript.join('\n') : '(No prior chat messages)';
      const subject = `[BOA Live Chat Handoff] ${name} (${lang.toUpperCase()})`;
      const text = [
        'Blueprint Of Art (BOA) — Live Chat Human Handoff Request',
        '========================================================',
        `Handoff ID: ${recordKey}`,
        `Time (UTC): ${submittedAt}`,
        `Name: ${name}`,
        `Email: ${email}`,
        `Phone: ${phone || 'N/A'}`,
        `Page: ${pageUrl || 'N/A'}`,
        '',
        'Visitor Note:',
        note || '(None)',
        '',
        'Chat Transcript:',
        transcriptText,
      ].join('\n');

      const html = `
        <div style="font-family:Inter,Arial,sans-serif;max-width:640px;margin:0 auto;color:#0f1e36;">
          <div style="padding:14px 18px;background:#0f1e36;color:#ffffff;border-radius:8px 8px 0 0;">
            <strong>Blueprint Of Art (BOA) — Live Chat Human Handoff</strong>
          </div>
          <div style="padding:18px;border:1px solid #e2e8f0;border-top:0;border-radius:0 0 8px 8px;background:#ffffff;font-size:14px;">
            <p><strong>Name:</strong> ${escapeHtml(name)}<br>
            <strong>Email:</strong> ${escapeHtml(email)}<br>
            <strong>Phone:</strong> ${escapeHtml(phone || 'N/A')}<br>
            <strong>Page:</strong> ${escapeHtml(pageUrl || 'N/A')}</p>
            <div style="margin:14px 0;padding:12px;background:#faf8f5;border-left:4px solid #b84216;">
              <strong>Visitor Note:</strong><br>${escapeHtml(note || '(None)')}
            </div>
            <div style="margin:14px 0;padding:12px;background:#f8fafc;border:1px solid #e2e8f0;white-space:pre-wrap;font-size:13px;">${escapeHtml(transcriptText)}</div>
            <p style="font-size:12px;color:#42526b;">Click Reply directly in Zoho Mail to reach ${escapeHtml(email)}.</p>
          </div>
        </div>`;

      const resendRes = await fetch('https://api.resend.com/emails', {
        method: 'POST',
        headers: {
          Authorization: `Bearer ${env.RESEND_API_KEY}`,
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          from: fromEmail,
          to: [toEmail],
          reply_to: email,
          subject,
          text,
          html,
        }),
      });
      if (resendRes.ok) emailSent = true;
    } catch (err) {
      console.error(JSON.stringify({ event: 'boa_chat_resend_error', recordKey, message: String(err) }));
    }
  }

  if (!kvSaved && !emailSent) {
    return jsonResponse(request, 503, {
      ok: false,
      fallback: true,
      error: 'Delivery backend unavailable.',
    });
  }

  return jsonResponse(request, 200, {
    ok: true,
    id: recordKey,
    stored: kvSaved,
    emailed: emailSent,
  });
}

export async function onRequestOptions(context) {
  const origin = context.request.headers.get('Origin') || '';
  if (origin && !isAllowedOrigin(origin)) {
    return jsonResponse(context.request, 403, { ok: false, error: 'Origin not allowed' });
  }
  return new Response(null, { status: 204, headers: corsHeaders(context.request) });
}

export async function onRequestPost(context) {
  const { request, env } = context;
  const origin = request.headers.get('Origin') || '';
  const referer = request.headers.get('Referer') || '';
  if (origin && !isAllowedOrigin(origin)) {
    return jsonResponse(request, 403, { ok: false, error: 'Forbidden origin' });
  }
  if (!origin && referer && !isAllowedOrigin(referer)) {
    return jsonResponse(request, 403, { ok: false, error: 'Forbidden referer' });
  }

  let raw;
  try {
    raw = await request.json();
  } catch {
    return jsonResponse(request, 400, { ok: false, error: 'Invalid JSON payload' });
  }

  if (!raw || typeof raw !== 'object' || Array.isArray(raw)) {
    return jsonResponse(request, 400, { ok: false, error: 'Invalid request body' });
  }

  if (raw.mode === 'handoff') {
    return handleHandoff(request, env, raw);
  }
  return handleChat(request, env, raw);
}

export async function onRequest(context) {
  return jsonResponse(
    context.request,
    405,
    { ok: false, error: 'Method Not Allowed' },
    { Allow: 'POST, OPTIONS' }
  );
}
