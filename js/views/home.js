// Home: how the site is doing right now, then the main menu.

import * as store from '../store.js';
import * as H from '../hazards.js';
import * as C from '../checklists.js';
import { can, currentUser } from '../auth.js';
import { esc, today, dayOf } from '../util.js';
import { icon } from '../icons.js';
import { t, langInfo, locale } from '../i18n.js';
import { doneFor } from './induction.js';

// Report Hazard is not a tile: the status panel, the bottom bar and the header all carry it
const ITEMS = [
  { href: '#/overview', icon: 'layout-dashboard', tone: 'navy', title: 'Dashboard', desc: 'Totals and latest reports' },
  { href: '#/hazards', icon: 'clipboard-list', tone: 'amber', title: 'View Reports', desc: 'Every reported hazard' },
  { href: '#/inspections', icon: 'clipboard-check', tone: 'blue', title: 'Inspections', desc: 'Scaffold, PPE and more' },
  { href: '#/sitemap', icon: 'map-pin', tone: 'green', title: 'Site Map', desc: 'Hazards on the site plan' },
  { href: '#/stats', icon: 'chart-column', tone: 'teal', title: 'Statistics', desc: 'Trends and categories' },
  { href: '#/settings', icon: 'settings', tone: 'slate', title: 'Settings', desc: 'Profile and app options' }
];

const ORDER = { high: 0, medium: 1, low: 2 };

// The open hazards that most need someone: highest risk first, then newest
function attention() {
  const list = H.all().filter(H.isOpen)
    .sort((a, b) => (ORDER[a.severity] ?? 3) - (ORDER[b.severity] ?? 3) || b.createdAt.localeCompare(a.createdAt))
    .slice(0, 3);
  if (!list.length) return '';
  return `<div class="m-head"><h2>${t('Needs attention')}</h2><a href="#/hazards/open">${t('All open')}</a></div>
    <div class="m-card list">${list.map(o => H.row(o, { status: false })).join('')}</div>`;
}

function greeting() {
  const h = new Date().getHours();
  return t(h < 5 ? 'Working late' : h < 12 ? 'Good morning' : h < 18 ? 'Good afternoon' : 'Good evening');
}

function status() {
  C.ensureDemo();
  const open = H.all().filter(o => o.status !== 'closed');
  const high = open.filter(o => o.severity === 'high').length;
  const inspToday = C.all().filter(i => dayOf(i.createdAt) === today()).length;
  const s = store.settings();
  const level = high ? 'alert' : open.length ? 'watch' : 'clear';
  const line = high ? t('High-risk hazards needing action: {n}', { n: high })
    : open.length ? t('Open hazards: {n}. None are high risk.', { n: open.length }) : t('No open hazards. Keep it that way.');
  return `<section class="hero hero-${level}">
    <div class="hero-top">
      <div><p class="hero-hi">${greeting()}, ${esc(currentUser().name.split(' ')[0])}</p>
        <p class="hero-site">${esc(s.siteName)}</p></div>
      <div class="hero-side">
        <time class="hero-date">${new Date().toLocaleDateString(locale(), { weekday: 'short', day: 'numeric', month: 'short' })}</time>
        <button type="button" class="lang-chip" data-act="pickLang" aria-label="${t('Language')}: ${langInfo().native}">${icon('languages')}${langInfo().native}</button>
      </div>
    </div>
    <p class="hero-line"><span class="hero-dot"></span>${line}</p>
    <div class="hero-facts">
      <a href="#/hazards/open"><b>${open.length}</b><small>${t('Open')}</small></a>
      <a href="#/hazards/open"><b>${high}</b><small>${t('High risk')}</small></a>
      <a href="#/inspections"><b>${inspToday}</b><small>${t('Inspected today')}</small></a>
    </div>
    ${can('obs.create') ? `<a class="hero-cta" href="#/report">${icon('triangle-exclamation-point')}${t('Report a hazard')}</a>` : ''}
  </section>`;
}

// New people start here; once it is signed it shrinks to a quiet reminder of when
function inductionCard(user) {
  const done = doneFor(user.id);
  return `<a class="ind-tile ${done ? 'done' : ''}" href="#/induction">
    <span class="m-ic ${done ? 'green' : 'amber'}">${icon(done ? 'badge-check' : 'graduation-cap')}</span>
    <span class="m-text"><b>${done ? t('Safety induction done') : t('Start your safety induction')}</b>
      <small>${done ? t('Read the site rules again in any language') : t('Site rules in your own language. About five minutes.')}</small></span>
    <span class="m-go">${icon('chevron-right')}</span></a>`;
}

export default {
  meta: { key: 'home', label: 'SiteGuard', icon: 'shield-check', home: true },
  render: ctx => `${status()}
    ${inductionCard(ctx.user)}
    <nav class="tiles" aria-label="${t('Main menu')}">${ITEMS.map(i => `
      <a class="tile" href="${i.href}">
        <span class="m-ic ${i.tone}">${icon(i.icon)}</span>
        <b>${t(i.title)}</b><small>${t(i.desc)}</small>
      </a>`).join('')}</nav>
    ${attention()}`
};
