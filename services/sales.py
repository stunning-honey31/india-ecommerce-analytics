from services.db import run_query


def get_revenue_by_month(state=None, conn=None):
    query = """
        SELECT strftime('%Y-%m', o.order_date) AS month,
               SUM(oi.amount) AS revenue
        FROM orders o
        JOIN order_items oi ON o.order_id = oi.order_id
        WHERE o.status NOT LIKE 'Cancelled%'
          AND (? IS NULL OR o.ship_state = ?)
        GROUP BY month
        ORDER BY month
    """
    return run_query(query, (state, state), conn)


def get_top_categories(limit=10, conn=None):
    query = """
        SELECT p.category, SUM(oi.amount) AS revenue
        FROM order_items oi
        JOIN products p ON oi.sku = p.sku
        JOIN orders o ON oi.order_id = o.order_id
        WHERE o.status NOT LIKE 'Cancelled%'
        GROUP BY p.category
        ORDER BY revenue DESC
        LIMIT ?
    """
    return run_query(query, (limit,), conn)


def get_kpis(conn=None):
    query = """
        SELECT COUNT(DISTINCT o.order_id) AS total_orders,
               ROUND(SUM(oi.amount), 2) AS revenue,
               ROUND(SUM(oi.amount) * 1.0 / COUNT(DISTINCT o.order_id), 2) AS avg_order_value
        FROM orders o
        JOIN order_items oi ON o.order_id = oi.order_id
        WHERE o.status NOT LIKE 'Cancelled%'
    """
    return run_query(query, (), conn)


def get_orders_by_state(conn=None):
    query = """
        SELECT o.ship_state,
               COUNT(DISTINCT o.order_id) AS orders,
               ROUND(SUM(oi.amount), 2) AS revenue
        FROM orders o
        JOIN order_items oi ON o.order_id = oi.order_id
        WHERE o.status NOT LIKE 'Cancelled%'
        GROUP BY o.ship_state
        ORDER BY orders DESC
    """
    return run_query(query, (), conn)


def get_states(conn=None):
    query = """
        SELECT DISTINCT ship_state FROM orders
        WHERE ship_state IS NOT NULL
        ORDER BY ship_state
    """
    df = run_query(query, (), conn)
    return df["ship_state"].tolist()


def get_size_distribution(conn=None):
    query = """
        SELECT p.size, SUM(oi.qty) AS units
        FROM order_items oi
        JOIN products p ON oi.sku = p.sku
        WHERE p.size IS NOT NULL
        GROUP BY p.size
        ORDER BY units DESC
    """
    return run_query(query, (), conn)