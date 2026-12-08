/**
 * K-TripKit — private 1:1 feedback endpoint (Cloudflare Pages Function).
 *
 * Storage resolution, in order:
 *   1. FEEDBACK_KV          — KV namespace binding; stores one key per message (180 days).
 *   2. FEEDBACK_WEBHOOK_URL — POSTs the JSON record to Slack/Discord/Zapier/etc.
 *   3. nothing connected    — returns 503 with `email` so the client can offer mailto.
 *
 * The site never lists messages publicly. Nothing is logged to the response.
 */

const TYPES = new Set(['tool', 'course', 'correction', 'other']);
const LANGS = new Set(['en', 'ja', 'zh-tw', 'zh-cn', 'ko']);
const FALLBACK_EMAIL = 'hsangwoo84@gmail.com';
const MAX = 4000;

function json(body, status = 200) {
  return new Response(JSON.stringify(body), {
    status,
    headers: {
      'content-type': 'application/json; charset=utf-8',
      'cache-control': 'no-store',
      'x-robots-tag': 'noindex',
    },
  });
}

export async function onRequestPost({ request, env }) {
  const ct = request.headers.get('content-type') || '';
  if (!ct.includes('application/json')) return json({ ok: false, code: 'bad_content_type' }, 415);

  let body;
  try {
    body = await request.json();
  } catch (e) {
    return json({ ok: false, code: 'bad_json' }, 400);
  }
  if (!body || typeof body !== 'object') return json({ ok: false, code: 'bad_body' }, 400);

  // honeypot: pretend success, store nothing
  if (typeof body.website === 'string' && body.website.trim() !== '') {
    return json({ ok: true });
  }

  const type = TYPES.has(body.type) ? body.type : null;
  if (!type) return json({ ok: false, code: 'bad_type' }, 400);

  const message = typeof body.message === 'string' ? body.message.trim() : '';
  if (message.length < 10 || message.length > MAX) {
    return json({ ok: false, code: 'bad_length', min: 10, max: MAX }, 400);
  }

  const email = typeof body.email === 'string' ? body.email.trim() : '';
  if (email && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) {
    return json({ ok: false, code: 'bad_email' }, 400);
  }

  const record = {
    type,
    message,
    email: email || null,
    lang: LANGS.has(body.lang) ? body.lang : 'en',
    page: request.headers.get('referer') || '',
    at: new Date().toISOString(),
    country: request.headers.get('cf-ipcountry') || '',
    ua: (request.headers.get('user-agent') || '').slice(0, 200),
  };

  if (env && env.FEEDBACK_KV && typeof env.FEEDBACK_KV.put === 'function') {
    const key = `feedback:${Date.now()}:${crypto.randomUUID()}`;
    try {
      await env.FEEDBACK_KV.put(key, JSON.stringify(record), { expirationTtl: 60 * 60 * 24 * 180 });
      return json({ ok: true, stored: 'kv' });
    } catch (e) {
      return json({ ok: false, code: 'storage_failed', email: FALLBACK_EMAIL }, 500);
    }
  }

  if (env && env.FEEDBACK_WEBHOOK_URL) {
    try {
      const r = await fetch(env.FEEDBACK_WEBHOOK_URL, {
        method: 'POST',
        headers: { 'content-type': 'application/json' },
        body: JSON.stringify({
          text: `K-TripKit feedback (${record.type}, ${record.lang})\n${record.message}\n${record.email || 'no email'} · ${record.page}`,
          record,
        }),
      });
      if (!r.ok) return json({ ok: false, code: 'webhook_failed', email: FALLBACK_EMAIL }, 502);
      return json({ ok: true, stored: 'webhook' });
    } catch (e) {
      return json({ ok: false, code: 'webhook_failed', email: FALLBACK_EMAIL }, 502);
    }
  }

  // No storage connected yet: tell the client exactly what to do instead of
  // showing a bare error. The form turns this into a prefilled mailto link.
  return json({
    ok: false,
    code: 'not_configured',
    email: FALLBACK_EMAIL,
    message: 'Feedback storage is not connected yet. Email us directly.',
  }, 503);
}

export async function onRequestGet() {
  return json({ ok: false, code: 'method_not_allowed' }, 405);
}

export async function onRequest() {
  return json({ ok: false, code: 'method_not_allowed' }, 405);
}
