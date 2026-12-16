.headers on
.mode column

--Drivers who have never delivered an order
SELECT drivers.name, orders.status FROM drivers 
LEFT JOIN orders ON drivers.driver_id = orders.driver_id
WHERE orders.status IS NULL;

--Menu items that have never been ordered
SELECT menu_items.name, order_items.order_id FROM menu_items 
LEFT JOIN order_items ON menu_items.item_id = order_items.item_id
WHERE order_items.order_id IS NULL;

--Orders that don't have a review
SELECT orders.order_id, reviews.comment FROM orders
LEFT JOIN reviews ON orders.order_id = reviews.order_id
WHERE reviews.comment IS NULL;

