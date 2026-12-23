// Languages: each person picks the language they read best, on this device.
// Text is written in English in the code and looked up in DICT for the other languages;
// anything not translated yet falls back to English.

import { prefs, setPrefs } from './prefs.js';
import DICT from './i18n-dict.js';

export const LANGS = [
  { code: 'en', native: 'English', name: 'English', locale: 'en-GB' },
  { code: 'fi', native: 'Suomi', name: 'Finnish', locale: 'fi-FI' },
  { code: 'uk', native: 'Українська', name: 'Ukrainian', locale: 'uk-UA' },
  { code: 'ne', native: 'नेपाली', name: 'Nepali', locale: 'ne-NP' }
];

export const lang = () => (LANGS.some(l => l.code === prefs().lang) ? prefs().lang : 'en');
export const langInfo = (code = lang()) => LANGS.find(l => l.code === code) || LANGS[0];
export const locale = () => langInfo().locale;

// t('Open hazards: {n}', { n: 3 })
export function t(text, vars) {
  const code = lang();
  let out = (code !== 'en' && DICT[code]?.[text]) || text;
  if (vars) out = out.replace(/\{(\w+)\}/g, (m, k) => (vars[k] ?? m));
  return out;
}

export function applyLang() {
  document.documentElement.lang = lang();
}

export function setLang(code) {
  if (!LANGS.some(l => l.code === code) || code === lang()) return;
  setPrefs({ lang: code });
  applyLang();
  window.dispatchEvent(new CustomEvent('langchange', { detail: code }));
}

// Buttons for choosing a language; the click handler is the global "chooseLang" action
export const langButtons = (cls = 'lang-opt') => LANGS.map(l => `<button type="button" class="${cls} ${l.code === lang() ? 'on' : ''}" data-act="chooseLang" data-lang="${l.code}" lang="${l.code}" aria-pressed="${l.code === lang()}">
    <b>${l.native}</b>${l.native !== l.name ? `<small>${l.name}</small>` : ''}</button>`).join('');

// Opens Google Translate with the text, from its language into the reader's
export const translateUrl = (text, from) =>
  `https://translate.google.com/?sl=${encodeURIComponent(from || 'auto')}&tl=${lang()}&text=${encodeURIComponent(text)}&op=translate`;
