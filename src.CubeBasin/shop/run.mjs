import { DatabaseSync } from 'node:sqlite'
import { readFileSync } from 'node:fs'
import assert from 'node:assert/strict'
const db = new DatabaseSync(':memory:')
for (const file of ['fixture.sql', 'reports.sql'])
  db.exec(readFileSync(new URL(file, import.meta.url), 'utf8'))

function check(title, sql, expected, store = 'north') {
  const rows = db.prepare(sql).all(store)
  assert.deepEqual(rows.map(Object.values), expected)
  console.log(title)
  console.table(rows)
}
const sales = `SELECT category, count(distinct order_id) AS orders, sum(qty) AS units,
  sum(net_cents) AS net FROM sales_lines WHERE store=? GROUP BY category ORDER BY category`
check('Sales in cents',sales,[['mug',4,4,4500],['tee',2,3,7000]])
check('Other store',sales,[['tee',1,1,99999]],'south')
check('Basket check',`SELECT count(distinct order_id) AS orders, count(*) AS lines,
  sum(qty) AS units, sum(qty*unit_cents) AS gross, sum(discount_cents) AS discounts,
  sum(refund_cents) AS refunds, sum(net_cents) AS net FROM sales_lines WHERE store=?`,
  [[5,6,7,13500,500,1500,11500]])
check('Checkout',`SELECT outcome,count(*) AS attempts FROM checkout WHERE store=?
  GROUP BY outcome ORDER BY outcome`,[['blocked',1],['paid',4],['pending',1],['recovered',1],['unexplained',1]])
check('Delivery follow-up',`SELECT order_id,tickets,affected,open_issue FROM success WHERE store=?
  ORDER BY order_id`,[['A',0,0,0],['B',1,1,0],['C',2,1,1],['D',0,0,0]])
check('Repeat purchase',`SELECT customer,outcome FROM repeat_buyers WHERE store=?
  ORDER BY customer`,[['Ada','repeat'],['Ben','single'],['Chi','single'],['Dev','pending']])
db.close()
