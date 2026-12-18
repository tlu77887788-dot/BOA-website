/**
 * Blueprint Of Art (BOA) — Progressive Enhancement UI Controls
 * Zero external dependencies. All core content renders statically in HTML.
 */
(function initBoaSite() {
  'use strict';

  function initMobileNav() {
    var toggle = document.querySelector('[data-nav-toggle]');
    var drawer = document.querySelector('[data-mobile-nav]');
    if (!toggle || !drawer) return;

    function setOpen(open) {
      toggle.setAttribute('aria-expanded', String(open));
      drawer.hidden = !open;
    }

    toggle.addEventListener('click', function () {
      var isOpen = toggle.getAttribute('aria-expanded') === 'true';
      setOpen(!isOpen);
    });

    document.addEventListener('keydown', function (event) {
      if (event.key === 'Escape' && toggle.getAttribute('aria-expanded') === 'true') {
        setOpen(false);
        toggle.focus();
      }
    });

    drawer.addEventListener('click', function (event) {
      if (event.target.closest('a')) {
        setOpen(false);
      }
    });
  }

  function initReadingAids() {
    var buttons = document.querySelectorAll('[data-a11y-toggle]');
    if (!buttons.length) return;

    var STORAGE_PREFIX = 'boa_a11y_';
    var root = document.documentElement;

    buttons.forEach(function (btn) {
      var mode = btn.getAttribute('data-a11y-toggle');
      var cls = mode === 'high-contrast' ? 'boa-high-contrast' : 'boa-text-lg';
      var saved = false;
      try {
        saved = window.localStorage.getItem(STORAGE_PREFIX + mode) === '1';
      } catch (err) {
        saved = false;
      }

      if (saved) {
        root.classList.add(cls);
        btn.setAttribute('aria-pressed', 'true');
      }

      btn.addEventListener('click', function () {
        var next = !root.classList.contains(cls);
        root.classList.toggle(cls, next);
        btn.setAttribute('aria-pressed', String(next));
        try {
          window.localStorage.setItem(STORAGE_PREFIX + mode, next ? '1' : '0');
        } catch (err) {
          // Ignore storage restrictions
        }
      });
    });
  }

  function initFaqFilters() {
    var container = document.querySelector('[data-faq-root]');
    if (!container) return;

    var buttons = container.querySelectorAll('[data-faq-filter]');
    var items = container.querySelectorAll('[data-faq-item]');
    var countEl = container.querySelector('[data-faq-count]');
    if (!buttons.length || !items.length) return;

    function applyFilter(category) {
      var visible = 0;
      items.forEach(function (item) {
        var itemCat = item.getAttribute('data-faq-category') || '';
        var match = category === 'all' || itemCat === category;
        item.hidden = !match;
        if (match) visible += 1;
      });

      buttons.forEach(function (btn) {
        var isSelected = btn.getAttribute('data-faq-filter') === category;
        btn.setAttribute('aria-pressed', String(isSelected));
      });

      if (countEl) {
        var template = countEl.getAttribute('data-count-template') || 'Showing {count} questions';
        countEl.textContent = template.replace('{count}', String(visible));
      }
    }

    buttons.forEach(function (btn) {
      btn.addEventListener('click', function () {
        applyFilter(btn.getAttribute('data-faq-filter') || 'all');
      });
    });
  }

  function initPricingTabs() {
    var tabList = document.querySelector('[data-pricing-tabs]');
    if (!tabList) return;

    var tabs = Array.prototype.slice.call(tabList.querySelectorAll('[role="tab"]'));
    if (!tabs.length) return;

    function activateTab(tab, updateHash) {
      tabs.forEach(function (t) {
        var selected = t === tab;
        t.setAttribute('aria-selected', String(selected));
        t.setAttribute('tabindex', selected ? '0' : '-1');
        var panelId = t.getAttribute('aria-controls');
        var panel = panelId ? document.getElementById(panelId) : null;
        if (panel) {
          panel.hidden = !selected;
        }
      });

      if (updateHash) {
        var track = tab.getAttribute('data-track');
        if (track && window.history && window.history.replaceState) {
          window.history.replaceState(null, '', '#' + track);
        }
      }
    }

    tabs.forEach(function (tab, index) {
      tab.addEventListener('click', function () {
        activateTab(tab, true);
      });

      tab.addEventListener('keydown', function (event) {
        var targetIndex = null;
        if (event.key === 'ArrowRight') {
          targetIndex = (index + 1) % tabs.length;
        } else if (event.key === 'ArrowLeft') {
          targetIndex = (index - 1 + tabs.length) % tabs.length;
        } else if (event.key === 'Home') {
          targetIndex = 0;
        } else if (event.key === 'End') {
          targetIndex = tabs.length - 1;
        }
        if (targetIndex !== null) {
          event.preventDefault();
          activateTab(tabs[targetIndex], true);
          tabs[targetIndex].focus();
        }
      });
    });

    // Respect URL hash (#commercial or #government) on initial load
    var hash = (window.location.hash || '').replace('#', '').toLowerCase();
    if (hash) {
      var matching = tabs.find(function (t) {
        return (t.getAttribute('data-track') || '').toLowerCase() === hash;
      });
      if (matching) {
        activateTab(matching, false);
      }
    }
  }

  function initAdaCountdown() {
    var nodes = document.querySelectorAll('[data-ada-countdown]');
    if (!nodes.length) return;

    var deadline = Date.UTC(2028, 3, 26); // April 26, 2028
    var now = Date.now();
    var diffDays = Math.max(0, Math.ceil((deadline - now) / 86400000));

    nodes.forEach(function (node) {
      var tpl = node.getAttribute('data-template') || '{days} days remaining';
      node.textContent = tpl.replace('{days}', diffDays.toLocaleString('en-US'));
    });
  }

  function initLocalePreference() {
    var links = document.querySelectorAll('.lang-switch__link[data-locale]');
    links.forEach(function (link) {
      link.addEventListener('click', function () {
        var locale = link.getAttribute('data-locale');
        if (!locale) return;
        try {
          window.localStorage.setItem('boa_locale', locale);
        } catch (err) {
          // Ignore storage restrictions
        }
      });
    });
  }

  function initGeoTabs() {
    var tabLists = document.querySelectorAll('[data-geo-tabs]');
    tabLists.forEach(function (tabList) {
      var tabs = Array.prototype.slice.call(tabList.querySelectorAll('[role="tab"]'));
      if (!tabs.length) return;

      function selectTab(tab) {
        tabs.forEach(function (t) {
          var active = t === tab;
          t.setAttribute('aria-selected', String(active));
          t.setAttribute('tabindex', active ? '0' : '-1');
          var panelId = t.getAttribute('aria-controls');
          var panel = panelId ? document.getElementById(panelId) : null;
          if (panel) panel.hidden = !active;
        });
      }

      tabs.forEach(function (tab, index) {
        tab.addEventListener('click', function () {
          selectTab(tab);
        });
        tab.addEventListener('keydown', function (event) {
          var nextIdx = null;
          if (event.key === 'ArrowDown' || event.key === 'ArrowRight') {
            nextIdx = (index + 1) % tabs.length;
          } else if (event.key === 'ArrowUp' || event.key === 'ArrowLeft') {
            nextIdx = (index - 1 + tabs.length) % tabs.length;
          } else if (event.key === 'Home') {
            nextIdx = 0;
          } else if (event.key === 'End') {
            nextIdx = tabs.length - 1;
          }
          if (nextIdx !== null) {
            event.preventDefault();
            selectTab(tabs[nextIdx]);
            tabs[nextIdx].focus();
          }
        });
      });
    });
  }

  function initUrlAuditForms() {
    var forms = document.querySelectorAll('[data-url-audit-form]');
    forms.forEach(function (form) {
      form.addEventListener('submit', function (event) {
        event.preventDefault();
        var input = form.querySelector('input[name="url"]');
        var raw = input ? input.value.trim() : '';
        var base = form.getAttribute('action') || '/contact';
        if (!raw) {
          window.location.href = base;
          return;
        }
        window.location.href = base + '?url=' + encodeURIComponent(raw);
      });
    });
  }

  function initNavDropdowns() {
    var dropdowns = Array.prototype.slice.call(document.querySelectorAll('.nav-dropdown'));
    if (!dropdowns.length) return;

    function closeAll(except) {
      dropdowns.forEach(function (dd) {
        if (dd === except) return;
        dd.removeAttribute('data-open');
        var btn = dd.querySelector('.nav-dropdown__trigger');
        if (btn) btn.setAttribute('aria-expanded', 'false');
      });
    }

    dropdowns.forEach(function (dd) {
      var trigger = dd.querySelector('.nav-dropdown__trigger');
      if (!trigger) return;

      trigger.addEventListener('click', function (event) {
        event.stopPropagation();
        var isOpen = dd.getAttribute('data-open') === 'true';
        closeAll(dd);
        if (isOpen) {
          dd.removeAttribute('data-open');
          trigger.setAttribute('aria-expanded', 'false');
        } else {
          dd.setAttribute('data-open', 'true');
          trigger.setAttribute('aria-expanded', 'true');
        }
      });

      dd.addEventListener('keydown', function (event) {
        if (event.key === 'Escape') {
          dd.removeAttribute('data-open');
          trigger.setAttribute('aria-expanded', 'false');
          trigger.focus();
        }
      });
    });

    document.addEventListener('click', function (event) {
      if (!event.target.closest('.nav-dropdown')) {
        closeAll(null);
      }
    });
  }

  function initHeroShowcase() {
    var roots = document.querySelectorAll('[data-hero-showcase], [data-tab-group]');
    roots.forEach(function (root) {
      var tabs = Array.prototype.slice.call(root.querySelectorAll('[role="tab"]'));
      if (!tabs.length) return;

      function activate(tab) {
        tabs.forEach(function (t) {
          var on = t === tab;
          t.setAttribute('aria-selected', String(on));
          t.setAttribute('tabindex', on ? '0' : '-1');
          var pid = t.getAttribute('aria-controls');
          var pane = pid ? document.getElementById(pid) : null;
          if (pane) pane.hidden = !on;
        });
      }

      tabs.forEach(function (tab, idx) {
        tab.addEventListener('click', function () {
          activate(tab);
        });
        tab.addEventListener('keydown', function (event) {
          var next = null;
          if (event.key === 'ArrowRight') next = (idx + 1) % tabs.length;
          else if (event.key === 'ArrowLeft') next = (idx - 1 + tabs.length) % tabs.length;
          else if (event.key === 'Home') next = 0;
          else if (event.key === 'End') next = tabs.length - 1;
          if (next !== null) {
            event.preventDefault();
            activate(tabs[next]);
            tabs[next].focus();
          }
        });
      });
    });
  }

  function initAll() {
    initMobileNav();
    initNavDropdowns();
    initHeroShowcase();
    initReadingAids();
    initFaqFilters();
    initPricingTabs();
    initGeoTabs();
    initUrlAuditForms();
    initAdaCountdown();
    initLocalePreference();
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initAll);
  } else {
    initAll();
  }
})();
