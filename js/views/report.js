// Report Hazard: picture-first, so anyone can report in under a minute whatever language they read.
// Tap what kind of hazard it is and how serious, add a photo or a voice note, and send.
// Words are optional and can be in any language; the report remembers which one.

import * as store from '../store.js';
import * as H from '../hazards.js';
import { fmtStamp } from '../util.js';
import { can } from '../auth.js';
import { icon } from '../icons.js';
import { toast, options } from '../ui.js';
import { savePhoto, saveBlob, hydratePhotos } from '../photos.js';
import { sendEmail, describe } from '../mail.js';
import { notify } from '../monitor.js';
import { t, lang, langInfo } from '../i18n.js';

const MAX_VOICE = 60;   // seconds

let photos = [];
let pos = null;
let voice = null;       // id of the saved recording
let rec = null;         // { recorder, stream, started, timer }

const places = () => store.all('items').filter(i => i.type === 0 || i.type === 5 || i.type === 1)
  .map(i => [i.id, i.name]).sort((a, b) => a[1].localeCompare(b[1]));

const RISK_HINT = {
  high: 'Could cause a serious injury',
  medium: 'Could cause an injury',
  low: 'Minor, fix when possible'
};

function photoTiles() {
  return photos.map(id => `<span class="ph-tile"><img data-photo="${id}" alt="${t('Attached photo')}">
      <button type="button" class="ph-x" data-act="rpRemovePhoto" data-id="${id}" aria-label="${t('Remove photo')}">${icon('x')}</button></span>`).join('')
    + (photos.length < 4 ? `<label class="ph-tile ph-add">${icon('camera')}<span>${t('Take a photo')}</span>
      <input type="file" accept="image/*" capture="environment" multiple hidden data-change="rpPhoto"></label>` : '');
}

const canRecord = () => !!(navigator.mediaDevices?.getUserMedia && window.MediaRecorder);
const clock = s => `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`;

function voiceHtml() {
  if (voice) return `<div class="vn-saved"><audio controls data-audio="${voice}"></audio>
      <button type="button" class="link-btn" data-act="rpVoiceDelete">${icon('trash')}${t('Remove')}</button></div>`;
  if (rec) return `<button type="button" class="vn-btn rec" data-act="rpVoiceStop">${icon('square')}<span>${t('Stop recording')}</span><b id="vnTime">0:00</b></button>`;
  if (!canRecord()) return `<p class="m-note">${t('This browser cannot record sound. Add a photo or a few words instead.')}</p>`;
  return `<button type="button" class="vn-btn" data-act="rpVoiceStart">${icon('mic')}<span>${t('Record a voice note')}</span></button>
    <small class="vn-hint">${t('Speak in your own language. Up to one minute.')}</small>`;
}

function setVoice() {
  const box = document.getElementById('rpVoice');
  if (!box) return;
  box.innerHTML = voiceHtml();
  hydratePhotos(box);
}

function stopStream() {
  if (!rec) return;
  clearInterval(rec.timer);
  rec.stream.getTracks().forEach(tr => tr.stop());
}

export default {
  meta: { key: 'report', label: 'Report Hazard', icon: 'triangle-exclamation-point' },
  allowed: user => can('obs.create', user),
  deniedText: 'Your account cannot report hazards.',

  render: () => {
    photos = [];
    pos = null;
    voice = null;
    if (rec) { stopStream(); rec = null; }
    return `<form id="rpForm" class="m-form rp" data-submit="rpSave" novalidate>
      <fieldset class="m-field rp-step"><legend>${t('What is the hazard?')} <i>*</i></legend>
        <div class="hz-grid">${H.CATEGORIES.map(c => `<label class="hz-opt">
          <input type="radio" name="category" value="${c.key}" required>
          <span class="hz-ic">${icon(c.icon)}</span><span class="hz-l">${c.label}</span></label>`).join('')}</div>
      </fieldset>

      <fieldset class="m-field rp-step"><legend>${t('How serious is it?')} <i>*</i></legend>
        <div class="risk-row">${['high', 'medium', 'low'].map(k => `<label class="risk-opt ${H.RISK[k].cls}">
          <input type="radio" name="severity" value="${k}" required>
          <span class="risk-dot" aria-hidden="true"></span><b>${H.RISK[k].short}</b><small>${t(RISK_HINT[k])}</small></label>`).join('')}</div>
      </fieldset>

      <div class="m-field rp-step"><span>${t('Show it')}</span>
        <div class="ph-row" id="rpPhotos">${photoTiles()}</div>
        <div class="vn" id="rpVoice">${voiceHtml()}</div>
      </div>

      <label class="m-field rp-step"><span>${t('Describe it (optional)')}</span>
        <textarea name="description" rows="3" maxlength="600" placeholder="${t('Write in any language. For example: loose cable across the walkway')}"></textarea>
        <small class="rp-lang">${icon('languages')}${t('Written in {lang}. Others can translate it.', { lang: langInfo().native })}</small></label>

      <label class="m-field"><span>${t('Where is it?')}</span>
        <span class="sel-ic">${icon('map-pin')}</span>
        <select name="zoneId" class="with-ic">${options(places(), '', { blank: t('Somewhere else on site') })}</select></label>
      <button type="button" class="link-btn m-gps" data-act="rpLocate">${icon('locate-fixed')}${t('Add my GPS position (optional)')}</button>

      <button type="submit" class="m-btn">${icon('send')}${t('Send report')}</button>
    </form>`;
  },
  mount: (ctx, root) => hydratePhotos(root),
  unmount() { if (rec) { stopStream(); rec = null; } },

  actions: {
    rpRemovePhoto(el) {
      photos = photos.filter(p => p !== el.dataset.id);
      const box = document.getElementById('rpPhotos');
      box.innerHTML = photoTiles();
      hydratePhotos(box);
    },
    rpLocate(el) {
      if (!navigator.geolocation) return toast(t('This device cannot share its position.'), 'err');
      el.disabled = true;
      el.innerHTML = `<span class="spinner"></span>${t('Finding you…')}`;
      navigator.geolocation.getCurrentPosition(p => {
        pos = { lat: +p.coords.latitude.toFixed(6), lon: +p.coords.longitude.toFixed(6) };
        el.innerHTML = `${icon('map-pin')}${t('GPS position added (±{m} m)', { m: Math.round(p.coords.accuracy) })}`;
      }, () => {
        el.disabled = false;
        el.innerHTML = `${icon('locate-fixed')}${t('Add my GPS position (optional)')}`;
        toast(t('Allow location access in the browser to add your position.'), 'err');
      }, { enableHighAccuracy: true, timeout: 10000 });
    },
    async rpVoiceStart() {
      let stream;
      try { stream = await navigator.mediaDevices.getUserMedia({ audio: true }); }
      catch { return toast(t('Allow the microphone in the browser to record a voice note.'), 'err'); }
      const chunks = [];
      const recorder = new MediaRecorder(stream);
      recorder.ondataavailable = e => { if (e.data.size) chunks.push(e.data); };
      recorder.onstop = async () => {
        stopStream();
        rec = null;
        if (chunks.length) {
          try { voice = await saveBlob(new Blob(chunks, { type: recorder.mimeType || 'audio/webm' })); }
          catch { toast(t('The voice note could not be saved on this device.'), 'err'); }
        }
        setVoice();
      };
      rec = { recorder, stream, started: Date.now() };
      rec.timer = setInterval(() => {
        const s = Math.floor((Date.now() - rec.started) / 1000);
        const el = document.getElementById('vnTime');
        if (el) el.textContent = clock(s);
        if (s >= MAX_VOICE) recorder.stop();
      }, 250);
      recorder.start();
      setVoice();
    },
    rpVoiceStop() { if (rec?.recorder.state === 'recording') rec.recorder.stop(); },
    rpVoiceDelete() { voice = null; setVoice(); }
  },

  changes: {
    async rpPhoto(el) {
      for (const f of [...el.files].slice(0, 4 - photos.length)) {
        try { photos.push(await savePhoto(f)); } catch (e) { toast(e.message, 'err'); }
      }
      const box = document.getElementById('rpPhotos');
      box.innerHTML = photoTiles();
      hydratePhotos(box);
    }
  },

  submits: {
    async rpSave(form, v, btn, ctx) {
      const text = (v.description || '').trim();
      if (rec) return toast(t('Stop the recording first.'), 'err');
      if (!photos.length && !voice && !text) {
        document.getElementById('rpPhotos')?.scrollIntoView({ behavior: 'smooth', block: 'center' });
        return toast(t('Add a photo, a voice note or a few words so others can see what is wrong.'), 'err', 6000);
      }
      const user = ctx.user;
      btn.disabled = true;
      const record = store.insert('observations', {
        ref: store.nextRef('DWB'), type: 'hazard', title: '', category: v.category, severity: v.severity,
        zoneId: v.zoneId || null, description: text, lang: lang(), voice, action: '', reportedBy: user.name, reportedById: user.id,
        status: 'open', contractorId: null, due: null, assignedAt: null, assignedBy: null,
        closedAt: null, closedBy: null, closeNote: '', photos: photos.slice(), closePhoto: null,
        lat: pos?.lat ?? null, lon: pos?.lon ?? null
      }, { front: true });
      photos = [];
      voice = null;
      store.audit(user, 'Reported hazard', `${record.ref} ${H.category(record).en}`);
      if (record.zoneId && record.severity !== 'low') store.update('items', record.zoneId, { status: 2 });

      // Alerts go to the site team in English, with the worker's own words as written
      const high = record.severity === 'high';
      const kind = H.category(record).en;
      if (high) notify('observation', `High risk hazard ${record.ref}`, `${H.where(record)}: ${kind}`, `#/hazards/${record.id}`);
      let mailNote = '';
      if (high || store.settings().events.allObservations) {
        const res = await sendEmail({
          event: high ? 'highObservation' : 'allObservations',
          subject: `${high ? 'HIGH RISK ' : ''}Hazard at ${H.where(record)}: ${kind} (${record.ref})`,
          fields: {
            Hazard: `${record.ref} ${kind}`, 'Risk level': H.RISK[record.severity].enShort,
            Where: H.where(record), Description: text || '(none, see photo or voice note)',
            ...(record.lang !== 'en' && text ? { Language: langInfo(record.lang).name } : {}),
            'Reported by': `${user.name}, ${fmtStamp(record.createdAt)}`,
            ...(record.lat ? { 'GPS position': `${record.lat}, ${record.lon}` } : {}),
            Photos: record.photos.length ? `${record.photos.length} in SiteGuard` : 'None',
            ...(record.voice ? { 'Voice note': 'In SiteGuard' } : {})
          },
          link: `#/hazards/${record.id}`
        });
        mailNote = describe(res);
      }
      toast(`${t('{ref} sent. Thank you for reporting it.', { ref: record.ref })}${mailNote ? ' ' + mailNote : ''}`, 'ok', 6000);
      ctx.go('#/hazards/open');
    }
  }
};
