// Executable example for markdown/08-live-history.md. No network or production data.
import assert from 'node:assert/strict'
import { DatabaseSync } from 'node:sqlite'

const db = new DatabaseSync(':memory:')
db.exec(`
  CREATE TABLE ledger(
    tenant TEXT NOT NULL, pos INTEGER NOT NULL, effective_day TEXT NOT NULL,
    currency TEXT NOT NULL, delta INTEGER NOT NULL, PRIMARY KEY(tenant,pos)
  ) STRICT;
  CREATE TABLE deliveries AS SELECT * FROM ledger WHERE 0;
  INSERT INTO ledger VALUES
    ('a',41,'Mon','USD',500), ('a',42,'Mon','USD',700),
    ('a',43,'Tue','USD',300), ('a',44,'Mon','USD',-100),
    ('a',45,'Wed','EUR',600), ('b',41,'Mon','USD',9999);
  CREATE VIEW history AS SELECT DISTINCT * FROM deliveries;
`)
const send = db.prepare(
  'INSERT INTO deliveries SELECT * FROM ledger WHERE tenant=? AND pos=?',
)
const read = db.prepare(`
  SELECT * FROM ledger WHERE tenant=? AND pos BETWEEN 41 AND ? ORDER BY pos
`)
const versions = db.prepare('SELECT * FROM history WHERE tenant=? AND pos=?')
const combined = db.prepare(`
  WITH facts AS (
    SELECT * FROM history WHERE tenant=? AND pos BETWEEN 41 AND ?
    UNION ALL
    SELECT * FROM ledger WHERE tenant=? AND pos>? AND pos<=?
  )
  SELECT currency, effective_day, SUM(delta) AS amount
  FROM facts GROUP BY currency, effective_day ORDER BY currency, effective_day
`)
function report(tenant, high) {
  // This single connection holds both sides still for the example.
  // A distributed reader needs an immutable history snapshot and a stable ledger view.
  assert.ok(Number.isSafeInteger(high) && high >= 40)
  const live = read.all(tenant, high)
  assert.equal(live.length, high - 40, 'missing ledger position')
  let cutoff = 40
  for (const change of live) {
    const matches = versions.all(tenant, change.pos)
    if (!matches.length) break
    assert.equal(matches.length, 1, 'conflicting history')
    assert.deepEqual(matches[0], change, 'payload mismatch')
    cutoff = change.pos
  }
  const rows = combined.all(tenant, cutoff, tenant, cutoff, high)
  return [
    cutoff,
    rows.map(({ currency, effective_day, amount }) => [
      currency,
      effective_day,
      amount,
    ]),
  ]
}
const usd = [
  ['USD', 'Mon', 1100],
  ['USD', 'Tue', 300],
]
assert.deepEqual(report('a', 44), [40, usd])
for (const pos of [43, 41, 41]) send.run('a', pos)
send.run('b', 41)
assert.deepEqual(report('a', 44), [41, usd])
assert.deepEqual(report('b', 41), [41, [['USD', 'Mon', 9999]]])
send.run('a', 42)
assert.deepEqual(report('a', 44), [43, usd])
send.run('a', 44)
send.run('a', 45)
assert.deepEqual(report('a', 44), [44, usd])
assert.deepEqual(report('a', 45), [45, [['EUR', 'Wed', 600], ...usd]])
assert.throws(() => report('a', 46), /missing ledger position/)
db.exec("INSERT INTO deliveries VALUES ('a',42,'Mon','USD',699)")
assert.throws(() => report('a', 44), /conflicting history/)
db.exec("DELETE FROM deliveries WHERE tenant='a' AND pos=42 AND delta=700")
assert.throws(() => report('a', 44), /payload mismatch/)
db.close()
console.log(
  'Cutoffs 40, 41, 43 and 44 preserve USD 1400. Tenant, currency, gap and conflict checks passed.',
)
