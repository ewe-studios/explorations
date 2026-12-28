// Teaching adapter. Only the test host chooses the store, never a request header.
import { eq } from 'drizzle-orm'
import { drizzle, type AnyD1Database } from 'drizzle-orm/d1'
import { integer, sqliteTable, text } from 'drizzle-orm/sqlite-core'
import { defineCube } from 'drizzle-cube/server'
import { createCubeApp } from 'drizzle-cube/adapters/hono'

// Read-only mappings of the SQL views in this directory.
const sales = sqliteTable('sales_lines', {
  store: text('store').notNull(),
  orderId: text('order_id').notNull(),
  category: text('category').notNull(),
  sku: text('sku').notNull(),
  qty: integer('qty').notNull(),
  net: integer('net_cents').notNull(),
})
const checkout = sqliteTable('checkout', {
  store: text('store').notNull(),
  attempt: text('attempt').notNull(),
  outcome: text('outcome').notNull(),
})
const success = sqliteTable('success', {
  store: text('store').notNull(),
  orderId: text('order_id').notNull(),
  tickets: integer('tickets').notNull(),
  affected: integer('affected').notNull(),
  openIssue: integer('open_issue').notNull(),
})
const repeat = sqliteTable('repeat_buyers', {
  store: text('store').notNull(),
  customer: text('customer').notNull(),
  outcome: text('outcome').notNull(),
})
const schema = { sales, checkout, success, repeat }

const salesCube = defineCube('Sales', {
  sql: ctx => ({ from: sales, where: eq(sales.store, ctx.securityContext.store as string) }),
  measures: {
    units: { name: 'units', type: 'sum', sql: sales.qty },
    orders: { name: 'orders', type: 'countDistinct', sql: sales.orderId },
    netCents: { name: 'netCents', type: 'sum', sql: sales.net },
  },
  dimensions: {
    category: { name: 'category', type: 'string', sql: sales.category },
    sku: { name: 'sku', type: 'string', sql: sales.sku },
  },
})
const checkoutCube = defineCube('Checkout', {
  sql: ctx => ({ from: checkout, where: eq(checkout.store, ctx.securityContext.store as string) }),
  measures: { attempts: { name: 'attempts', type: 'count', sql: checkout.attempt } },
  dimensions: { outcome: { name: 'outcome', type: 'string', sql: checkout.outcome } },
})
const deliveryCube = defineCube('Delivery', {
  sql: ctx => ({ from: success, where: eq(success.store, ctx.securityContext.store as string) }),
  measures: {
    orders: { name: 'orders', type: 'count', sql: success.orderId },
    tickets: { name: 'tickets', type: 'sum', sql: success.tickets },
    affected: { name: 'affected', type: 'sum', sql: success.affected },
    unresolved: { name: 'unresolved', type: 'sum', sql: success.openIssue },
  },
  dimensions: {},
})
const repeatCube = defineCube('Repeat', {
  sql: ctx => ({ from: repeat, where: eq(repeat.store, ctx.securityContext.store as string) }),
  measures: { buyers: { name: 'buyers', type: 'count', sql: repeat.customer } },
  dimensions: { outcome: { name: 'outcome', type: 'string', sql: repeat.outcome } },
})

export function shopApp(d1: AnyD1Database, store: 'north' | 'south') {
  return createCubeApp({
    cubes: [salesCube, checkoutCube, deliveryCube, repeatCube],
    drizzle: drizzle(d1, { schema }) as any, schema, engineType: 'sqlite',
    extractSecurityContext: async () => ({ store }),
  })
}
