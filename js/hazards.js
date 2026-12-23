// Hazard reports for the main screens. They are the "Don't walk by" observations
// (without good-practice notes), with a short title and a category on top.

import * as store from './store.js';
import { esc, fmtTime, dayOf, today, addDays } from './util.js';
import { icon } from './icons.js';
import { zoneName } from './ui.js';
import { t, lang, locale } from './i18n.js';

export const CATEGORIES = [
  { key: 'electrical', en: 'Electrical', get label() { return t(this.en); }, icon: 'zap', words: ['cable', 'lead', 'electric', 'wire', 'socket', 'power'] },
  { key: 'slips', en: 'Slips and trips', get label() { return t(this.en); }, icon: 'snowflake', words: ['ice', 'slip', 'trip', 'mud', 'wet'] },
  { key: 'height', en: 'Falls from height', get label() { return t(this.en); }, icon: 'arrow-up-to-line', words: ['edge', 'scaffold', 'ladder', 'toe board', 'railing', 'hole', 'dropped', 'level'] },
  { key: 'housekeeping', en: 'Housekeeping', get label() { return t(this.en); }, icon: 'recycle', words: ['packaging', 'offcut', 'skip', 'waste', 'pallet', 'banding', 'material', 'stair', 'rebar'] },
  { key: 'vehicles', en: 'Plant and vehicles', get label() { return t(this.en); }, icon: 'tractor', words: ['truck', 'lorry', 'reversing', 'delivery', 'vehicle', 'excavator', 'forklift'] },
  { key: 'lifting', en: 'Lifting', get label() { return t(this.en); }, icon: 'anchor', words: ['beam', 'load', 'lift', 'crane'] },
  { key: 'ppe', en: 'PPE', get label() { return t(this.en); }, icon: 'hard-hat', words: ['hard hat', 'eye protection', 'gloves', 'vest', 'ppe'] },
  { key: 'fire', en: 'Fire', get label() { return t(this.en); }, icon: 'flame', words: ['fire', 'hot work', 'smoke', 'welding'] },
  { key: 'other', en: 'Other', get label() { return t(this.en); }, icon: 'triangle-exclamation-point', words: [] }
];

export const RISK = {
  high: { en: 'High Risk', enShort: 'High', get label() { return t(this.en); }, get short() { return t(this.enShort); }, color: '#e53935', cls: 'r-high' },
  medium: { en: 'Medium Risk', enShort: 'Medium', get label() { return t(this.en); }, get short() { return t(this.enShort); }, color: '#f9a825', cls: 'r-medium' },
  low: { en: 'Low Risk', enShort: 'Low', get label() { return t(this.en); }, get short() { return t(this.enShort); }, color: '#43a047', cls: 'r-low' }
};

export const STATUS = {
  open: { en: 'Open', get label() { return t(this.en); }, cls: 's-open' },
  progress: { en: 'In Progress', get label() { return t(this.en); }, cls: 's-progress' },
  closed: { en: 'Resolved', get label() { return t(this.en); }, cls: 's-resolved' }
};

export const category = o => CATEGORIES.find(c => c.key === o.category)
  || CATEGORIES.find(c => c.words.some(w => o.description?.toLowerCase().includes(w)))
  || CATEGORIES[CATEGORIES.length - 1];

// Older reports had no title: use the start of the description. A report written in
// another language than the reader's is named by its hazard type, which every language has.
export function title(o) {
  if (o.title) return o.title;
  if ((o.lang && o.lang !== lang()) || !o.description) return category(o).label;
  const first = String(o.description || 'Hazard').split(/[.,:;]| - /)[0].trim();
  return first.length > 46 ? first.slice(0, 44).replace(/\s+\S*$/, '') + '…' : first;
}

export const all = () => store.all('observations').filter(o => o.type !== 'good');
export const isOpen = o => o.status !== 'closed';
export const thisMonth = o => o.createdAt.slice(0, 7) === today().slice(0, 7);

export function when(o) {
  const day = dayOf(o.createdAt);
  if (day === today()) return t('Today, {time}', { time: fmtTime(o.createdAt) });
  if (day === addDays(today(), -1)) return t('Yesterday, {time}', { time: fmtTime(o.createdAt) });
  return `${new Date(o.createdAt).toLocaleDateString(locale(), { day: 'numeric', month: 'short' })}, ${fmtTime(o.createdAt)}`;
}

export const where = o => zoneName(o.zoneId) || t('Site');

export const riskPill = o => `<span class="pill ${RISK[o.severity]?.cls || 'r-low'}">${RISK[o.severity]?.label || RISK.low.label}</span>`;
export const statusPill = o => `<span class="pill ${STATUS[o.status].cls}">${STATUS[o.status].label}</span>`;

// A photo when there is one, otherwise the category icon on a tinted square
export function thumb(o) {
  if (o.photos?.length) return `<span class="thumb"><img data-photo="${o.photos[0]}" alt=""></span>`;
  return `<span class="thumb thumb-ic ${RISK[o.severity]?.cls || ''}">${icon(category(o).icon)}</span>`;
}

export function row(o, { status = true, place = true } = {}) {
  return `<button type="button" class="h-row" data-act="openHazard" data-id="${o.id}">
    ${thumb(o)}
    <span class="h-main">
      <b>${esc(title(o))}</b>
      ${riskPill(o)}
      ${place ? `<small>${esc(where(o))}</small>` : ''}
      <small>${when(o)}</small>
    </span>
    ${status ? statusPill(o) : ''}
    <span class="h-go">${icon('chevron-right')}</span>
  </button>`;
}
