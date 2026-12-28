// Installing SiteGuard on a phone or computer, and working offline.

import { toast } from './ui.js';
import { t } from './i18n.js';

let deferred = null;   // the browser's install prompt, kept until the person asks for it

export const installed = () => matchMedia('(display-mode: standalone)').matches || navigator.standalone === true;
export const canPrompt = () => !!deferred;
export const isIOS = () => /iphone|ipad|ipod/i.test(navigator.userAgent) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);

export async function promptInstall() {
  if (!deferred) return false;
  deferred.prompt();
  const { outcome } = await deferred.userChoice;
  deferred = null;
  return outcome === 'accepted';
}

export function setupInstall() {
  window.addEventListener('beforeinstallprompt', e => { e.preventDefault(); deferred = e; });
  window.addEventListener('appinstalled', () => { deferred = null; toast(t('SiteGuard is installed. Open it from your home screen.'), 'ok', 5000); });

  // Offline copy of the app. Only over https (GitHub Pages) or on this computer while testing.
  const local = ['localhost', '127.0.0.1'].includes(location.hostname);
  if ('serviceWorker' in navigator && (location.protocol === 'https:' || local)) {
    const hadController = !!navigator.serviceWorker.controller;
    navigator.serviceWorker.register('sw.js').catch(() => { });
    // A new version took over: reload once so every file is from the same version
    let reloaded = false;
    navigator.serviceWorker.addEventListener('controllerchange', () => {
      if (!hadController || reloaded) return;
      reloaded = true;
      location.reload();
    });
  }

  window.addEventListener('offline', () => toast(t('You are offline. Your work is saved on this device.'), 'err', 5000));
  window.addEventListener('online', () => toast(t('Back online.'), 'ok', 2500));
}
