.headers on
.mode column

--Email 1
SELECT menu_items.restaurant_id, menu_items.item_id, menu_items.name FROM menu_items
LEFT JOIN order_items ON menu_items.item_id = order_items.order_id
WHERE order_items.order_id IS NULL;
--I have listed the restaurant_id, as well as the item_id and its corressponding name.

--Email 2
SELECT orders.order_id, customers.customer_id FROM orders
LEFT JOIN reviews ON orders.order_id = reviews.order_id
LEFT JOIN customers ON orders.customer_id = customers.customer_id
WHERE reviews.review_id IS NULL;
--Listed the order_id and the customer_id in correspondence with the NULL reviews.


--Email 3
SELECT customers.name, customers.email FROM customers 
LEFT JOIN loyalty_accounts ON customers.customer_id = loyalty_accounts.customer_id 
WHERE loyalty_accounts.account_id IS NULL;
--Noted down the name and email of customers that haven't opened a loyalty account.

--Email 4 
SELECT restaurants.name, COUNT(orders.order_id) FROM restaurants
LEFT JOIN orders ON restaurants.restaurant_id = orders.restaurant_id 
GROUP BY restaurants.name
ORDER BY COUNT(orders.order_id) DESC;
--Created a query that displays the restaurant name, with the AGG values of orders made, busiest first.


--Email 5
SELECT restaurants.name, COUNT(menu_items.item_id) FROM restaurants 
LEFT JOIN menu_items ON restaurants.restaurant_id = menu_items.restaurant_id
GROUP BY restaurants.name
ORDER BY COUNT(menu_items.item_id) ASC;
--Listed the names and menu_items for each restaurant. smallest first, to largest.

--Email 6
SELECT c1.name AS customer_name, c2.name AS refferrer_name FROM customers c1
LEFT JOIN customers c2 ON c1.referred_by = c2.customer_id;
--Listed the names and the refferals. 

--Email 7
SELECT drivers.name, COUNT(orders.order_id) AS orders_completed FROM drivers 
INNER JOIN orders ON drivers.driver_id = orders.driver_id
WHERE orders.status = 'delivered'
GROUP BY drivers.name 
ORDER BY orders_completed ASC;
--Listed the names and the orders completed, asc order.

--Email 8
SELECT restaurants.name, reviews.review_id, COUNT(orders.order_id) AS orders_made FROM restaurants 
LEFT JOIN orders ON restaurants.restaurant_id = orders.restaurant_id
LEFT JOIN reviews ON orders.order_id = reviews.order_id
WHERE reviews.review_id IS NULL
GROUP BY restaurants.name;
--Listed the names, the null review ids, and the orders made.

--Email 9
SELECT customers.name, reward_transactions.reward_id FROM customers 
LEFT JOIN loyalty_accounts ON customers.customer_id = loyalty_accounts.customer_id
LEFT JOIN orders ON customers.customer_id = orders.customer_id
LEFT JOIN reward_transactions ON orders.order_id = reward_transactions.order_id 
WHERE loyalty_accounts.tier = 'gold'
GROUP BY customers.customer_id 
HAVING COUNT(reward_transactions.order_id) = 0;
 
