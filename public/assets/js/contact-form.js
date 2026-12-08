/**
 * Blueprint Of Art (BOA) — Pluggable Inquiry Form Controller
 *
 * Supports:
 * 1. Standard JSON POST to Formspree / Web3Forms once configured in site-config.js
 * 2. Zero-drop fallback (pre-filled mailto: + one-click copy inquiry summary)
 * 3. URL query prefill (?track=government&plan=super&demo=special-district)
 * 4. Accessible live-region messaging in EN / ES / ZH
 */
(function initBoaContactForm() {
  'use strict';

  var MESSAGES = {
    en: {
      sending: 'Submitting your project inquiry...',
      sentTitle: 'Inquiry received.',
      sentBody:
        'Thank you, {name} ({org}). Our engineering desk will respond within 1 business day.',
      fallbackTitle: 'Direct email dispatch ready (no lead lost).',
      fallbackBody:
        'Direct web submission is not yet connected to a backend form endpoint. Click below to open your pre-filled email to {email}, or copy your inquiry summary with one click.',
      errorTitle: 'Could not reach the form endpoint — your inquiry is preserved below.',
      errorBody:
        'Please use the pre-filled email button or copy your inquiry summary and send it to {email}.',
      openEmailBtn: 'Open Pre-Filled Email',
      copyBtn: 'Copy Inquiry Summary',
      copiedBtn: 'Copied to Clipboard',
      requiredError: 'Please complete all required fields before submitting.',
    },
    es: {
      sending: 'Enviando su consulta de proyecto...',
      sentTitle: 'Consulta recibida.',
      sentBody:
        'Gracias, {name} ({org}). Nuestro equipo de ingeniería responderá en 1 día hábil.',
      fallbackTitle: 'Envío directo por correo listo (sin perder datos).',
      fallbackBody:
        'El envío web directo aún no está conectado a un endpoint externo. Haga clic abajo para abrir el correo prellenado a {email}, o copie el resumen con un clic.',
      errorTitle: 'No se pudo conectar con el servidor — su consulta se conserva abajo.',
      errorBody:
        'Use el botón de correo prellenado o copie el resumen y envíelo a {email}.',
      openEmailBtn: 'Abrir correo prellenado',
      copyBtn: 'Copiar resumen',
      copiedBtn: 'Copiado al portapapeles',
      requiredError: 'Complete todos los campos obligatorios antes de enviar.',
    },
    zh: {
      sending: '正在提交您的项目询盘...',
      sentTitle: '询盘已收到。',
      sentBody:
        '感谢您，{name}（{org}）。我们的工程团队将在 1 个工作日内回复您。',
      fallbackTitle: '已生成直达邮件草稿（询盘内容已完整保留）。',
      fallbackBody:
        '当前尚未配置后端表单接口。请点击下方按钮拉起已填好内容的邮件发送至 {email}，或一键复制询盘摘要。',
      errorTitle: '表单接口暂时无法连接——您的填写内容已完整保留。',
      errorBody: '请点击下方按钮通过邮件发送至 {email}，或一键复制询盘摘要。',
      openEmailBtn: '打开预填邮件发送',
      copyBtn: '一键复制询盘摘要',
      copiedBtn: '已复制到剪贴板',
      requiredError: '请先填写所有必填项后再提交。',
    },
  };

  function getLocaleKey() {
    var lang = (document.documentElement.getAttribute('lang') || 'en').toLowerCase();
    if (lang.indexOf('zh') === 0) return 'zh';
    if (lang.indexOf('es') === 0) return 'es';
    return 'en';
  }

  function formatTemplate(str, vars) {
    return str.replace(/\{(\w+)\}/g, function (_, key) {
      return vars[key] !== undefined ? vars[key] : '';
    });
  }

  function prefillFromQuery(form) {
    if (typeof window.URLSearchParams === 'undefined') return;
    var params = new URLSearchParams(window.location.search);
    var track = params.get('track');
    var plan = params.get('plan');
    var demo = params.get('demo');
    var rawUrl = params.get('url');

    var trackField = form.querySelector('[name="track"]');
    if (track && trackField) {
      var opt = trackField.querySelector('option[value="' + track.replace(/"/g, '') + '"]');
      if (opt) trackField.value = track;
    }

    var planField = form.querySelector('[name="plan"]');
    if (plan && planField) {
      var planOpt = planField.querySelector('option[value="' + plan.replace(/"/g, '') + '"]');
      if (planOpt) planField.value = plan;
    }

    var websiteField = form.querySelector('[name="website"]');
    if (rawUrl && websiteField && !websiteField.value.trim()) {
      var cleaned = rawUrl.trim();
      if (cleaned && !/^https?:\/\//i.test(cleaned)) {
        cleaned = 'https://' + cleaned;
      }
      websiteField.value = cleaned;
    }

    var needsField = form.querySelector('[name="needs"]');
    if (needsField && !needsField.value.trim()) {
      if (demo) {
        needsField.value = 'Interested in a live demo similar to: ' + demo + '\n';
      } else if (rawUrl) {
        needsField.value =
          'Please include a free WCAG 2.1 AA and AI-search (GEO) readiness snapshot for ' +
          (websiteField ? websiteField.value : rawUrl.trim()) +
          '.\n';
      }
    }
  }

  function buildPayload(form) {
    var fd = new FormData(form);
    var payload = {
      name: String(fd.get('name') || '').trim(),
      organization: String(fd.get('organization') || '').trim(),
      email: String(fd.get('email') || '').trim(),
      phone: String(fd.get('phone') || '').trim(),
      website: String(fd.get('website') || '').trim(),
      track: String(fd.get('track') || 'commercial').trim(),
      plan: String(fd.get('plan') || '').trim(),
      needs: String(fd.get('needs') || '').trim(),
      pageUrl: window.location.href,
      locale: document.documentElement.getAttribute('lang') || 'en',
      submittedAt: new Date().toISOString(),
    };
    return payload;
  }

  function buildSummaryText(payload) {
    var lines = [
      'Blueprint Of Art (BOA) — Project Inquiry',
      '----------------------------------------',
      'Name: ' + payload.name,
      'Organization / District: ' + payload.organization,
      'Email: ' + payload.email,
      'Phone: ' + (payload.phone || 'N/A'),
      'Current Website: ' + (payload.website || 'N/A'),
      'Track: ' + payload.track,
      'Selected Plan: ' + (payload.plan || 'Undecided / Scope Review'),
      'Source Page: ' + payload.pageUrl,
      '',
      'Project Scope & Needs:',
      payload.needs,
    ];
    return lines.join('\n');
  }

  function buildMailtoHref(targetEmail, payload) {
    var subject =
      '[BOA Inquiry] ' +
      (payload.track === 'government' ? 'Special District / Gov' : 'Commercial') +
      ' — ' +
      payload.organization;
    var body = buildSummaryText(payload);
    return (
      'mailto:' +
      encodeURIComponent(targetEmail) +
      '?subject=' +
      encodeURIComponent(subject) +
      '&body=' +
      encodeURIComponent(body)
    );
  }

  function copyTextToClipboard(text) {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      return navigator.clipboard.writeText(text);
    }
    return new Promise(function (resolve, reject) {
      var ta = document.createElement('textarea');
      ta.value = text;
      ta.setAttribute('readonly', '');
      ta.style.position = 'fixed';
      ta.style.opacity = '0';
      document.body.appendChild(ta);
      ta.select();
      try {
        var ok = document.execCommand('copy');
        document.body.removeChild(ta);
        if (ok) resolve();
        else reject(new Error('execCommand copy failed'));
      } catch (err) {
        document.body.removeChild(ta);
        reject(err);
      }
    });
  }

  function renderStatus(statusBox, variant, title, bodyText, fallbackPayload, targetEmail, copyStrings) {
    statusBox.className = 'form-status form-status--' + variant;
    statusBox.innerHTML = '';

    var strong = document.createElement('strong');
    strong.textContent = title;
    statusBox.appendChild(strong);

    var p = document.createElement('p');
    p.style.marginTop = '0.35rem';
    p.style.marginBottom = '0';
    p.textContent = bodyText;
    statusBox.appendChild(p);

    if (fallbackPayload) {
      var actions = document.createElement('div');
      actions.className = 'form-fallback-actions';

      var mailLink = document.createElement('a');
      mailLink.className = 'btn btn-navy btn-sm';
      mailLink.href = buildMailtoHref(targetEmail, fallbackPayload);
      mailLink.textContent = copyStrings.openEmailBtn;
      actions.appendChild(mailLink);

      var copyBtn = document.createElement('button');
      copyBtn.type = 'button';
      copyBtn.className = 'btn btn-outline btn-sm';
      copyBtn.textContent = copyStrings.copyBtn;
      copyBtn.addEventListener('click', function () {
        copyTextToClipboard(buildSummaryText(fallbackPayload)).then(function () {
          copyBtn.textContent = copyStrings.copiedBtn;
        });
      });
      actions.appendChild(copyBtn);

      statusBox.appendChild(actions);
    }

    statusBox.hidden = false;
    statusBox.focus();
  }

  function submitToEndpoint(cfg, payload) {
    var bodyObj = Object.assign({}, payload);
    if (cfg.provider === 'web3forms' && cfg.web3formsAccessKey) {
      bodyObj.access_key = cfg.web3formsAccessKey;
      bodyObj.subject = 'BOA Inquiry: ' + payload.organization;
    }

    var controller = typeof AbortController !== 'undefined' ? new AbortController() : null;
    var timer = null;
    if (controller) {
      timer = setTimeout(function () {
        controller.abort();
      }, cfg.timeoutMs || 12000);
    }

    return fetch(cfg.endpoint, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        Accept: 'application/json',
      },
      body: JSON.stringify(bodyObj),
      signal: controller ? controller.signal : undefined,
    })
      .then(function (res) {
        if (timer) clearTimeout(timer);
        if (!res.ok) {
          throw new Error('HTTP ' + res.status);
        }
        return res.json().catch(function () {
          return { ok: true };
        });
      })
      .catch(function (err) {
        if (timer) clearTimeout(timer);
        throw err;
      });
  }

  function bindForm(form) {
    var statusBox = form.parentElement
      ? form.parentElement.querySelector('[data-form-status]')
      : null;
    if (!statusBox) return;

    statusBox.setAttribute('tabindex', '-1');
    prefillFromQuery(form);

    form.addEventListener('submit', function (event) {
      event.preventDefault();
      var t = MESSAGES[getLocaleKey()] || MESSAGES.en;

      if (!form.checkValidity()) {
        form.reportValidity();
        renderStatus(statusBox, 'error', t.requiredError, '', null, '', t);
        return;
      }

      var cfg = (window.BOA_CONFIG && window.BOA_CONFIG.form) || {};
      var emails = (window.BOA_CONFIG && window.BOA_CONFIG.emails) || {};
      var targetEmail = emails.sales || 'hello@blueprintofart.com';
      var payload = buildPayload(form);

      // No backend endpoint configured yet -> honest zero-drop fallback
      if (!cfg.endpoint) {
        renderStatus(
          statusBox,
          'info',
          t.fallbackTitle,
          formatTemplate(t.fallbackBody, { email: targetEmail }),
          payload,
          targetEmail,
          t
        );
        return;
      }

      var submitBtn = form.querySelector('[type="submit"]');
      if (submitBtn) submitBtn.disabled = true;
      renderStatus(statusBox, 'info', t.sending, '', null, targetEmail, t);

      submitToEndpoint(cfg, payload)
        .then(function () {
          renderStatus(
            statusBox,
            'success',
            t.sentTitle,
            formatTemplate(t.sentBody, {
              name: payload.name,
              org: payload.organization,
            }),
            null,
            targetEmail,
            t
          );
          form.reset();
        })
        .catch(function () {
          renderStatus(
            statusBox,
            'error',
            t.errorTitle,
            formatTemplate(t.errorBody, { email: targetEmail }),
            payload,
            targetEmail,
            t
          );
        })
        .finally(function () {
          if (submitBtn) submitBtn.disabled = false;
        });
    });
  }

  document.addEventListener('DOMContentLoaded', function () {
    var forms = document.querySelectorAll('[data-boa-contact-form]');
    forms.forEach(bindForm);
  });
})();
