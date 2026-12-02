# Felixa Phantom: where things stand (for the Hermit and master sessions)

Felixa Phantom is the renamed Felixa Community Health app (FastAPI, Jinja2, SQLite). GitHub: `FelixaHealth/felixa-community-health` (rename to `Felixa-Phantom` is pending, done by the owner by hand).

## Built and pushed (latest commit b165a07)
- New frog and "FELIXA PHANTOM" logo everywhere: side menu (transparent), welcome screen, login page, PDF cover, browser tab, app icons, Mac icons.
- Installable as a progressive web app (manifest, service worker, install button).
- Welcome screen like Hermit's, without glow.
- Results show what was analysed: chat, source, comments, members, timeframe.
- Track graphs by timeframe, by messages or by incident; locked options with a padlock where a chat has no times.
- Context rules: a message that only mentions an insult, aims it at the speaker, or opens with a fake apology is read differently.
- High Risk rebuilt; demo chat `sample_data/demo_night_owls.csv`.

## Mockups only, not built
- Metallic look: polished gold in place of orange, polished metallic green side menu, warm bright silver page background.
- Welcome and sign-in page on metallic green with passkey, "keep me signed in" and "forgot password". Needs a chosen email service, and an account model (the app has one shared password today).

## Planned
- Deploy to a felixahealth.com address on Railway (volume at `/data`, `FELIXA_PASSWORD` of at least 12 characters, `FELIXA_NO_LOCAL_MODEL=1`, a Claude API key). See `DEPLOY.md`.
