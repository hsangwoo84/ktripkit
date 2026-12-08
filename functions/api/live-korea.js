/**
 * K-TripKit — live Korea data (exchange rate + weather + PM2.5).
 *
 * GET /api/live-korea
 *
 * Upstreams (all free, no key):
 *   https://open.er-api.com/v6/latest/KRW            daily reference rate
 *   https://api.open-meteo.com/v1/forecast           current weather, KMA data
 *   https://air-quality-api.open-meteo.com/v1/air-quality   PM2.5, CAMS data
 *
 * The response is cached for 15 minutes at the edge, so four cities and one
 * rate table cost at most three upstream calls per quarter hour, whoever is
 * visiting — the site keeps running on the free plan. Nothing is invented: if
 * an upstream fails this returns 503 and the page shows its error state.
 */
const CACHE_TTL = 900;
const CACHE_KEY = 'https://ktripkit.com/api/live-korea?v=1';

const CITIES = [
  { id: 'seoul', lat: 37.5665, lon: 126.9780 },
  { id: 'busan', lat: 35.1796, lon: 129.0756 },
  { id: 'jeju', lat: 33.4996, lon: 126.5312 },
  { id: 'incheon', lat: 37.4563, lon: 126.7052 },
];

function json(body, status = 200) {
  return new Response(JSON.stringify(body), {
    status,
    headers: {
      'content-type': 'application/json; charset=utf-8',
      'cache-control': `public, max-age=300, s-maxage=${CACHE_TTL}`,
      'access-control-allow-origin': '*',
    },
  });
}

async function getJson(url) {
  const res = await fetch(url, {
    cf: { cacheTtl: CACHE_TTL, cacheEverything: true },
    headers: { accept: 'application/json', 'user-agent': 'K-TripKit/1.0 (+https://ktripkit.com)' },
    signal: AbortSignal.timeout(7000),
  });
  if (!res.ok) throw new Error(url + ' -> ' + res.status);
  return res.json();
}

const lat = CITIES.map((c) => c.lat).join(',');
const lon = CITIES.map((c) => c.lon).join(',');
const WEATHER_URL = 'https://api.open-meteo.com/v1/forecast?latitude=' + lat + '&longitude=' + lon +
  '&current=temperature_2m,apparent_temperature,precipitation,weather_code,wind_speed_10m' +
  '&daily=temperature_2m_max,temperature_2m_min,precipitation_probability_max' +
  '&timezone=Asia%2FSeoul&forecast_days=1';
const AIR_URL = 'https://air-quality-api.open-meteo.com/v1/air-quality?latitude=' + lat +
  '&longitude=' + lon + '&current=pm2_5,pm10&timezone=Asia%2FSeoul';
const FX_URL = 'https://open.er-api.com/v6/latest/KRW';

const arr = (x) => (Array.isArray(x) ? x : [x]);

async function build() {
  const [fx, weather, air] = await Promise.all([getJson(FX_URL), getJson(WEATHER_URL), getJson(AIR_URL)]);
  if (!fx || !fx.rates) throw new Error('fx shape');

  const cities = CITIES.map((c, i) => {
    const w = arr(weather)[i] || {};
    const a = arr(air)[i] || {};
    const cur = w.current || {};
    const day = w.daily || {};
    const aq = a.current || {};
    return {
      id: c.id,
      temp: cur.temperature_2m,
      feels: cur.apparent_temperature,
      precip: cur.precipitation,
      code: cur.weather_code,
      wind: cur.wind_speed_10m,
      tmax: (day.temperature_2m_max || [])[0],
      tmin: (day.temperature_2m_min || [])[0],
      pop: (day.precipitation_probability_max || [])[0],
      pm25: aq.pm2_5,
      pm10: aq.pm10,
      obs: cur.time || null,
      airObs: aq.time || null,
    };
  });

  return {
    ok: true,
    generated: new Date().toISOString(),
    fx: {
      base: 'KRW',
      rates: fx.rates,
      updated: fx.time_last_update_utc || null,
      next: fx.time_next_update_utc || null,
      source: 'https://open.er-api.com/v6/latest/KRW',
    },
    cities,
    sources: {
      fx: 'https://open.er-api.com/v6/latest/KRW',
      weather: 'https://open-meteo.com/',
      air: 'https://open-meteo.com/en/docs/air-quality-api',
    },
  };
}

export async function onRequestGet(context) {
  const cache = typeof caches !== 'undefined' && caches.default ? caches.default : null;
  if (cache) {
    const hit = await cache.match(CACHE_KEY);
    if (hit) {
      const out = new Response(hit.body, hit);
      out.headers.set('x-ktk-cache', 'hit');
      return out;
    }
  }
  try {
    const data = await build();
    const res = json(data);
    if (cache) {
      const toCache = new Response(JSON.stringify(data), {
        headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': `max-age=${CACHE_TTL}` },
      });
      context.waitUntil(cache.put(CACHE_KEY, toCache));
    }
    return res;
  } catch (err) {
    return json({ ok: false, error: 'upstream_unavailable', detail: String(err && err.message || err) }, 503);
  }
}

export async function onRequest(context) {
  if (context.request.method === 'GET' || context.request.method === 'HEAD') return onRequestGet(context);
  return new Response(JSON.stringify({ ok: false, error: 'method_not_allowed' }), {
    status: 405,
    headers: { 'content-type': 'application/json; charset=utf-8', allow: 'GET, HEAD' },
  });
}
