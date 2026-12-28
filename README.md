# SiteGuard

A safety app for construction sites. Anyone on site reports a hazard in under a minute with a
photo or a voice note, supervisors run inspection checklists, new workers do the safety induction,
and the site manager follows every report until it is fixed. It works in English, Finnish,
Ukrainian and Nepali, installs on a phone like an app, and opens without a connection.
Built for a Finnish building site, with the TR measurement, safety cards and tax numbers that
Finnish sites use.

**Live site:** https://ghimiresabin580-dev.github.io/siteguard/

## Try it

Pick a demo account on the sign-in page. They all use the password `SiteGuard2026`.

| Account | Sees and does |
| --- | --- |
| Administrator | Everything, plus users, access requests, email settings, backups and the audit log |
| Site manager, HSE coordinator | Run the morning meeting, approve permits, manage observations, plant and people |
| Supervisor | Plan work, write SPAs, sign the crew on, request permits, book deliveries |
| Worker | Report hazards, run checklists, do the safety induction, sign SPAs |

## Screens

The app opens with a **Get Started** screen, then sign-in, then the home screen. Home shows how the site is doing (open and high-risk hazards, inspections today) with a quick **Report a hazard** button, then the main menu. On phones a bottom bar gives one-tap access to Home, Reports, Report, Inspect and Map.

- **Dashboard**: total, open and resolved reports, this month's count, and the latest reports.
- **Report Hazard**: picture-first. Tap the hazard type (picture tiles) and how serious it is, then add a photo, a voice note (up to one minute) or a few words in any language. Location and GPS are optional. High-risk reports alert the HSE coordinator.
- **Safety induction** (`#/induction`): eight picture cards with the site rules, each confirmed with "I understand", then signed. Home shows a reminder until it is done. Site leads see who has done it and in which language.
- **View Reports**: search, status filters (all, open, in progress, resolved), and risk or category filters. Tap a report to see it; leads can assign and close it.
- **Site Map**: satellite map with a pin for each open hazard and those resolved in the last week.
- **Inspections**: checklists anyone can run (scaffold, ladder, PPE, excavation, fire and hot work, electrical, housekeeping, mobile plant). Each check is Pass, Fail or N/A, with a note and photo for failures. The score is passed ÷ (passed + failed). Failed checks can be reported as hazards automatically; failed critical checks become high risk. Site leads also get the daily site walk (`#/checks`), lift checks (`#/checks/lifts`) and TR measurement (`#/checks/tr`) here.
- **Statistics**: reports by risk level and by status for the last week, this month, three months or all time, plus the top categories.
- **Settings**: profile, language, safety induction, text size, the welcome screen, downloading reports as CSV, administration (admins) and sign out.

Hazard reports are the same records as the "Don't walk by" observations, so nothing was lost in the redesign.

## Languages

Everyone picks the language they read best: English, Finnish (Suomi), Ukrainian (Українська) or Nepali (नेपाली). It can be chosen on the welcome screen, from the button on Home, in Settings and at the start of the induction, and is saved on the device. The worker screens, checklists, hazard types and induction are translated (`js/i18n-dict.js`, keyed by the English text; anything missing falls back to English). Have native speakers check the translations before real use on site.

A report remembers the language it was written in. Someone reading in another language sees it named by its hazard type in their own language, and gets a **Translate** link (Google Translate) for the description. Email alerts stay in English with the worker's words as written.

### More pages, not in the menu yet

The earlier pages are still in the code and work from links: morning meeting (`#/meeting`), look ahead (`#/lookahead`),
deliveries (`#/deliveries`), SPA (`#/spa`), permits (`#/permits`), plant (`#/plant`),
workforce (`#/workforce`), weekly report (`#/reports`) and contacts (`#/contacts`). To show one in the menu again, add it to
`ITEMS` in `js/views/home.js` and to `MAIN` in `js/app.js` if it should use the narrow phone layout.

## Email notifications

The site is static (GitHub Pages), so emails are sent through [FormSubmit](https://formsubmit.co)
to the address in `js/config.js` (`ghimiresabin580@gmail.com`). It can be changed in Admin > Email.

**First time only:** sign in as the administrator, open Admin > Email and press *Send a test email*.
FormSubmit then emails an "Activate Form" link to that address. Open it and press Activate.
After that every notification is delivered. FormSubmit also sends a random alias that can be
pasted into Admin > Email instead of the address.

Emails go out for high-severity observations, permits waiting for approval or running out,
plant inspections, workers' cards, access requests and password resets, and when someone
presses *Email briefing*, *Email report* or *Email status*. Each one can be switched off,
and there is a daily limit (40 by default) so a public demo cannot flood the inbox.

## Sign-in and data

- Passwords are stored only as salted PBKDF2-SHA256 hashes (120 000 rounds, WebCrypto).
- Five wrong passwords lock an account for five minutes. Sessions end after 12 hours of inactivity,
  or after 14 days with "Keep me signed in".
- New people request access; the administrator approves them and picks their role.
  Forgotten passwords are reset by the administrator with a one-time temporary password.
- On this static site, accounts and records are saved in the browser (localStorage, with photos in
  IndexedDB). Admin > Data has backup and restore. Sharing data between devices needs a server.
- "Keep demo dates current" (Admin > Site settings) moves the sample data forward every day so the
  demo never looks old. Switch it off for real use.

## Install on a phone

Open the live site on the phone, then:

- **iPhone (Safari):** Share, then Add to Home Screen.
- **Android (Chrome):** menu ⋮, then Install app.
- Or in SiteGuard: Settings, then Install the app.

Once installed or visited, the app's own files are kept on the device (`sw.js`), so it opens and
works offline; reports, photos and voice notes are saved on the device anyway. Map tiles, weather
and email need a connection; emails wait in the outbox until the connection is back.

## Files

```
index.html          page shell
css/app.css         all styles
js/config.js        site, email address and limits
js/app.js           sign-in page, navigation, events
js/store.js         saving data in the browser
js/auth.js          accounts, roles and permissions
js/mail.js          email through FormSubmit, outbox and retries
js/weather.js       live weather from Open-Meteo
js/monitor.js       background checks (inspections, permits, cards)
js/hazards.js       hazard titles, categories, risk levels and list rows
js/checklists.js    inspection templates, scoring and demo inspections
js/prefs.js         text size, language and welcome screen (per device)
js/i18n.js          languages; js/i18n-dict.js holds the translations
js/install.js       installing on a phone, offline copy, online/offline notices
js/views/*.js       one file per page
sw.js               offline copy of the app (generated by tools-gen-sw.py)
manifest.json       name, icons and shortcuts for installing
```

No build step: edit the files and push. After adding or removing a file, or changing the version
in `js/config.js`, run `python3 tools-gen-sw.py` so phones pick up the new version.

## Not done yet

- A shared database and real accounts (planned: Supabase). Until then each device keeps its own data.
- Built-in translation of report text and voice notes; today there is a Translate link.
- Native App Store and Google Play apps; the installable web app covers most of it for now.

## Earlier version

`SiteGuard.zip` holds the first version with its ASP.NET Core server and the iPhone/Android
apps (Capacitor).

## Credits

Map library [Leaflet](https://leafletjs.com) (BSD-2-Clause). Imagery Esri, Maxar, Earthstar
Geographics; street map © OpenStreetMap contributors. Weather data by
[Open-Meteo.com](https://open-meteo.com) (CC BY 4.0). Icons [Lucide](https://lucide.dev) (ISC).
Typeface [Barlow](https://github.com/jpt/barlow) by Jeremy Tribby (SIL Open Font License, see `fonts/OFL.txt`).
The demo site is drawn on the former Malmi airport in Helsinki.
