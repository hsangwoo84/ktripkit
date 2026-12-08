# Deploy notes

## Current state (2026-12-08)

- GitHub: https://github.com/hsangwoo84/ktripkit (public, `main`)
- Cloudflare Pages project: `ktripkit`
  - Production: https://ktripkit.pages.dev
  - Preview pattern: https://<hash>.ktripkit.pages.dev
  - Git integration: `hsangwoo84/ktripkit`, branch `main`, build command empty,
    output directory `public` (the built site is committed).
- Cloudflare zone: `ktripkit.com` added, **pending nameserver change at Gabia**.

## Custom domain — one action left

The zone was created in Cloudflare with these assigned nameservers:

```
tony.ns.cloudflare.com
tricia.ns.cloudflare.com
```

At Gabia (도메인 관리 → 네임서버 변경), replace the current Gabia nameservers
(`ns.gabia.co.kr`, `ns.gabia.net`, `ns1.gabia.co.kr`) with the two above and save.
DNSSEC should be off. Propagation is usually 10 minutes to a few hours.

After the zone becomes **Active**, add the custom domain:
Cloudflare dashboard → Workers & Pages → `ktripkit` → Custom domains →
Set up a custom domain → `ktripkit.com`. Cloudflare creates the CNAME to
`ktripkit.pages.dev` automatically; no manual DNS record is needed on Pages.

Until then the site is fully live on `ktripkit.pages.dev`.

## Functions

- `functions/_middleware.js` — redirects `/` by `request.cf.country` unless the
  `ktk_lang` cookie is set. Crawlers always receive the language chooser.
- `functions/api/feedback.js` — private feedback intake.

Feedback storage resolution:

1. **KV (recommended)** — create a KV namespace (e.g. `KTRIPKIT_FEEDBACK`) and
   bind it to the Pages project as `FEEDBACK_KV`
   (Settings → Bindings → KV namespace). Messages are stored as
   `feedback:<timestamp>:<uuid>` with a 180-day TTL.
2. **Webhook** — set `FEEDBACK_WEBHOOK_URL` as a production environment variable
   (Slack/Discord/Zapier incoming webhook). The function POSTs a JSON record.
3. **Neither** — the API returns `503` with `code: "not_configured"` and the
   user's email; the form turns that into a prefilled `mailto:` to
   hsangwoo84@gmail.com. Nothing is lost or silently accepted.

No public list of feedback exists anywhere in the site.

## Rebuild & redeploy

Because the build command is empty, commit the built output:

```bash
python3 tools/build.py
python3 tests/test_tools.py && python3 tests/verify_site.py && python3 tests/browser_test.py
git add -A && git commit -m "..." && git push
```

Cloudflare Pages deploys on push to `main`.
