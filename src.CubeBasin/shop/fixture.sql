-- Synthetic USD storefront. Times are UTC. Report cutoff is 2026-03-01 00:00.
CREATE TABLE orders (
  store TEXT, order_id TEXT, customer TEXT, paid TEXT, delivered TEXT,
  PRIMARY KEY (store, order_id)
) STRICT;
INSERT INTO orders VALUES
 ('north','A','Ada','2026-01-01 10:00','2026-01-04'),
 ('north','B','Ben','2026-01-05 10:00','2026-01-08'),
 ('north','C','Chi','2026-01-10 10:00','2026-01-13'),
 ('north','D','Ada','2026-01-20 10:00','2026-01-24'),
 ('north','E','Dev','2026-02-25 10:00',NULL),
 ('south','A','Ben','2026-01-01 10:00','2026-01-02');

CREATE TABLE lines (
  store TEXT, order_id TEXT, line_id TEXT, category TEXT, sku TEXT,
  qty INTEGER, unit_cents INTEGER, discount_cents INTEGER,
  PRIMARY KEY(store,line_id),
  FOREIGN KEY(store,order_id) REFERENCES orders(store,order_id)
) STRICT;
INSERT INTO lines VALUES
 ('north','A','A1','tee','ocean-M',2,2500,500),
 ('north','A','A2','mug','sun-12',1,1500,0),
 ('north','B','B1','mug','sun-12',1,1500,0),
 ('north','C','C1','tee','ocean-L',1,2500,0),
 ('north','D','D1','mug','moon-12',1,1500,0),
 ('north','E','E1','mug','sun-12',1,1500,0),
 ('south','A','A1','tee','ocean-M',1,99999,0);

-- Two verified partial credits on one line. Keep source IDs for replay protection.
CREATE TABLE credits (
  store TEXT, credit_id TEXT, line_id TEXT, cents INTEGER, posted TEXT,
  PRIMARY KEY(store,credit_id),
  FOREIGN KEY(store,line_id) REFERENCES lines(store,line_id)
) STRICT;
INSERT INTO credits VALUES
 ('north','r1','B1',500,'2026-01-09'), ('north','r2','B1',1000,'2026-01-11');

CREATE VIEW sales_lines AS
WITH refunds AS (
  SELECT store,line_id,sum(cents) AS refunded FROM credits
  WHERE posted < '2026-03-01' GROUP BY store,line_id
)
SELECT l.*, o.customer, o.paid, o.delivered, coalesce(r.refunded,0) AS refund_cents,
       qty*unit_cents-discount_cents-coalesce(r.refunded,0) AS net_cents
FROM lines l JOIN orders o USING(store,order_id)
LEFT JOIN refunds r USING(store,line_id)
WHERE o.paid < '2026-03-01';

CREATE TABLE cases (
  store TEXT, case_id TEXT, line_id TEXT, reason TEXT, opened TEXT,
  resolved TEXT, PRIMARY KEY(store,case_id),
  FOREIGN KEY(store,line_id) REFERENCES lines(store,line_id)
) STRICT;
INSERT INTO cases VALUES
 ('north','t1','B1','broken','2026-01-08','2026-01-11'),
 ('north','t2','C1','fit','2026-01-14','2026-01-16'),
 ('north','t3','C1','fit','2026-01-17',NULL);

-- The start log includes failed attempts. Only a committed order proves payment.
CREATE TABLE attempts (
 store TEXT, attempt TEXT, started TEXT, order_id TEXT, PRIMARY KEY(store,attempt),
 FOREIGN KEY(store,order_id) REFERENCES orders(store,order_id)
) STRICT;
INSERT INTO attempts VALUES
 ('north','a','2026-01-01 09:45','A'),('north','b','2026-01-05 09:45','B'),
 ('north','c','2026-01-10 09:45','C'),('north','d','2026-01-20 09:45','D'),
 ('north','e','2026-02-25 09:45','E'),('north','f','2026-02-26 09:45',NULL),
 ('north','g','2026-02-27 09:45',NULL),('north','h','2026-02-28 23:45',NULL);

CREATE TABLE blocks (store TEXT,attempt TEXT,reason TEXT,occurred TEXT,
 FOREIGN KEY(store,attempt) REFERENCES attempts(store,attempt)) STRICT;
INSERT INTO blocks VALUES
 ('north','a','declined','2026-01-01 09:47'),
 ('north','f','out_of_stock','2026-02-26 09:46'),
 ('north','f','out_of_stock','2026-02-26 09:49');
