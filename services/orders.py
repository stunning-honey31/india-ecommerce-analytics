from services.db import run_query


def get_cancellation_by_fulfilment(conn=None):
    query = """
        SELECT fulfilment,
               COUNT(*) AS total_orders,
               SUM(CASE WHEN status LIKE 'Cancelled%' THEN 1 ELSE 0 END) AS cancelled_orders,
               ROUND(100.0 * SUM(CASE WHEN status LIKE 'Cancelled%' THEN 1 ELSE 0 END)
                     / COUNT(*), 2) AS cancel_rate_pct
        FROM orders
        GROUP BY fulfilment
    """
    return run_query(query, (), conn)


def get_order_by_id(order_id, conn=None):
    query = """
        SELECT o.order_id, o.order_date, o.status, o.ship_city, o.ship_state,
               p.category, p.size, oi.qty, oi.amount
        FROM orders o
        JOIN order_items oi ON o.order_id = oi.order_id
        LEFT JOIN products p ON oi.sku = p.sku
        WHERE o.order_id = ?
    """
    return run_query(query, (order_id,), conn)

def get_sample_order_ids(limit=5, conn=None):
    query = "SELECT order_id FROM orders LIMIT ?"
    df = run_query(query, (limit,), conn)
    return df["order_id"].tolist()