// Run the published Rust example through a local Worker and an ephemeral D1 binding.
import { createRequire } from 'node:module'
import { resolve, join } from 'node:path'
import { readFileSync } from 'node:fs'
import assert from 'node:assert/strict'

const dir = resolve(process.argv[2])
const { Miniflare, convertV4MiniflareOptions = x => x } = createRequire(join(dir, 'package.json'))(process.env.MINIFLARE_MODULE ?? 'miniflare')
const build = join(dir, 'build')
const requests = JSON.parse(readFileSync(0, 'utf8'))
for (const store of ['north', 'south']) {
  const mf = new Miniflare(convertV4MiniflareOptions({
    modules: [{type:"ESModule",path:join(build,"index.js")},{type:"CompiledWasm",path:join(build,"index_bg.wasm")}],
    modulesRoot: build,
    compatibilityDate: '2026-06-01',
    bindings: { DEMO_STORE: store },
    d1Databases: ['DB'],
  }))
  try {
    const db = await mf.getD1Database('DB')
    for (const file of ['fixture.sql', 'reports.sql']) {
      const sql = readFileSync(new URL('./shop/' + file, import.meta.url), 'utf8')
      // These two fixtures contain no embedded semicolons.
      for (const stmt of sql.replace(/^--.*$/gm, '').split(';')) {
        if (stmt.trim()) await db.prepare(stmt).run()
      }
    }
    const post = body => mf.dispatchFetch('http://shop.test/cubejs-api/v1/load', {
      method: 'POST',
      headers: {'Content-Type':'application/json', 'x-organisation-id': store === 'north' ? 'south' : 'north'},
      body: JSON.stringify(body),
    })
    for (const [body, scope, expected] of requests) {
      if (scope !== store) continue
      const response = await post(body)
      const text = await response.text()
      assert.equal(response.status, 200, text)
      const keys = [...(body.query.dimensions ?? []), ...body.query.measures]
      assert.deepEqual(JSON.parse(text).data, expected.map(row =>
        Object.fromEntries(keys.map((key,i)=>[key,row[i]]))))
    }
    const bad = await post({query:{...requests[0][0].query,filters:[]}})
    assert.equal(bad.status,400)
    await bad.text()
    console.log(store, 'local Worker and D1 checks passed')
  } finally {
    await mf.dispose()
  }
}
