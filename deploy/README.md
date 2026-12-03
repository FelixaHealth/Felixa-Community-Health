# Deploying Felixa Phantom next to Hermit

```
Browser --HTTPS--> Caddy --> Phantom (127.0.0.1:8830) --API key--> Claude
```
Only Caddy is public. Same server and same steps as `Felixa-Hermit/deploy`. Hermit's dashboard uses 8810 and its engine 8795, so Phantom uses 8830 and the two can share one Caddy: add the block from `Caddyfile` to the Caddyfile that already runs, or run this Caddy on a second server.

## DNS (you create these at your domain registrar)
| Name | Type | Value |
|---|---|---|
| `phantom.felixahealth.com` | A | the server's public IP |
| `hermit.felixahealth.com` | A | the server's public IP (Hermit's setup) |
| `master.felixahealth.com` | A | the server's public IP (the master) |

Caddy gets the https certificates by itself once the records point at the server. Phantom cannot live under `www.felixahealth.com/phantom`: its links start at `/`.

## Steps
1. On the server (Docker installed): `git clone` this repo, `cd deploy`, `cp .env.example .env`, fill it in.
2. `docker compose up -d --build`
3. Open `https://phantom.felixahealth.com/health`: it shows `"ok": true` and `"claude_ready": true`. Sign in with `FELIXA_USERNAME` and `FELIXA_PASSWORD`.
4. Backups: add `0 3 * * * /path/to/deploy/backup.sh` to cron.

Messages are sent to Anthropic to be read, and the page asks each person to tick a box first. One shared password, one replica (SQLite).
See `../DEPLOY.md` for the Railway way and for every setting.
