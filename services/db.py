import sqlite3
import pandas as pd
import streamlit as st


def get_connection():
    return sqlite3.connect("db/shop.db", check_same_thread=False)


@st.cache_data
def _cached_query(query, params):
    conn = get_connection()
    try:
        return pd.read_sql_query(query, conn, params=params)
    finally:
        conn.close()


def run_query(query, params=(), conn=None):
    """Run a SQL query and return a DataFrame.

    If a connection is passed in (as tests do), use it directly.
    Otherwise use the real database, with caching for the app.
    """
    if conn is not None:
        return pd.read_sql_query(query, conn, params=params)
    return _cached_query(query, params)