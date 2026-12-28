-- The views below are reporting definitions. Select one authorized store when reading.
CREATE VIEW checkout AS
SELECT a.store,a.attempt,
 CASE WHEN datetime(a.started,'+1 hour') > '2026-03-01 00:00:00' THEN 'pending'
      WHEN o.paid >= a.started AND datetime(o.paid) < datetime(a.started,'+1 hour')
        THEN CASE WHEN count(b.reason)>0 THEN 'recovered' ELSE 'paid' END
      WHEN count(b.reason)>0 THEN 'blocked'
      ELSE 'unexplained' END AS outcome
FROM attempts a LEFT JOIN orders o USING(store,order_id)
LEFT JOIN blocks b ON b.store=a.store AND b.attempt=a.attempt
 AND b.occurred>=a.started AND datetime(b.occurred)<datetime(a.started,'+1 hour')
 AND (o.paid IS NULL OR b.occurred<o.paid)
GROUP BY a.store,a.attempt;

CREATE VIEW success AS
SELECT o.store,o.order_id,count(c.case_id) AS tickets,
       count(c.case_id)>0 AS affected,
       max(c.case_id IS NOT NULL AND (c.resolved IS NULL OR c.resolved>='2026-03-01')) AS open_issue
FROM orders o LEFT JOIN lines l USING(store,order_id)
LEFT JOIN cases c ON c.store=l.store AND c.line_id=l.line_id
 AND c.opened>=o.delivered AND c.opened<date(o.delivered,'+7 days')
WHERE date(o.delivered,'+7 days') <= '2026-03-01'
GROUP BY o.store,o.order_id;

CREATE VIEW repeat_buyers AS
WITH first_paid AS (
  SELECT store,customer,min(paid) AS origin FROM orders
  WHERE paid<'2026-03-01' GROUP BY store,customer
)
SELECT f.store,f.customer,f.origin,
 CASE WHEN datetime(f.origin,'+30 days') > '2026-03-01 00:00:00' THEN 'pending'
      WHEN EXISTS (SELECT 1 FROM orders o
       WHERE o.store=f.store AND o.customer=f.customer AND o.paid>f.origin
       AND datetime(o.paid)<datetime(f.origin,'+30 days')) THEN 'repeat'
      ELSE 'single' END AS outcome
FROM first_paid f;
