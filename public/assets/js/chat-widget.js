/**
 * Blueprint Of Art (BOA) — Accessible AI Q&A + Human Handoff Widget
 * Auto-localized (EN / ZH / ES), keyboard accessible (Tab / Esc), WCAG 2.1 AA contrast.
 */
(function initBoaChatWidget() {
  'use strict';

  var COPY = {
    en: {
      fab: 'Ask BOA · Live Help',
      title: 'BOA Assistant',
      sub: 'AI answers · Switch to a human engineer anytime',
      handoffTop: 'Talk to a Human',
      closeLabel: 'Close assistant',
      welcome:
        'Hi! Ask me about BOA website pricing, the 2027/2028 ADA Title II deadlines, SEO/GEO, or our concept demos—or click "Talk to a Human" anytime to reach an engineer directly.',
      chips: [
        'How much does a website cost?',
        '2027 / 2028 ADA Title II dates?',
        'Can I see demo sites?',
        'Talk to a human engineer',
      ],
      placeholder: 'Type your question...',
      send: 'Send',
      thinking: 'Checking...',
      handoffHeading: 'Connect Directly with a BOA Engineer',
      handoffSub: 'Leave your name and email—we will receive this chat history and reply within 1 business day.',
      namePh: 'Your Name *',
      emailPh: 'Email Address *',
      phonePh: 'Phone (Optional)',
      notePh: 'Anything else to add? (Optional)',
      handoffSubmit: 'Send to Human Engineer',
      handoffCancel: 'Back to Chat',
      handoffSending: 'Sending to our engineering team...',
      handoffOk:
        'Received! Your conversation and contact details have been sent directly to our engineers. Expect a personal reply within 1 business day.',
      handoffErr:
        'Could not send automatically—please email hello@blueprintofart.com and we will respond promptly.',
      handoffValidate: 'Please enter your name and a valid email address.',
    },
    zh: {
      fab: '在线咨询 · AI / 人工',
      title: 'BOA 在线助手',
      sub: 'AI 即时问答 · 随时一键转接真人工程师',
      handoffTop: '转人工',
      closeLabel: '关闭咨询窗口',
      welcome:
        '您好！欢迎咨询 BOA 网站定制、签约锁价、2027/2028 ADA Title II 合规或案例演示。如需一对一沟通方案，随时点右上角“转人工”，我们的资深工程师会直接联系您。',
      chips: [
        '建站和月度维护怎么收费？',
        '2027 / 2028 ADA 合规截止日？',
        '有哪些行业概念演示站？',
        '直接转接真人工程师',
      ],
      placeholder: '请输入您的问题...',
      send: '发送',
      thinking: '正在回复...',
      handoffHeading: '转接 BOA 资深工程师',
      handoffSub: '留下您的称呼和邮箱，系统会把刚才的聊天记录一并转给工程师，1 个工作日内耐心回复。',
      namePh: '您的称呼 *',
      emailPh: '联系邮箱 *',
      phonePh: '联系电话（选填）',
      notePh: '补充需求说明（选填）',
      handoffSubmit: '提交并转接人工',
      handoffCancel: '返回对话',
      handoffSending: '正在转交给工程师...',
      handoffOk: '已收到！您的联系方式与聊天记录已发送给 BOA 工程师团队，我们会在 1 个工作日内直接邮件回复您。',
      handoffErr: '暂时无法自动发送，请直接发邮件至 hello@blueprintofart.com，我们会尽快回复。',
      handoffValidate: '请填写您的称呼和有效邮箱地址。',
    },
    es: {
      fab: 'Ayuda · IA / Humano',
      title: 'Asistente BOA',
      sub: 'Respuestas IA · Pase con un ingeniero cuando quiera',
      handoffTop: 'Hablar con Humano',
      closeLabel: 'Cerrar asistente',
      welcome:
        '¡Hola! Pregúnteme sobre precios, plazos ADA Título II (2027/2028), SEO/GEO o nuestras demos. Cuando prefiera atención directa, pulse «Hablar con Humano» arriba.',
      chips: [
        '¿Cuánto cuesta un sitio web?',
        '¿Plazos ADA Título II 2027/2028?',
        '¿Puedo ver demos por sector?',
        'Hablar con un ingeniero',
      ],
      placeholder: 'Escriba su pregunta...',
      send: 'Enviar',
      thinking: 'Consultando...',
      handoffHeading: 'Hablar Directamente con un Ingeniero',
      handoffSub: 'Deje su nombre y correo: recibiremos esta conversación y responderemos en 1 día hábil.',
      namePh: 'Su Nombre *',
      emailPh: 'Correo Electrónico *',
      phonePh: 'Teléfono (Opcional)',
      notePh: '¿Algo más que agregar? (Opcional)',
      handoffSubmit: 'Enviar a un Ingeniero',
      handoffCancel: 'Volver al Chat',
      handoffSending: 'Enviando al equipo técnico...',
      handoffOk: '¡Recibido! Enviamos su historial y contacto al equipo de BOA. Responderemos en 1 día hábil.',
      handoffErr: 'No se pudo enviar ahora; escríbanos directo a hello@blueprintofart.com.',
      handoffValidate: 'Ingrese su nombre y un correo válido.',
    },
  };

  function getLocale() {
    var lang = (document.documentElement.getAttribute('lang') || 'en').toLowerCase();
    if (lang.indexOf('zh') === 0) return 'zh';
    if (lang.indexOf('es') === 0) return 'es';
    return 'en';
  }

  function mount() {
    if (document.querySelector('.boa-chat-root')) return;
    var loc = getLocale();
    var t = COPY[loc] || COPY.en;
    var history = [];

    var root = document.createElement('div');
    root.className = 'boa-chat-root';

    var fab = document.createElement('button');
    fab.type = 'button';
    fab.className = 'boa-chat-fab';
    fab.setAttribute('aria-expanded', 'false');
    fab.setAttribute('aria-controls', 'boa-chat-panel');
    fab.innerHTML = '<span class="boa-chat-fab__dot" aria-hidden="true"></span><span>' + t.fab + '</span>';

    var panel = document.createElement('section');
    panel.id = 'boa-chat-panel';
    panel.className = 'boa-chat-panel';
    panel.setAttribute('role', 'dialog');
    panel.setAttribute('aria-label', t.title);
    panel.hidden = true;

    panel.innerHTML =
      '<div class="boa-chat-head">' +
      '  <div><span class="boa-chat-head__title">' + t.title + '</span><span class="boa-chat-head__sub">' + t.sub + '</span></div>' +
      '  <div class="boa-chat-head__actions">' +
      '    <button type="button" class="boa-chat-handoff-top" data-chat-handoff-open>' + t.handoffTop + '</button>' +
      '    <button type="button" class="boa-chat-close" data-chat-close aria-label="' + t.closeLabel + '">&times;</button>' +
      '  </div>' +
      '</div>' +
      '<div class="boa-chat-messages" data-chat-log role="log" aria-live="polite"></div>' +
      '<div class="boa-chat-chips" data-chat-chips></div>' +
      '<div class="boa-chat-handoff-box" data-chat-handoff hidden>' +
      '  <strong style="font-size:0.9rem;color:var(--boa-navy);">' + t.handoffHeading + '</strong>' +
      '  <span style="font-size:0.78rem;color:var(--boa-ink-muted);">' + t.handoffSub + '</span>' +
      '  <input type="text" data-hf-name autocomplete="name" placeholder="' + t.namePh + '" aria-label="' + t.namePh + '">' +
      '  <input type="email" data-hf-email autocomplete="email" placeholder="' + t.emailPh + '" aria-label="' + t.emailPh + '">' +
      '  <input type="tel" data-hf-phone autocomplete="tel" placeholder="' + t.phonePh + '" aria-label="' + t.phonePh + '">' +
      '  <textarea rows="2" data-hf-note placeholder="' + t.notePh + '" aria-label="' + t.notePh + '"></textarea>' +
      '  <input type="text" data-hf-gotcha tabindex="-1" autocomplete="new-password" aria-hidden="true" style="position:absolute;left:-9999px;width:1px;height:1px;opacity:0;">' +
      '  <div style="display:flex;gap:0.5rem;">' +
      '    <button type="button" class="btn btn-primary btn-sm" style="flex:1;" data-hf-submit>' + t.handoffSubmit + '</button>' +
      '    <button type="button" class="btn btn-outline btn-sm" data-hf-cancel>' + t.handoffCancel + '</button>' +
      '  </div>' +
      '  <div data-hf-status style="font-size:0.8rem;color:var(--boa-accent);font-weight:600;" aria-live="polite"></div>' +
      '</div>' +
      '<form class="boa-chat-form" data-chat-form>' +
      '  <input class="boa-chat-input" type="text" data-chat-input placeholder="' + t.placeholder + '" aria-label="' + t.placeholder + '" maxlength="1000" required>' +
      '  <button class="boa-chat-send" type="submit">' + t.send + '</button>' +
      '</form>';

    root.appendChild(panel);
    root.appendChild(fab);
    document.body.appendChild(root);

    var logEl = panel.querySelector('[data-chat-log]');
    var chipsEl = panel.querySelector('[data-chat-chips]');
    var formEl = panel.querySelector('[data-chat-form]');
    var inputEl = panel.querySelector('[data-chat-input]');
    var handoffEl = panel.querySelector('[data-chat-handoff]');
    var hfStatus = panel.querySelector('[data-hf-status]');

    function appendMsg(role, text, showHandoffBtn) {
      var div = document.createElement('div');
      div.className = 'boa-chat-msg boa-chat-msg--' + (role === 'user' ? 'user' : 'bot');
      div.textContent = text;
      if (showHandoffBtn) {
        var wrap = document.createElement('div');
        wrap.style.marginTop = '0.55rem';
        var b = document.createElement('button');
        b.type = 'button';
        b.className = 'btn btn-navy btn-sm';
        b.textContent = t.handoffTop;
        b.addEventListener('click', openHandoff);
        wrap.appendChild(b);
        div.appendChild(wrap);
      }
      logEl.appendChild(div);
      logEl.scrollTop = logEl.scrollHeight;
      return div;
    }

    function openHandoff() {
      handoffEl.hidden = false;
      formEl.hidden = true;
      chipsEl.hidden = true;
      hfStatus.textContent = '';
      var n = panel.querySelector('[data-hf-name]');
      if (n) n.focus();
    }

    function closeHandoff() {
      handoffEl.hidden = true;
      formEl.hidden = false;
      chipsEl.hidden = false;
      inputEl.focus();
    }

    function setOpen(open) {
      panel.hidden = !open;
      fab.setAttribute('aria-expanded', String(open));
      if (open) {
        inputEl.focus();
      } else {
        fab.focus();
      }
    }

    appendMsg('assistant', t.welcome, false);

    t.chips.forEach(function (chipText, idx) {
      var btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'boa-chat-chip';
      btn.textContent = chipText;
      btn.addEventListener('click', function () {
        if (idx === t.chips.length - 1) {
          openHandoff();
        } else {
          sendQuestion(chipText);
        }
      });
      chipsEl.appendChild(btn);
    });

    function sendQuestion(text) {
      var q = text.trim();
      if (!q) return;
      appendMsg('user', q, false);
      history.push({ role: 'user', content: q });
      var pending = appendMsg('assistant', t.thinking, false);

      fetch('/api/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
        body: JSON.stringify({
          mode: 'chat',
          message: q,
          lang: loc,
          history: history.slice(-6),
        }),
      })
        .then(function (r) {
          return r.json();
        })
        .then(function (data) {
          pending.remove();
          var reply = (data && data.reply) || t.handoffErr;
          history.push({ role: 'assistant', content: reply });
          appendMsg('assistant', reply, Boolean(data && data.suggestHandoff));
        })
        .catch(function () {
          pending.remove();
          appendMsg('assistant', t.handoffErr, true);
        });
    }

    fab.addEventListener('click', function () {
      setOpen(panel.hidden);
    });
    panel.querySelector('[data-chat-close]').addEventListener('click', function () {
      setOpen(false);
    });
    panel.querySelector('[data-chat-handoff-open]').addEventListener('click', openHandoff);
    panel.querySelector('[data-hf-cancel]').addEventListener('click', closeHandoff);

    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && !panel.hidden) {
        setOpen(false);
      }
    });

    formEl.addEventListener('submit', function (e) {
      e.preventDefault();
      var val = inputEl.value;
      inputEl.value = '';
      sendQuestion(val);
    });

    panel.querySelector('[data-hf-submit]').addEventListener('click', function () {
      var name = panel.querySelector('[data-hf-name]').value.trim();
      var email = panel.querySelector('[data-hf-email]').value.trim();
      var phone = panel.querySelector('[data-hf-phone]').value.trim();
      var note = panel.querySelector('[data-hf-note]').value.trim();
      var gotcha = panel.querySelector('[data-hf-gotcha]').value.trim();

      if (!name || !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) {
        hfStatus.style.color = 'var(--boa-red)';
        hfStatus.textContent = t.handoffValidate;
        return;
      }

      hfStatus.style.color = 'var(--boa-navy)';
      hfStatus.textContent = t.handoffSending;

      fetch('/api/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
        body: JSON.stringify({
          mode: 'handoff',
          name: name,
          email: email,
          phone: phone,
          note: note,
          lang: loc,
          page_url: window.location.href,
          transcript: history.slice(-16),
          _gotcha: gotcha,
        }),
      })
        .then(function (r) {
          return r.json().then(function (d) {
            return { ok: r.ok && d && d.ok, data: d };
          });
        })
        .then(function (res) {
          if (res.ok) {
            hfStatus.style.color = 'var(--boa-accent)';
            hfStatus.textContent = t.handoffOk;
            appendMsg('assistant', t.handoffOk, false);
            setTimeout(closeHandoff, 1800);
          } else {
            hfStatus.style.color = 'var(--boa-red)';
            hfStatus.textContent = t.handoffErr;
          }
        })
        .catch(function () {
          hfStatus.style.color = 'var(--boa-red)';
          hfStatus.textContent = t.handoffErr;
        });
    });
  }

  document.addEventListener('DOMContentLoaded', mount);
})();
