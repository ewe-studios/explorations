// Offline probes. Run only against a trusted checkout. No Worker, token or cloud connection.
import { readFileSync } from 'node:fs'
import { resolve } from 'node:path'
import { pathToFileURL } from 'node:url'
import { DatabaseSync } from 'node:sqlite'
import assert from 'node:assert/strict'

const root = process.argv[2] ?? '/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin'
const source = path => readFileSync(resolve(root, path), 'utf8')
const db = new DatabaseSync(':memory:')
db.exec(source('basin-cube/workers/app/migrations/0001_bookings.sql'))
const groups = db.prepare(`SELECT coach,count(*),sum(amount) FROM bookings
  WHERE org_id = ? GROUP BY coach ORDER BY coach`)
groups.setReturnArrays(true)
assert.deepEqual(groups.all('org-a'), [['Nok', 2, 600], ['Remy', 2, 1200]])
assert.deepEqual(groups.all('org-b'), [['Other', 1, 9999]])
db.close()

const core = await import(pathToFileURL(resolve(root, 'icelight/packages/core/src/validation.ts')))
const track = {type:'track', event:'Purchase Completed', userId:'u1', messageId:'m1', properties:{revenue:50}}
assert.equal(core.validateBatch({batch:[track,track]}).valid, true)
assert.match(core.validateBatch({batch:[track,{}]}).errors[0], /^batch\[1\]/)
const received = '2026-10-01T11:00:00.000Z'
const flat = core.flattenEvent({...track,timestamp:'bad'},received)
assert.equal(flat.timestamp,received)
assert.equal(flat.message_id,'m1')
assert.equal(flat.properties.revenue,50)
assert.equal(core.validateEvent({type:'group', userId:'u1'}).valid,false)
assert.equal('group_id' in core.flattenEvent({type:'group', userId:'u1',groupId:'g1'},received),false)

// Extract just the pure helpers, without importing the proxy or its network dependencies.
const adapter = source('icelight/workers/query-api/src/query/basin-drizzle.ts')
const start = adapter.indexOf('export function formatValue')
const end = adapter.indexOf('export function createBasinDrizzle')
assert.ok(start >= 0 && end > start)
const { stripTypeScriptTypes } = await import('node:module')
const code = stripTypeScriptTypes(adapter.slice(start,end))
const proxy = await import('data:text/javascript;base64,' + Buffer.from(code).toString('base64'))
assert.equal(proxy.inlineParams("SELECT '$1', $10, $1", ["O'Neil",2,3,4,5,6,7,8,9,10]), "SELECT '$1', 10, 'O''Neil'")
assert.throws(() => proxy.inlineParams('SELECT $2',[1]),/Missing value/)
assert.deepEqual(proxy.rewriteForBasin('select x from t limit 10 offset 20'),{sql:'select x from t limit 30',skipRows:20})
assert.deepEqual(proxy.rowsToArrays([{b:2,a:1}],['a','b']),[[1,2]])
console.log('Booking fixtures, event validation, flattening and proxy checks passed.')
