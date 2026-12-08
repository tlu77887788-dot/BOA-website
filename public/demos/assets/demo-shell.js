/**
 * Blueprint Of Art (BOA) — Demo Preview Shell Controls
 * Handles Desktop / Mobile (390px) viewport toggle and sample interactive feedback.
 */
(function initDemoShell() {
  'use strict';

  document.addEventListener('DOMContentLoaded', function () {
    var vpButtons = document.querySelectorAll('[data-demo-vp]');
    vpButtons.forEach(function (btn) {
      btn.addEventListener('click', function () {
        var mode = btn.getAttribute('data-demo-vp');
        var isMobile = mode === 'mobile';
        document.body.classList.toggle('is-mobile-viewport', isMobile);
        vpButtons.forEach(function (b) {
          b.setAttribute('aria-pressed', String(b === btn));
        });
      });
    });

    // Sample interactive forms inside demos show non-submitting preview feedback
    var sampleForms = document.querySelectorAll('[data-demo-sample-form]');
    sampleForms.forEach(function (form) {
      form.addEventListener('submit', function (event) {
        event.preventDefault();
        var note = form.querySelector('[data-demo-sample-note]');
        if (note) {
          note.hidden = false;
          note.focus();
        }
      });
    });
  });
})();
