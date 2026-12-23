// Safety induction: the site rules as short picture cards, in the language the worker reads best.
// Each card is confirmed with "I understand", and the worker signs at the end. Site leads see who has done it.

import * as store from '../store.js';
import { can, ROLES } from '../auth.js';
import { esc, fmtStamp } from '../util.js';
import { icon } from '../icons.js';
import { toast, avatar } from '../ui.js';
import { t, langInfo, langButtons, lang } from '../i18n.js';

export const CARDS = [
  { icon: 'hard-hat', tone: 'amber', title: 'Wear your protective gear', text: 'Hard hat, safety boots and high-visibility clothing at all times on site. Eye protection and gloves when the work needs them.' },
  { icon: 'id-card', tone: 'blue', title: 'Carry your site ID card', text: 'Keep your photo ID card with your tax number visible. Without it you cannot work on site.' },
  { icon: 'triangle-exclamation-point', tone: 'red', title: 'Report every hazard', text: 'If you see something dangerous, tap the yellow Report button. A photo is enough. Nobody is blamed for reporting.' },
  { icon: 'arrow-up-to-line', tone: 'violet', title: 'Working at height', text: 'Never remove guardrails or covers. Use a harness where it is required. Check the scaffold tag before you climb.' },
  { icon: 'tractor', tone: 'orange', title: 'Keep away from moving machines', text: 'Stay out of the turning area of excavators and cranes. Make eye contact with the driver before you walk near.' },
  { icon: 'flame', tone: 'red', title: 'Fire and hot work', text: 'Welding, cutting and grinding only with a hot work permit. Know where the nearest fire extinguisher is.' },
  { icon: 'siren', tone: 'green', title: 'In an emergency', text: 'Call 112. Tell your supervisor. Go to the assembly point at the site entrance and wait there.' },
  { icon: 'ban', tone: 'slate', title: 'No alcohol or drugs', text: 'Coming to work under the influence is forbidden. Keep walkways clear and tidy up after your work.' }
];

export const doneFor = userId => store.all('inductions').filter(i => i.userId === userId)
  .sort((a, b) => b.createdAt.localeCompare(a.createdAt))[0] || null;

function startPage(user) {
  const done = doneFor(user.id);
  return `<section class="m-card ind-hero">
      <span class="ind-badge ${done ? 'ok' : ''}">${icon(done ? 'badge-check' : 'graduation-cap')}</span>
      <h2>${done ? t('Induction done') : t('Welcome to the site')}</h2>
      <p>${done ? t('You finished the safety induction on {date}, in {lang}.', { date: fmtStamp(done.createdAt), lang: langInfo(done.lang).native })
        : t('{n} short cards about staying safe here. Read each one and tap I understand. It takes about five minutes.', { n: CARDS.length })}</p>
      <h3 class="ind-sub">${t('Choose your language')}</h3>
      <div class="lang-grid">${langButtons()}</div>
      <button type="button" class="m-btn" data-act="indStart">${icon(done ? 'rotate-cw' : 'arrow-right')}${done ? t('Go through it again') : t('Start the induction')}</button>
    </section>
    ${can('obs.manage', user) ? teamList() : ''}`;
}

function teamList() {
  const people = store.all('users').filter(u => u.status === 'active' && ['worker', 'supervisor'].includes(u.role));
  const done = people.filter(u => doneFor(u.id)).length;
  return `<h2 class="sec-title">${t('Who has done it')}</h2>
    <p class="m-foot left">${t('{done} of {all} workers and supervisors', { done, all: people.length })}</p>
    <div class="m-card list">${people.map(u => {
      const d = doneFor(u.id);
      return `<div class="h-row static">
        ${avatar(u.name)}
        <span class="h-main"><b>${esc(u.name)}</b><small>${esc(u.title || ROLES[u.role].label)}</small></span>
        ${d ? `<span class="pill s-resolved">${t('Done')}, ${esc(langInfo(d.lang).native)}</span>` : `<span class="pill s-open">${t('Not done')}</span>`}
      </div>`;
    }).join('')}</div>`;
}

function cardPage(step) {
  const c = CARDS[step];
  return `<div class="ind-run">
    <div class="ind-prog" aria-label="${t('Card {i} of {n}', { i: step + 1, n: CARDS.length })}">
      ${CARDS.map((_, k) => `<i class="${k < step ? 'done' : k === step ? 'now' : ''}"></i>`).join('')}
    </div>
    <section class="m-card ind-card">
      <span class="ind-pic m-ic ${c.tone}">${icon(c.icon)}</span>
      <p class="ind-count">${t('Card {i} of {n}', { i: step + 1, n: CARDS.length })}</p>
      <h2>${t(c.title)}</h2>
      <p>${t(c.text)}</p>
    </section>
    <button type="button" class="m-btn" data-act="indNext">${icon('check')}${t('I understand')}</button>
    ${step ? `<button type="button" class="m-btn ghost" data-act="indBack">${icon('arrow-left')}${t('Back')}</button>` : ''}
  </div>`;
}

function signPage(user) {
  return `<form class="m-form ind-run" data-submit="indSign" novalidate>
    <section class="m-card ind-card">
      <span class="ind-pic m-ic green">${icon('signature')}</span>
      <h2>${t('Sign the induction')}</h2>
      <p>${t('You have read all {n} cards.', { n: CARDS.length })}</p>
      <label class="m-check"><input type="checkbox" name="agree" required>
        <span><b>${t('I have read and understood the site safety rules.')}</b><small>${esc(user.name)}, ${esc(langInfo().native)}</small></span></label>
    </section>
    <button type="submit" class="m-btn">${icon('badge-check')}${t('Sign')}</button>
    <button type="button" class="m-btn ghost" data-act="indBack">${icon('arrow-left')}${t('Back')}</button>
  </form>`;
}

export default {
  meta: { key: 'induction', label: 'Safety induction', icon: 'graduation-cap' },
  // #/induction is the start page, #/induction/1 to /8 the cards, #/induction/sign the last step
  render: ctx => {
    const p = ctx.route.params[0];
    if (p === 'sign') return signPage(ctx.user);
    const n = +p;
    return n >= 1 && n <= CARDS.length ? cardPage(n - 1) : startPage(ctx.user);
  },

  actions: {
    indStart: (el, ctx) => ctx.go('#/induction/1'),
    indNext: (el, ctx) => {
      const n = +ctx.route.params[0] || 0;
      ctx.go(n >= CARDS.length ? '#/induction/sign' : `#/induction/${n + 1}`);
    },
    indBack: () => history.back()
  },
  submits: {
    indSign(form, v, btn, ctx) {
      const user = ctx.user;
      btn.disabled = true;
      store.insert('inductions', { userId: user.id, name: user.name, lang: lang(), cards: CARDS.length });
      store.audit(user, 'Finished safety induction', langInfo().name);
      toast(t('Induction signed. Welcome to the team.'), 'ok', 5000);
      ctx.go('#/home');
    }
  }
};
