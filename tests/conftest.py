import sqlite3
from pathlib import Path

import pytest

SCHEMA = Path(__file__).resolve().parent.parent / "db" / "schema.sql"

def make_db():
    c = sqlite3.connect(":memory:")
    c.executescript(SCHEMA.read_text())
    return c

@pytest.fixture
def empty_conn():
    """A database with the tables but no rows."""
    c = make_db()
    yield c
    c.close()

@pytest.fixture
def conn():
    """A database with one shipped order worth 500."""
    c = make_db()
    c.execute(
        "INSERT INTO orders VALUES"
        "('A1','2022-04-01','Shipped','Amazon','Amazon.in',0,'Surat','Gujrat','395001')"
    )
    c.execute("INSERT INTO products VALUES ('S1','Shirt','M')")
    c.execute(
        "INSERT INTO order_items (order_id, sku, qty, amount)"
        " VALUES ('A1','S1',2,500)"
    )
    c.commit()
    yield c
    c.close()