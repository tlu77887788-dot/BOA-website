/**
 * Blueprint Of Art (BOA) — Global Site & Inquiry Endpoint Configuration
 *
 * To activate direct backend form submission later:
 * - Formspree:
 *     endpoint: "https://formspree.io/f/YOUR_FORM_ID",
 *     provider: "formspree"
 * - Web3Forms:
 *     endpoint: "https://api.web3forms.com/submit",
 *     provider: "web3forms",
 *     web3formsAccessKey: "YOUR_ACCESS_KEY"
 *
 * When `endpoint` is empty, contact-form.js automatically provides a zero-drop
 * fallback with pre-filled `mailto:hello@blueprintofart.com` and one-click copy.
 */
(function initBoaConfig(global) {
  'use strict';

  global.BOA_CONFIG = Object.freeze({
    brand: 'Blueprint Of Art (BOA)',
    domain: 'https://blueprintofart.com',
    logoUrl: 'https://blueprintofart.com/assets/boa-logo.jpg',
    faviconUrl: 'https://blueprintofart.com/assets/logo.svg',
    emails: Object.freeze({
      sales: 'hello@blueprintofart.com',
      support: 'support@blueprintofart.com',
      billing: 'billing@blueprintofart.com',
    }),
    sla: '1 business day',
    supportedLocales: Object.freeze(['en', 'es', 'zh']),
    /**
     * Canonical route map for trilingual context-preserving navigation.
     * Pages without ES/ZH mirrors map cleanly to the locale home page.
     */
    routeMap: Object.freeze({
      home: { en: '/', es: '/es/', zh: '/zh/' },
      services: { en: '/services', es: '/es/services', zh: '/zh/services' },
      government: { en: '/government', es: '/es/government', zh: '/zh/government' },
      pricing: { en: '/pricing', es: '/es/pricing', zh: '/zh/pricing' },
      work: { en: '/work', es: '/es/work', zh: '/zh/work' },
      faq: { en: '/faq', es: '/es/faq', zh: '/zh/faq' },
      contact: { en: '/contact', es: '/es/contact', zh: '/zh/contact' },
      insights: { en: '/insights', es: '/es/', zh: '/zh/' },
      accessibility: { en: '/accessibility', es: '/es/', zh: '/zh/' },
      about: { en: '/about', es: '/es/', zh: '/zh/' },
      privacy: { en: '/privacy', es: '/es/', zh: '/zh/' },
      terms: { en: '/terms', es: '/es/', zh: '/zh/' },
    }),
    form: Object.freeze({
      endpoint: '',
      provider: 'formspree',
      web3formsAccessKey: '',
      timeoutMs: 12000,
    }),
  });
})(window);
