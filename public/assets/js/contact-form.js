/**
 * Blueprint Of Art (BOA) — Self-Hosted Inquiry Form Controller
 *
 * Features:
 * 1. Same-origin JSON POST to `/api/contact` (Cloudflare Pages Function)
 * 2. Automatic locale tagging (`en` / `zh` / `es`) & URL query prefill (?track=&plan=&url=&demo=)
 * 3. Seamless zero-drop fallback (`mailto:hello@blueprintofart.com` + one-click copy)
 *    whenever `/api/contact` returns `{ fallback: true }` or a network error occurs
 * 4. Accessible live-region status updates in EN / ES / ZH
 */
(function initBoaContactForm() {
  'use strict';

  var MESSAGES = {
    en: {
      sending: 'Sending your inquiry directly to BOA...',
      sentTitle: 'Inquiry received.',
      sentBody:
        'Thank you, {name} ({org}). An engineer will review your request and reply within 1 business day.',
      fallbackTitle: 'Direct email dispatch ready — nothing you typed was lost.',
      fallbackBody:
        'Our online inbox is finishing setup right now. Click below to open a pre-filled email to {email}, or copy your inquiry summary with one click.',
      errorTitle: 'Could not reach the server — your inquiry is preserved below.',
      errorBody:
        'Please use the one-click email button or copy your summary and send it directly to {email}.',
      validationTitle: 'Please check your form details.',
      openEmailBtn: 'Send via Email (Pre-Filled)',
      copyBtn: 'Copy Inquiry Summary',
      copiedBtn: 'Copied to Clipboard',
      requiredError: 'Please complete all required fields before submitting.',
      invalidEmail: 'Please enter a valid email address.',
    },
    es: {
      sending: 'Enviando su consulta directamente a BOA...',
      sentTitle: 'Consulta recibida.',
      sentBody:
        'Gracias, {name} ({org}). Un ingeniero revisará su solicitud y le responderá en 1 día hábil.',
      fallbackTitle: 'Correo directo listo — no se perdió ningún dato.',
      fallbackBody:
        'El buzón web está terminando su configuración. Haga clic abajo para abrir su correo prellenado a {email}, o copie el resumen en un clic.',
      errorTitle: 'No se pudo conectar con el servidor — su consulta sigue intacta abajo.',
      errorBody:
        'Use el botón de correo prellenado o copie el resumen y envíelo directamente a {email}.',
      validationTitle: 'Revise los campos del formulario.',
      openEmailBtn: 'Enviar por Correo (Prellenado)',
      copyBtn: 'Copiar Resumen',
      copiedBtn: 'Copiado al Portapapeles',
      requiredError: 'Complete todos los campos obligatorios antes de enviar.',
      invalidEmail: 'Ingrese una dirección de correo electrónico válida.',
    },
    zh: {
      sending: '正在将您的询盘直接发送至 BOA 服务器...',
      sentTitle: '询盘已收到。',
      sentBody:
        '感谢您，{name}（{org}）。工程师将在 1 个工作日内直接回复您的邮箱。',
      fallbackTitle: '已为您准备好直达邮件草稿（填写内容已完整保留）。',
      fallbackBody:
        '在线收件服务正在完成后台配置。请点击下方按钮一键拉起已填好内容的邮件发送至 {email}，或复制摘要发送，确保零漏单。',
      errorTitle: '网络连接暂时异常——您填写的内容已完整保留在下方。',
      errorBody:
        '请点击下方按钮一键通过邮件发送至 {email}，或复制询盘摘要直接发给我们。',
      validationTitle: '请检查表单填写内容。',
      openEmailBtn: '一键拉起邮件发送',
      copyBtn: '复制询盘摘要',
      copiedBtn: '已复制到剪贴板',
      requiredError: '请先填写所有必填项后再提交。',
      invalidEmail: '请填写有效的电子邮箱地址。',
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

    var websiteField =
      form.querySelector('[name="website_url"]') || form.querySelector('[name="website"]');
    if (rawUrl && websiteField && !websiteField.value.trim()) {
      var cleaned = rawUrl.trim();
      if (cleaned && !/^https?:\/\//i.test(cleaned)) {
        cleaned = 'https://' + cleaned;
      }
      websiteField.value = cleaned;
    }

    var needsField =
      form.querySelector('[name="message"]') || form.querySelector('[name="needs"]');
    if (needsField && !needsField.value.trim()) {
      var loc = getLocaleKey();
      if (demo) {
        if (loc === 'zh') {
          needsField.value = '希望体验类似以下行业演示站的定制方案：' + demo + '\n';
        } else if (loc === 'es') {
          needsField.value = 'Interesado en una demo en vivo similar a: ' + demo + '\n';
        } else {
          needsField.value = 'Interested in a live demo similar to: ' + demo + '\n';
        }
      } else if (rawUrl) {
        var displayUrl = websiteField ? websiteField.value : rawUrl.trim();
        if (loc === 'zh') {
          needsField.value = '请为我们的现有网站 ' + displayUrl + ' 提供一份免费 WCAG 2.1 AA 与 AI 搜索 (GEO) 体检快照。\n';
        } else if (loc === 'es') {
          needsField.value = 'Incluya una revisión gratuita de WCAG 2.1 AA y visibilidad IA (GEO) para ' + displayUrl + '.\n';
        } else {
          needsField.value =
            'Please include a free WCAG 2.1 AA and AI-search (GEO) readiness snapshot for ' +
            displayUrl +
            '.\n';
        }
      }
    }
  }

  function buildPayload(form) {
    var fd = new FormData(form);
    var lang = getLocaleKey();
    var websiteUrl = String(fd.get('website_url') || fd.get('website') || '').trim();
    var message = String(fd.get('message') || fd.get('needs') || '').trim();
    var gotcha = String(fd.get('_gotcha') || '').trim();

    return {
      name: String(fd.get('name') || '').trim(),
      organization: String(fd.get('organization') || '').trim(),
      email: String(fd.get('email') || '').trim(),
      phone: String(fd.get('phone') || '').trim(),
      track: String(fd.get('track') || 'commercial').trim(),
      plan: String(fd.get('plan') || '').trim(),
      website_url: websiteUrl,
      message: message,
      lang: lang,
      page_url: window.location.href,
      _gotcha: gotcha,
    };
  }

  function buildSummaryText(payload) {
    var lines = [
      'Blueprint Of Art (BOA) — Project Inquiry',
      '----------------------------------------',
      'Name: ' + payload.name,
      'Organization / Agency: ' + (payload.organization || 'N/A'),
      'Email: ' + payload.email,
      'Phone: ' + (payload.phone || 'N/A'),
      'Current Website: ' + (payload.website_url || 'N/A'),
      'Track: ' + payload.track,
      'Selected Plan: ' + (payload.plan || 'Undecided / Scope Review'),
      'Language: ' + payload.lang,
      'Source Page: ' + payload.page_url,
      '',
      'Project Scope & Needs:',
      payload.message,
    ];
    return lines.join('\n');
  }

  function buildMailtoHref(targetEmail, payload) {
    var subject =
      '[BOA Inquiry] ' +
      (payload.track === 'government' ? 'Local Gov / Special District' : 'Commercial') +
      ' — ' +
      (payload.organization || payload.name);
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

    if (bodyText) {
      var p = document.createElement('p');
      p.style.marginTop = '0.35rem';
      p.style.marginBottom = '0';
      p.textContent = bodyText;
      statusBox.appendChild(p);
    }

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
    var endpoint = cfg.endpoint || '/api/contact';
    var controller = typeof AbortController !== 'undefined' ? new AbortController() : null;
    var timer = null;
    if (controller) {
      timer = setTimeout(function () {
        controller.abort();
      }, cfg.timeoutMs || 12000);
    }

    return fetch(endpoint, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        Accept: 'application/json',
      },
      body: JSON.stringify(payload),
      signal: controller ? controller.signal : undefined,
    })
      .then(function (res) {
        if (timer) clearTimeout(timer);
        return res
          .json()
          .catch(function () {
            return { ok: res.ok };
          })
          .then(function (data) {
            return { status: res.status, ok: res.ok && Boolean(data && data.ok), data: data || {} };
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

      var cfg = (window.BOA_CONFIG && window.BOA_CONFIG.form) || { endpoint: '/api/contact' };
      var emails = (window.BOA_CONFIG && window.BOA_CONFIG.emails) || {};
      var targetEmail = emails.sales || 'hello@blueprintofart.com';
      var payload = buildPayload(form);

      if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(payload.email)) {
        renderStatus(statusBox, 'error', t.invalidEmail, '', null, targetEmail, t);
        return;
      }

      var submitBtn = form.querySelector('[type="submit"]');
      if (submitBtn) submitBtn.disabled = true;
      renderStatus(statusBox, 'info', t.sending, '', null, targetEmail, t);

      submitToEndpoint(cfg, payload)
        .then(function (result) {
          if (result.ok) {
            renderStatus(
              statusBox,
              'success',
              t.sentTitle,
              formatTemplate(t.sentBody, {
                name: payload.name,
                org: payload.organization || payload.email,
              }),
              null,
              targetEmail,
              t
            );
            form.reset();
            return;
          }

          if (result.data && result.data.fallback) {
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

          if (result.status === 400) {
            renderStatus(
              statusBox,
              'error',
              t.validationTitle,
              result.data.error || t.requiredError,
              null,
              targetEmail,
              t
            );
            return;
          }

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
