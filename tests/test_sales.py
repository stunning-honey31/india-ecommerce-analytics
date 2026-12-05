from services.sales import get_top_categories, get_kpis, get_revenue_by_month
from services.orders import get_order_by_id

def test_top_categories(conn):
    df = get_top_categories(conn=conn)
    assert df.iloc[0]["category"] == "Shirt"
    assert df.iloc[0]["revenue"] == 500

def test_kpis_basic(conn):
    row = get_kpis(conn=conn).iloc[0]
    assert row["total_orders"] == 1
    assert row["revenue"] == 500

def test_cancelled_order_not_counted_as_revenue(conn):
    # add a cancelled order worth 300 to the existing shipped one
    conn.execute(
        "INSERT INTO orders VALUES "
        "('A2','2022-04-02','Cancelled','Amazon','Amazon.in',0,'Pune','Maharashtra','411001')"
    )
    conn.execute(
        "INSERT INTO order_items (order_id, sku, qty, amount) "
        "VALUES ('A2','S1',1,300)"
    )
    conn.commit()

    row = get_kpis(conn=conn).iloc[0]
    assert row["revenue"] == 500          # the 300 must not be included
    assert row["total_orders"] == 1

    monthly = get_revenue_by_month(conn=conn)
    assert monthly.iloc[0]["revenue"] == 500

def test_order_lookup(conn):
    df = get_order_by_id("A1", conn=conn)
    assert len(df) == 1
    assert df.iloc[0]["category"] == "Shirt"


def test_empty_database_top_categories(empty_conn):
    df = get_top_categories(conn=empty_conn)
    assert df.empty


def test_empty_database_kpis(empty_conn):
    row = get_kpis(conn=empty_conn).iloc[0]
    assert row["total_orders"] == 0


def test_unknown_order_id_returns_nothing(conn):
    df = get_order_by_id("DOES-NOT-EXIST", conn=conn)
    assert df.empty

