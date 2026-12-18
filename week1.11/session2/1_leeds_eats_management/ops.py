"""Operations: keeping orders moving between restaurants, drivers and customers.

Main tables: orders, restaurants, drivers, menu_items.
"""

# You can use this in the form: ask_int("Please enter the customer id: ") and it will gather the user input safely for you
from db import ask_int


def restaurants_with_no_orders(conn):
    """List every restaurant that has never received an order.

    Shows each restaurant's ID and name, sorted by name. If there are none,
    says so instead of printing an empty list.

    FINISHED: use this as a model for the others.
    """
    query = """
        SELECT r.restaurant_id, r.name
        FROM restaurants r
        LEFT JOIN orders o ON r.restaurant_id = o.restaurant_id
        WHERE o.order_id IS NULL
        ORDER BY r.name;
    """
    rows = conn.execute(query).fetchall()

    if not rows:
        print("Every restaurant has had at least one order.")
        return

    print(f"{len(rows)} restaurant(s) with no orders:")
    for restaurant_id, name in rows:
        print(f"  {restaurant_id:>4}  {name}") # :>4 is a formatter which makes sure the id is always padded to 4 wide - useful for displaying IDs :)


def busiest_restaurants(conn):
    """Show the 5 restaurants with the most orders.

    Shows each restaurant's name and number of orders, busiest first.
    """

    query = """
        SELECT restaurants.name ,COUNT(orders.order_id) AS total_orders
        FROM restaurants JOIN orders ON restaurants.restaurant_id = orders.restaurant_id
        GROUP BY restaurants.name
        ORDER BY total_orders DESC LIMIT 5;

    """
    rows = conn.execute(query).fetchall()

    print(f"{len(rows)} restaurant(s) with the most orders:")
    for name, total_orders in rows:
        print(f"  {name}  {total_orders}") # :>4 is a formatter which makes sure the id is always padded to 4 wide - useful for displaying IDs :)


def orders_waiting_for_a_driver(conn):
    """List the orders that don't have a driver yet.

    Shows the order ID, the restaurant's name and the order time, oldest
    first, so the longest-waiting orders are at the top.
    """

    query = """
        SELECT orders.order_id, restaurants.name, orders.order_time 
        FROM orders LEFT JOIN restaurants ON orders.restaurant_id = restaurants.restaurant_id
        WHERE driver_id IS NULL
        ORDER BY orders.order_time;
    """
    rows = conn.execute(query).fetchall()

    if not rows:
        print("Every order has a driver");
        return

    print(f"{len(rows)} orders(s) that don't have a driver yet:")
    for order_id, name, order_time in rows:
        print(f"  {order_id:>4}  {name}  {order_time}") # :>4 is a formatter which makes sure the id is always padded to 4 wide - useful for displaying IDs :)
    


def assign_driver(conn):
    """Assign a driver to an order.

    Asks for an order ID and a driver ID, updates the order and saves the
    change. Confirms it worked. If the order or driver doesn't exist, tells
    the user instead of crashing.
    """


    order_id = input("Please enter the order_id. ")
    driver_id = input("Please enter the driver_id. ")
    try:
        order = int(order_id)
        driver = int(driver_id)

        query = "SELECT order_id, driver_id FROM orders WHERE order_id = ? AND driver_id = ?;"
        rows = conn.execute(query, (order, driver))

        if not rows:
            print("No such order_id or driver_id.");
            return

        print(f"{len(rows)} driver_id and order_id")
        for driver_id, order_id in rows:
            print(f"  {driver_id:>3}  {order_id:>4}") # :>4 is a formatter which makes sure the id is always padded to 4 wide - useful for displaying IDs :)

        updated_driver_id = input("Please enter the updated driver_id. ")
        try:
            newDriver = int(updated_driver_id)
            update = "UPDATE orders SET driver_id WHERE driver_id = ?;"
            conn.execute(update, (newDriver))
            conn.commit
            conn.close
        except ValueError:
            print("Error: that is not a valid data type. ")

    except ValueError:
        print("Error: that is not a valid data type. ")

      
    


def mark_delivered(conn):
    """Set an order's status to delivered.

    Asks for an order ID, updates it and saves the change. If no order has
    that ID, tells the user nothing was changed.
    """
    print("Not written yet.")


def add_menu_item(conn):
    """Add a new dish to a restaurant's menu.

    Asks for the restaurant ID, the dish name, the price and whether it's
    vegetarian. Adds the dish, saves it and shows its new item ID. If the
    restaurant doesn't exist or the price isn't above 0, tells the user.
    """
    print("Not written yet.")


MENU = [
    ("Restaurants with no orders", restaurants_with_no_orders),
    ("Busiest restaurants", busiest_restaurants),
    ("Orders waiting for a driver", orders_waiting_for_a_driver),
    ("Assign a driver to an order", assign_driver),
    ("Mark an order as delivered", mark_delivered),
    ("Add a menu item", add_menu_item),
]
