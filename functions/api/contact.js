/**
 * Blueprint Of Art (BOA) — Self-Hosted Same-Origin Contact API
 * Cloudflare Pages Function: POST /api/contact
 *
 * Security & Privacy:
 * - Accepts POST (and same-origin OPTIONS preflight); rejects all other methods with 405.
 * - Verifies Origin / Referer belongs to blueprintofart.com (or localhost / pages.dev preview).
 * - Silently drops bot submissions that populate the hidden honeypot field (`_gotcha`).
 * - Strictly sanitizes and bounds all input fields and validates email format.
 *
 * Dual-Insurance Delivery (Zero MX Conflict):
 * 1. Writes structured lead record to Cloudflare KV (`env.LEADS_KV`) if bound.
 * 2. Sends formatted email via Resend (`env.RESEND_API_KEY`) to `env.CONTACT_TO_EMAIL`
 *    (default: hello@blueprintofart.com) with `reply_to` set to the prospect's email.
 * 3. Returns HTTP 503 `{ ok: false, fallback: true }` if neither backend is configured yet
 *    so the frontend seamlessly falls back to pre-filled `mailto:` with zero dropped leads.
 */

const ALLOWED_HOSTS = new Set([
  'blueprintofart.com',
  'www.blueprintofart.com',
  'boa-website.pages.dev',
  'localhost',
  '127.0.0.1',
]);

const EMAIL_REGEX = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
const ALLOWED_TRACKS = new Set(['commercial', 'government']);
const ALLOWED_PLANS = new Set(['', 'basic', 'plus', 'pro', 'super']);
const ALLOWED_LANGS = new Set(['en', 'zh', 'es']);

function isAllowedOrigin(originOrReferer) {
  if (!originOrReferer) return false;
  try {
    const parsed = new URL(originOrReferer);
    const host = parsed.hostname.toLowerCase();
    if (ALLOWED_HOSTS.has(host)) return true;
    if (host.endsWith('.boa-website.pages.dev')) return true;
    return false;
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
  if (isAllowedOrigin(origin)) {
    headers['Access-Control-Allow-Origin'] = origin;
  }
  return headers;
}

function jsonResponse(request, status, payload, extraHeaders = {}) {
  return new Response(JSON.stringify(payload), {
    status,
    headers: { ...corsHeaders(request), ...extraHeaders },
  });
}

function cleanText(value, maxLen) {
  if (typeof value !== 'string') return '';
  return value
    .replace(/\r\n/g, '\n')
    .replace(/[\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F]/g, '')
    .trim()
    .slice(0, maxLen);
}

function cleanSingleLine(value, maxLen) {
  return cleanText(value, maxLen).replace(/\s+/g, ' ');
}

function escapeHtml(str) {
  return String(str)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;');
}

function generateShortCode() {
  if (typeof crypto !== 'undefined' && typeof crypto.randomUUID === 'function') {
    return crypto.randomUUID().replace(/-/g, '').slice(0, 8);
  }
  return Math.random().toString(36).slice(2, 10);
}

function buildEmailContent(lead) {
  const isZh = lead.lang === 'zh';
  const trackLabel =
    lead.track === 'government'
      ? isZh
        ? '美国特区 / 地方政府 (Government)'
        : 'Special District / Local Government'
      : isZh
        ? '商业机构 (Commercial)'
        : 'Commercial Business';

  const planLabel = lead.plan ? lead.plan.toUpperCase() : isZh ? '待定 / 需建议' : 'Undecided';
  const subject = `[BOA Lead · ${lead.track === 'government' ? 'Gov' : 'Biz'}] ${lead.organization || lead.name} (${lead.lang.toUpperCase()})`;

  const textLines = [
    isZh ? 'Blueprint Of Art (BOA) — 新官网询盘通知' : 'Blueprint Of Art (BOA) — New Website Inquiry',
    '==================================================',
    `Lead ID: ${lead.id}`,
    `Time (UTC): ${lead.submitted_at}`,
    `Language: ${lead.lang.toUpperCase()}`,
    `Name / 姓名: ${lead.name}`,
    `Organization / 机构: ${lead.organization || 'N/A'}`,
    `Email / 邮箱: ${lead.email}`,
    `Phone / 电话: ${lead.phone || 'N/A'}`,
    `Track / 赛道: ${trackLabel}`,
    `Target Plan / 意向套餐: ${planLabel}`,
    `Website URL / 现有网址: ${lead.website_url || 'N/A'}`,
    `Source Page / 来源页: ${lead.page_url || 'N/A'}`,
    `Country / 地区: ${lead.cf_country || 'N/A'}`,
    '',
    isZh ? '项目需求说明 / Project Message:' : 'Project Scope & Message:',
    lead.message,
  ];

  const rows = [
    ['Lead ID', lead.id],
    ['Submitted (UTC)', lead.submitted_at],
    ['Language', lead.lang.toUpperCase()],
    ['Name / 姓名', lead.name],
    ['Organization / 机构', lead.organization || 'N/A'],
    ['Email / 邮箱', lead.email],
    ['Phone / 电话', lead.phone || 'N/A'],
    ['Track / 赛道', trackLabel],
    ['Target Plan / 套餐', planLabel],
    ['Website URL / 网址', lead.website_url || 'N/A'],
    ['Source Page', lead.page_url || 'N/A'],
    ['Country', lead.cf_country || 'N/A'],
  ];

  const tableRowsHtml = rows
    .map(
      ([k, v]) =>
        `<tr><td style="padding:8px 12px;border:1px solid #e2e8f0;background:#f8fafc;font-weight:600;color:#0f1e36;width:180px;">${escapeHtml(k)}</td><td style="padding:8px 12px;border:1px solid #e2e8f0;color:#1e293b;">${escapeHtml(v)}</td></tr>`
    )
    .join('');

  const html = `
    <div style="font-family:Inter,Arial,sans-serif;max-width:640px;margin:0 auto;color:#0f1e36;">
      <div style="padding:16px 20px;background:#0f1e36;color:#ffffff;border-radius:8px 8px 0 0;">
        <strong style="font-size:16px;">Blueprint Of Art (BOA) — ${isZh ? '官网新询盘通知' : 'New Project Inquiry'}</strong>
      </div>
      <div style="padding:20px;border:1px solid #e2e8f0;border-top:0;border-radius:0 0 8px 8px;background:#ffffff;">
        <table style="width:100%;border-collapse:collapse;font-size:14px;">${tableRowsHtml}</table>
        <div style="margin-top:16px;padding:14px;background:#faf8f5;border-left:4px solid #0d6e64;border-radius:4px;">
          <div style="font-size:12px;font-weight:700;color:#0d6e64;text-transform:uppercase;margin-bottom:6px;">${isZh ? '项目需求详情' : 'Project Message'}</div>
          <div style="font-size:14px;line-height:1.6;white-space:pre-wrap;color:#1e293b;">${escapeHtml(lead.message)}</div>
        </div>
        <p style="margin-top:16px;font-size:12px;color:#64748b;">Tip: Click Reply directly in Zoho Mail to respond to ${escapeHtml(lead.email)}.</p>
      </div>
    </div>`;

  return { subject, text: textLines.join('\n'), html };
}

export async function onRequestOptions(context) {
  const { request } = context;
  const origin = request.headers.get('Origin') || '';
  if (origin && !isAllowedOrigin(origin)) {
    return jsonResponse(request, 403, { ok: false, error: 'Origin not allowed' });
  }
  return new Response(null, { status: 204, headers: corsHeaders(request) });
}

export async function onRequestPost(context) {
  const { request, env } = context;

  // 1. Same-origin / Referer verification
  // Allow empty Origin & Referer (some privacy browsers omit them on same-origin POST),
  // while strictly rejecting explicit foreign origins.
  const origin = request.headers.get('Origin') || '';
  const referer = request.headers.get('Referer') || '';
  if (origin && !isAllowedOrigin(origin)) {
    return jsonResponse(request, 403, { ok: false, error: 'Forbidden origin' });
  }
  if (!origin && referer && !isAllowedOrigin(referer)) {
    return jsonResponse(request, 403, { ok: false, error: 'Forbidden referer' });
  }

  // 2. Parse JSON body safely
  let raw;
  try {
    raw = await request.json();
  } catch {
    return jsonResponse(request, 400, { ok: false, error: 'Invalid JSON payload' });
  }

  if (!raw || typeof raw !== 'object' || Array.isArray(raw)) {
    return jsonResponse(request, 400, { ok: false, error: 'Invalid request body' });
  }

  // 3. Honeypot check — silently accept and discard bots
  const gotcha = cleanSingleLine(raw._gotcha, 100);
  const hpWebsite =
    typeof raw.website === 'string' && typeof raw.website_url === 'string'
      ? cleanSingleLine(raw.website, 100)
      : '';
  if (gotcha || hpWebsite) {
    return jsonResponse(request, 200, { ok: true, id: 'accepted' });
  }

  // 4. Sanitize and validate all fields
  const name = cleanSingleLine(raw.name, 120);
  const email = cleanSingleLine(raw.email, 180).toLowerCase();
  const organization = cleanSingleLine(raw.organization, 160);
  const phone = cleanSingleLine(raw.phone, 40);
  const rawTrack = cleanSingleLine(raw.track, 32).toLowerCase();
  const track = ALLOWED_TRACKS.has(rawTrack) ? rawTrack : 'commercial';
  const rawPlan = cleanSingleLine(raw.plan, 32).toLowerCase();
  const plan = ALLOWED_PLANS.has(rawPlan) ? rawPlan : '';
  const websiteUrl = cleanSingleLine(raw.website_url || raw.website || '', 300);
  const message = cleanText(raw.message || raw.needs || '', 4000);
  const rawLang = cleanSingleLine(raw.lang || raw.locale || 'en', 16).toLowerCase();
  const lang = rawLang.startsWith('zh')
    ? 'zh'
    : rawLang.startsWith('es')
      ? 'es'
      : ALLOWED_LANGS.has(rawLang)
        ? rawLang
        : 'en';
  const pageUrl = cleanSingleLine(raw.page_url || raw.pageUrl || '', 300);

  if (!name || !email || !message) {
    return jsonResponse(request, 400, {
      ok: false,
      error: 'Missing required fields (name, email, message).',
    });
  }

  if (!EMAIL_REGEX.test(email)) {
    return jsonResponse(request, 400, {
      ok: false,
      error: 'Please provide a valid email address.',
    });
  }

  const submittedAt = new Date().toISOString();
  const shortCode = generateShortCode();
  const leadKey = `lead:${submittedAt}:${shortCode}`;
  const cfCountry = (request.cf && request.cf.country) || '';

  const leadRecord = {
    id: leadKey,
    submitted_at: submittedAt,
    lang,
    name,
    organization,
    email,
    phone,
    track,
    plan,
    website_url: websiteUrl,
    message,
    page_url: pageUrl,
    cf_country: cfCountry,
  };

  const hasKv = Boolean(env && env.LEADS_KV && typeof env.LEADS_KV.put === 'function');
  const hasResend = Boolean(env && env.RESEND_API_KEY);

  // 5. If neither KV nor Resend is configured yet, return 503 with fallback: true
  if (!hasKv && !hasResend) {
    return jsonResponse(request, 503, {
      ok: false,
      fallback: true,
      error: 'Backend delivery is not configured yet.',
    });
  }

  let kvSaved = false;
  let emailSent = false;

  // Insurance 1: Cloudflare KV private lead backup
  if (hasKv) {
    try {
      await env.LEADS_KV.put(leadKey, JSON.stringify(leadRecord));
      kvSaved = true;
    } catch (err) {
      console.error(JSON.stringify({ event: 'boa_contact_kv_error', leadKey, message: String(err) }));
    }
  }

  // Insurance 2: Resend transactional notification email (zero MX conflict with Zoho)
  if (hasResend) {
    try {
      const toEmail = env.CONTACT_TO_EMAIL || 'hello@blueprintofart.com';
      const fromEmail = env.CONTACT_FROM_EMAIL || 'BOA Website <onboarding@resend.dev>';
      const content = buildEmailContent(leadRecord);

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
          subject: content.subject,
          text: content.text,
          html: content.html,
        }),
      });

      if (resendRes.ok) {
        emailSent = true;
      } else {
        const errBody = await resendRes.text().catch(() => '');
        console.error(
          JSON.stringify({
            event: 'boa_contact_resend_error',
            leadKey,
            status: resendRes.status,
            body: errBody.slice(0, 300),
          })
        );
      }
    } catch (err) {
      console.error(JSON.stringify({ event: 'boa_contact_resend_exception', leadKey, message: String(err) }));
    }
  }

  if (!kvSaved && !emailSent) {
    return jsonResponse(request, 503, {
      ok: false,
      fallback: true,
      error: 'Temporary delivery issue. Please use direct email fallback.',
    });
  }

  return jsonResponse(request, 200, {
    ok: true,
    id: leadKey,
    stored: kvSaved,
    emailed: emailSent,
  });
}

export async function onRequest(context) {
  return jsonResponse(
    context.request,
    405,
    { ok: false, error: 'Method Not Allowed' },
    { Allow: 'POST, OPTIONS' }
  );
}
