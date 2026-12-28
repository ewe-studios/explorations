// Execute the pinned Worker sources locally. No credentials or remote writes.
import { DatabaseSync } from 'node:sqlite'
import { createRequire } from 'node:module'
import { readFileSync, mkdtempSync, rmSync } from 'node:fs'
import { resolve, join, relative } from 'node:path'
import { fileURLToPath } from 'node:url'
import { execFileSync } from 'node:child_process'
import assert from 'node:assert/strict'

const root = resolve(
  process.argv[2] ?? '/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin',
)
const here = fileURLToPath(new URL('.', import.meta.url))
const scratch = mkdtempSync(join(here, '.contracts-'))
process.on('exit', () => rmSync(scratch, { recursive: true, force: true }))
const source = (file) => readFileSync(join(root, file), 'utf8')
function load(name, deps, modules) {
  const dir = process.env.CONTRACT_MODULES
    ? resolve(process.env.CONTRACT_MODULES, name)
    : join(scratch, name)
  if (!process.env.CONTRACT_MODULES)
    execFileSync(
      'npm',
      [
        'install',
        '--prefix',
        dir,
        '--ignore-scripts',
        '--no-audit',
        '--no-fund',
        '--legacy-peer-deps',
        'esbuild@0.28.2',
        ...deps,
      ],
      { stdio: 'inherit' },
    )
  const require = createRequire(join(dir, 'probe.cjs'))
  for (const dep of deps) {
    const [pkg, version] = dep.split('@')
    assert.equal(
      require('./node_modules/' + pkg + '/package.json').version,
      version,
    )
  }
  const output = join(scratch, name + '.cjs')
  require('esbuild').buildSync({
    stdin: {
      contents: Object.entries(modules)
        .map(([key, path]) => 'export * as ' + key + ' from "./' + path + '"')
        .join('\n'),
      resolveDir: root,
    },
    platform: 'node',
    format: 'cjs',
    bundle: true,
    outfile: output,
    alias: {
      '@icelight/core': join(root, 'icelight/packages/core/src/index.ts'),
      '@icelight/sql-guard': join(
        root,
        'icelight/packages/sql-guard/src/index.ts',
      ),
    },
    nodePaths: [join(dir, 'node_modules')],
  })
  return require(output)
}

function sqlite(file, script = source(file)) {
  const db = new DatabaseSync(':memory:')
  db.exec(script)
  return {
    prepare(sql) {
      const stmt = db.prepare(sql)
      return {
        bind(...values) {
          return {
            async raw() {
              stmt.setReturnArrays(true)
              return stmt.all(...values)
            },
            async all() {
              return { results: stmt.all(...values) }
            },
            async run() {
              return stmt.run(...values)
            },
            async first() {
              return stmt.get(...values) ?? null
            },
          }
        },
      }
    },
  }
}
const { live, shop } = load(
  'bookings',
  ['drizzle-cube@0.12.2', 'drizzle-orm@0.45.4', 'hono@4.13.13', 'zod@4.6.7'],
  { live: 'basin-cube/workers/app/src/app.ts', shop: relative(root, join(here, 'shop/cubes.ts')) },
)
const { ingest, history } = load(
  'events',
  [
    'drizzle-cube@0.10.1',
    'drizzle-orm@0.45.3',
    'hono@4.11.4',
    'sql-query-identifier@2.9.0',
    'zod@3.25.76',
  ],
  {
    ingest: 'icelight/workers/event-ingest/src/handler.ts',
    history: 'icelight/workers/query-api/src/index.ts',
  },
)
const bookings = live.createApp(
  sqlite('basin-cube/workers/app/migrations/0001_bookings.sql'),
)
const api = '/cubejs-api/v1'
const calls = []
globalThis.fetch = async (url, init) => {
  const payload = JSON.parse(init.body)
  calls.push(payload)
  return Response.json({
    success: true,
    result: {
      rows: [{ count: 4 }],
      schema: [{ name: 'count', type: 'Int64' }],
      metrics: { bytes_scanned: 400 },
    },
  })
}
async function request(
  app,
  path,
  status,
  { body, headers, env = {}, method } = {},
) {
  const req = new Request('https://example.invalid' + path, {
    method: method ?? (body === undefined ? 'GET' : 'POST'),
    headers: { 'Content-Type': 'application/json', ...headers },
    body: JSON.stringify(body),
  })
  const res = await app.fetch(req, env, { waitUntil: () => {} })
  const text = await res.text()
  assert.equal(res.status, status, path + ' ' + text.slice(0, 240))
  return res.headers.get('content-type')?.includes('application/json')
    ? JSON.parse(text)
    : text
}
function rows(result) {
  return result.data ?? result.results[0].data
}
for (const [org, count, amount] of [
  ['org-a', 4, 1800],
  ['org-b', 1, 9999],
  ['org-a', 4, 1800],
]) {
  const total = await request(bookings, api + '/load', 200, {
    headers: { 'x-organisation-id': org },
    body: { query: { measures: ['Bookings.count', 'Bookings.revenue'] } },
  })
  const row = rows(total)[0]
  assert.equal(Number(row['Bookings.count']), count)
  assert.equal(Number(row['Bookings.revenue']), amount)
}
console.log('Bookings totals A/B/A passed')
const receiver = ingest.createIngestApp()
const sent = []
const env = {
  PIPELINE: {
    async send(events) {
      sent.push(events)
    },
  },
}
const track = {
  type: 'track',
  event: 'Purchase Completed',
  messageId: 'm1',
  userId: 'u1',
  properties: { revenue: 50 },
}
await request(receiver, '/v1/batch', 400, { body: { batch: [track, {}] }, env })
assert.equal(sent.length, 0)
await request(receiver, '/v1/batch', 200, {
  body: { batch: [track, track] },
  env,
})
assert.equal(sent[0].length, 2)
assert.equal(sent[0][0].received_at, sent[0][1].received_at)
await request(receiver, '/track', 200, {
  body: { userId: 'u1', type: 'page' },
  env,
})
assert.equal(sent[1][0].type, 'page')
console.log('Batch and single-event checks passed')
const worker = history.default
const config = {
  CF_ACCOUNT_ID: 'acct',
  WAREHOUSE_NAME: 'sales',
  CF_API_TOKEN: 'fixture',
}
await request(worker, api + '/meta', 200, { env: config })
const result = await request(worker, api + '/load', 200, {
  env: config,
  body: { query: { measures: ['Events.count'] } },
})
console.log('Generated count', calls[0].query)
assert.equal(Number(rows(result)[0]['Events.count']), 4)
assert.equal(calls[0].warehouse, 'acct_sales')
assert.match(calls[0].query, /count\("analytics"\."events"\."message_id"\)/)
const query = async (sql, status = 200) =>
  request(worker, '/query', status, { env: config, body: { sql } })
await query('SELECT * FROM analytics.events', 400)
await query('SELECT * FROM analytics.events LIMIT 10001', 400)
await request(worker, '/tables/unlisted', 400, { env: config })
assert.equal(calls.length, 1)
assert.equal(
  (await query('SELECT COUNT(*) FROM analytics.events')).meta.metrics
    .bytesScanned,
  400,
)
await request(worker, '/tables/analytics', 200, { env: config })
await request(worker, '/tables/analytics/events', 200, { env: config })
assert.deepEqual(
  calls.slice(-2).map((c) => c.query),
  ['SHOW TABLES IN analytics', 'DESCRIBE analytics.events'],
)
const auth = { ...config, API_TOKEN: 'private' }
await request(worker, '/api/config', 200, { env: auth })
for (const path of ['/health', api + '/meta', '/api/dashboards', '/mcp'])
  await request(worker, path, 401, { env: auth })
await request(worker, '/query', 500, {
  body: { sql: 'SELECT COUNT(*) FROM analytics.events' },
})
await request(worker, api + '/meta', 429, {
  env: { ...config, RATE_LIMITER: { limit: async () => ({ success: false }) } },
})
await request(receiver, '/health', 500, { env: { AUTH_ENABLED: 'true' } })
await request(receiver, '/health', 401, {
  env: { AUTH_ENABLED: 'true', AUTH_TOKEN: 'key' },
})
await request(receiver, '/health', 200, {
  env: { AUTH_ENABLED: 'true', AUTH_TOKEN: 'key' },
  headers: { 'X-API-Key': 'key' },
})
const large = { ...track, extra: 'a'.repeat(2 * 1024 * 1024) }
const lengthHeader = (body) => ({
  'Content-Length': String(Buffer.byteLength(JSON.stringify(body))),
})
await request(receiver, '/v1/track', 413, {
  body: large,
  headers: lengthHeader(large),
  env,
})
await request(receiver, '/v1/track', 400, { body: large, env })
const demo = { ...track, extra: 'a'.repeat(65536) }
await request(worker, '/v1/track', 413, {
  headers: lengthHeader(demo),
  body: demo,
  env: { PUBLIC_DEMO: 'true' },
})
console.log('Query, auth, rate and payload limits passed')
const path = '/api/dashboards'
const saved = {
  DB: sqlite(
    'icelight/workers/query-api/migrations/0000_create_dashboards.sql',
  ),
}
const dashboard = (suffix = '', method = 'GET', status = 200, body) =>
  request(worker, path + suffix, status, { method, body, env: saved })
await request(worker, path, 500)
assert.deepEqual((await dashboard()).data, [])
const original = (await dashboard('/default')).data
assert.equal((await dashboard()).data.length, 1)
await dashboard('', 'POST', 400, { name: 'Incomplete' })
const fresh = (
  await dashboard('', 'POST', 201, { name: 'New', config: { portlets: [] } })
).data
await dashboard('/' + fresh.id + '/set-default', 'POST')
assert.equal((await dashboard('/default')).data.id, fresh.id)
await dashboard('/' + fresh.id, 'PUT', 200, { name: 'Edited' })
assert.equal((await dashboard('/' + fresh.id)).data.name, 'Edited')
await dashboard('/' + fresh.id, 'DELETE')
await dashboard('/' + fresh.id, 'GET', 404)
console.log('Dashboard lifecycle passed', original.id)
await dashboard('/default/reset', 'POST', 404)
await dashboard('/' + original.id + '/set-default', 'POST')
await dashboard('/' + original.id + '/reset', 'POST')
await dashboard('/config/default')
await request(worker, api + '/load', 200, {
  env: config,
  body: {
    query: {
      measures: [
        'Events.purchases',
        'Events.totalRevenue',
        'Events.avgRevenue',
      ],
    },
  },
})
console.log(calls.at(-1).query)
const forwarded = []
const ingress = {
  async fetch(url, init) {
    forwarded.push([url, init.headers.get('Authorization')])
    return Response.json({ success: true, count: 1 })
  },
}
await request(worker, '/v1/track', 200, {
  env: { INGEST_API: ingress, PUBLIC_DEMO: 'true', INGEST_AUTH_TOKEN: 'demo' },
  body: track,
})
assert.deepEqual(forwarded, [['https://ingest-api/v1/track', 'Bearer demo']])
await request(worker, '/v1/track', 500, { env: config, body: track })
await request(worker, '/v1/track', 502, {
  env: {
    INGEST_API: {
      fetch: async () => {
        throw new Error('offline')
      },
    },
  },
  body: track,
})
await request(receiver, '/track', 400, {
  env,
  body: { type: 'screen', userId: 'u1' },
})
await request(receiver, '/v1/batch', 200, {
  env,
  body: {
    batch: [{ type: 'alias', previousId: 'a', userId: 'u1' }],
    sentAt: '2026-10-01T10:00:00Z',
  },
})
assert.equal(sent.at(-1)[0].sent_at, null)
assert.equal('previous_id' in sent.at(-1)[0], false)
console.log('Proxy, screen and alias checks passed')
const labels = calls.at(-1).query
assert.match(
  labels,
  /CASE WHEN .*'Purchase Completed'.*END\) as "Events.purchases"/,
)
assert.match(
  labels,
  /sum\(json_get_float\(.+?'revenue'\)\) as "Events.totalRevenue"/i,
)
assert.match(labels, /COALESCE\(AVG\(.+?, 0\) as "Events.avgRevenue"/i)

const sample = async (body) =>
  rows(
    await request(bookings, api + '/load', 200, {
      headers: { 'x-organisation-id': 'org-a' },
      body: { query: body },
    }),
  )
const count = ['Bookings.count']
const coach = await sample({
  measures: ['Bookings.revenue'],
  dimensions: ['Bookings.coach'],
  order: { 'Bookings.coach': 'asc' },
})
assert.deepEqual(
  coach.map((row) => [row['Bookings.coach'], Number(row['Bookings.revenue'])]),
  [
    ['Nok', 600],
    ['Remy', 1200],
  ],
)
const nok = await sample({
  measures: count,
  filters: [{ member: 'Bookings.coach', operator: 'equals', values: ['Nok'] }],
})
assert.equal(Number(nok[0][count[0]]), 2)
const week = await sample({
  measures: count,
  timeDimensions: [{ dimension: 'Bookings.bookedAt', granularity: 'week' }],
})
assert.equal(week.length, 2)
assert.equal(
  week.reduce((total, row) => total + Number(row[count[0]]), 0),
  4,
)
const range = await sample({
  measures: count,
  timeDimensions: [
    { dimension: 'Bookings.bookedAt', dateRange: ['2026-10-01', '2026-10-05'] },
  ],
})
assert.equal(Number(range[0][count[0]]), 3)
await request(bookings, api + '/meta', 200)
const toolBody = { jsonrpc: '2.0', id: 1, method: 'tools/list', params: {} }
const toolHeaders = {
  accept: 'application/json, text/event-stream',
  'x-organisation-id': 'org-a',
}
for (const app of [bookings, worker]) {
  const tools = await request(app, '/mcp', 200, {
    headers: toolHeaders,
    body: toolBody,
    env: config,
  })
  assert.match(JSON.stringify(tools), /discover/)
  assert.match(JSON.stringify(tools), /load/)
}
console.log('Grouping, filtering, dates, metadata and tool discovery passed')
let observedTtl
const cache = new Map()
const CACHE = {
  async get(key) {
    return cache.get(key) ?? null
  },
  async put(key, value, opts) {
    cache.set(key, JSON.parse(value))
    observedTtl = opts.expirationTtl
  },
  async delete(key) {
    cache.delete(key)
  },
}
const historyCount = (headers = {}) =>
  request(worker, api + '/load', 200, {
    headers,
    env: { ...config, CACHE },
    body: { query: { measures: ['Events.count'] } },
  })
const before = calls.length
await historyCount()
await historyCount({ 'X-Cache-Control': 'no-cache' })
assert.equal(observedTtl, 3600)
assert.equal(cache.size, 1)
assert.equal(calls.length, before + 1)
console.log('Cache with anonymous header reused the query result')

// Exercise every combination offered in the guide against the real handler.
const bookingLesson = createRequire(import.meta.url)('./classroom.js')
let tested = 0
for (const [org, coaches] of [['org-a', ['', 'Nok', 'Remy']], ['org-b', ['', 'Other']]]) {
  for (const metric of ['count', 'revenue']) {
    for (const group of [true, false]) {
      for (const coach of coaches) {
        const { body, answers, measure } = bookingLesson(org, metric, group, coach)
        const result = await request(bookings, api + '/load', 200, {
          body, headers: { 'x-organisation-id': org },
        })
        assert.deepEqual(rows(result).map(row => [
          group ? row['Bookings.coach'] : 'Total', Number(row[measure]),
        ]), answers)
        tested++
      }
    }
  }
}
console.log(tested, 'offline lesson combinations matched the booking Worker')

// Replay the JSON examples as printed so edits to the course get tested too.
const examples = (lesson) => {
  const text = readFileSync(join(here, 'markdown', lesson + '.md'), 'utf8')
  return [...text.matchAll(/```json\n([\s\S]*?)```/g)].map(match => JSON.parse(match[1]))
}
const [byCoach, byDate, byWeek] = examples('15-queries')
assert.equal(Number((await sample(byCoach.query))[0]['Bookings.count']), 2)
assert.equal(Number((await sample(byDate.query))[0]['Bookings.count']), 3)
assert.equal((await sample(byWeek.query)).length, 2)
const [pair, inspectEvent] = examples('16-collect')
await request(receiver, '/v1/batch', 200, { env, body: pair })
assert.deepEqual(sent.at(-1).map(row => row.message_id), ['lesson-start-001', 'lesson-paid-001'])
assert.equal(sent.at(-1)[1].properties.orderId, 'o19')
await query(inspectEvent.sql)
const [journey] = examples('17-journeys')
await request(worker, api + '/load', 200, { env: config, body: journey })
assert.match(calls.at(-1).query, /group by/i)
assert.match(calls.at(-1).query, /user_id/)
console.log('Course booking, checkout, inspection and event grouping examples passed')

const shopDb = sqlite(null, ['fixture.sql', 'reports.sql']
  .map(file => readFileSync(join(here, 'shop', file), 'utf8')).join('\n'))
const north = shop.shopApp(shopDb, 'north')
const south = shop.shopApp(shopDb, 'south')
async function shopReport(app, body, fields, expected) {
  const data = rows(await request(app, api + '/load', 200, {
    headers: { 'x-organisation-id': 'south' }, body,
  }))
  assert.deepEqual(data.map(row => fields.map(key => String(row[key]))), expected)
}
const [salesReport, totalReport] = examples('20-store')
const [shopBatch, checkoutReport] = examples('21-friction')
const [deliveryReport, repeatReport] = examples('22-loyalty')
const byCategory = ['Sales.category', 'Sales.orders', 'Sales.units', 'Sales.netCents']
await shopReport(north, salesReport, byCategory, [['mug','4','4','4500'],['tee','2','3','7000']])
await shopReport(south, salesReport, byCategory, [['tee','1','1','99999']])
await shopReport(north, totalReport, byCategory.slice(1), [['5','7','11500']])
await request(receiver, '/v1/batch', 200, { env, body: shopBatch })
assert.deepEqual(sent.at(-1).map(row => row.properties.attemptId), ['a','a','a'])
await shopReport(north, checkoutReport, ['Checkout.outcome','Checkout.attempts'],
  [['blocked','1'],['paid','4'],['pending','1'],['recovered','1'],['unexplained','1']])
await shopReport(north, deliveryReport, ['Delivery.orders','Delivery.tickets','Delivery.affected','Delivery.unresolved'],
  [['4','3','2','1']])
await shopReport(north, repeatReport, ['Repeat.outcome','Repeat.buyers'],
  [['pending','1'],['repeat','1'],['single','2']])
console.log('Storefront sales, isolation, checkout, delivery and repeat purchase checks passed')
