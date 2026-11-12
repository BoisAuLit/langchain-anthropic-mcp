{
 "nbformat": 4,
 "nbformat_minor": 5,
 "metadata": {
  "jupytext": {
   "main_language": "python",
   "notebook_metadata_filter": "-all",
   "cell_metadata_filter": "-all",
   "text_representation": {
    "extension": ".py",
    "format_name": "light"
   }
  }
 },
 "cells": [
  {
   "id": "35084a59",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "from __future__ import annotations",
   "outputs": []
  },
  {
   "id": "359b0e00",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "import sqlite3\nfrom pathlib import Path\nfrom typing import Any",
   "outputs": []
  },
  {
   "id": "4b3df046",
   "cell_type": "code",
   "metadata": {
    "lines_to_next_cell": 2
   },
   "execution_count": null,
   "source": "from apparel_agent.data.seed_data import (\n    COUPONS,\n    CUSTOMERS,\n    INVENTORY,\n    ORDERS,\n    PRODUCTS,\n    TRACKING_EVENTS,\n)",
   "outputs": []
  },
  {
   "id": "1bba2dea",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "SCHEMA = [\n    \"\"\"\n    CREATE TABLE IF NOT EXISTS products (\n        id TEXT PRIMARY KEY,\n        name TEXT NOT NULL,\n        category TEXT NOT NULL,\n        color TEXT NOT NULL,\n        fabric TEXT NOT NULL,\n        description TEXT NOT NULL DEFAULT '',\n        price REAL NOT NULL,\n        available INTEGER NOT NULL,\n        returnable INTEGER NOT NULL,\n        final_sale INTEGER NOT NULL,\n        care TEXT NOT NULL DEFAULT ''\n    )\n    \"\"\",\n    \"\"\"\n    CREATE TABLE IF NOT EXISTS product_colors (\n        product_id TEXT NOT NULL,\n        color TEXT NOT NULL,\n        PRIMARY KEY (product_id, color),\n        FOREIGN KEY (product_id) REFERENCES products(id)\n    )\n    \"\"\",\n    \"\"\"\n    CREATE TABLE IF NOT EXISTS product_sizes (\n        product_id TEXT NOT NULL,\n        size TEXT NOT NULL,\n        PRIMARY KEY (product_id, size),\n        FOREIGN KEY (product_id) REFERENCES products(id)\n    )\n    \"\"\",\n    \"\"\"\n    CREATE TABLE IF NOT EXISTS inventory (\n        product_id TEXT NOT NULL,\n        size TEXT NOT NULL,\n        store_id TEXT NOT NULL,\n        quantity INTEGER NOT NULL,\n        PRIMARY KEY (product_id, size, store_id),\n        FOREIGN KEY (product_id) REFERENCES products(id)\n    )\n    \"\"\",\n    \"\"\"\n    CREATE TABLE IF NOT EXISTS customers (\n        customer_id TEXT PRIMARY KEY,\n        name TEXT NOT NULL,\n        email TEXT NOT NULL\n    )\n    \"\"\",\n    \"\"\"\n    CREATE TABLE IF NOT EXISTS orders (\n        order_id TEXT PRIMARY KEY,\n        email TEXT NOT NULL,\n        customer_id TEXT NOT NULL,\n        status TEXT NOT NULL,\n        tracking_number TEXT NOT NULL,\n        carrier TEXT NOT NULL,\n        placed_at TEXT NOT NULL,\n        estimated_delivery TEXT\n    )\n    \"\"\",\n    \"\"\"\n    CREATE TABLE IF NOT EXISTS order_items (\n        order_id TEXT NOT NULL,\n        product_id TEXT NOT NULL,\n        size TEXT NOT NULL,\n        delivered_days_ago INTEGER NOT NULL,\n        PRIMARY KEY (order_id, product_id, size),\n        FOREIGN KEY (order_id) REFERENCES orders(order_id),\n        FOREIGN KEY (product_id) REFERENCES products(id)\n    )\n    \"\"\",\n    \"\"\"\n    CREATE TABLE IF NOT EXISTS tracking_events (\n        id INTEGER PRIMARY KEY AUTOINCREMENT,\n        order_id TEXT NOT NULL,\n        event_time TEXT NOT NULL,\n        status TEXT NOT NULL,\n        location TEXT NOT NULL,\n        message TEXT NOT NULL,\n        FOREIGN KEY (order_id) REFERENCES orders(order_id)\n    )\n    \"\"\",\n    \"\"\"\n    CREATE TABLE IF NOT EXISTS coupons (\n        code TEXT PRIMARY KEY,\n        discount_rate REAL NOT NULL\n    )\n    \"\"\",\n    \"\"\"\n    CREATE TABLE IF NOT EXISTS reservations (\n        reservation_id TEXT PRIMARY KEY,\n        customer_id TEXT NOT NULL,\n        product_id TEXT NOT NULL,\n        size TEXT NOT NULL,\n        store_id TEXT NOT NULL,\n        FOREIGN KEY (product_id) REFERENCES products(id)\n    )\n    \"\"\",\n    \"\"\"\n    CREATE TABLE IF NOT EXISTS carts (\n        cart_id TEXT PRIMARY KEY,\n        customer_id TEXT NOT NULL,\n        coupon_code TEXT,\n        discount REAL NOT NULL DEFAULT 0,\n        subtotal REAL NOT NULL,\n        total REAL NOT NULL\n    )\n    \"\"\",\n    \"\"\"\n    CREATE TABLE IF NOT EXISTS cart_items (\n        cart_id TEXT NOT NULL,\n        product_id TEXT NOT NULL,\n        name TEXT NOT NULL,\n        size TEXT NOT NULL,\n        quantity INTEGER NOT NULL,\n        unit_price REAL NOT NULL,\n        line_total REAL NOT NULL,\n        FOREIGN KEY (cart_id) REFERENCES carts(cart_id),\n        FOREIGN KEY (product_id) REFERENCES products(id)\n    )\n    \"\"\",\n    \"\"\"\n    CREATE TABLE IF NOT EXISTS exchange_requests (\n        exchange_id TEXT PRIMARY KEY,\n        order_id TEXT NOT NULL,\n        product_id TEXT NOT NULL,\n        new_size TEXT NOT NULL,\n        status TEXT NOT NULL,\n        FOREIGN KEY (order_id) REFERENCES orders(order_id),\n        FOREIGN KEY (product_id) REFERENCES products(id)\n    )\n    \"\"\",\n    \"\"\"\n    CREATE TABLE IF NOT EXISTS refunds (\n        refund_id INTEGER PRIMARY KEY AUTOINCREMENT,\n        order_id TEXT NOT NULL,\n        amount REAL NOT NULL,\n        reason TEXT NOT NULL,\n        FOREIGN KEY (order_id) REFERENCES orders(order_id)\n    )\n    \"\"\",\n]",
   "outputs": []
  },
  {
   "id": "8930566d",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def connect(db_path: str | Path = \":memory:\") -> sqlite3.Connection:\n    connection = sqlite3.connect(str(db_path))\n    connection.row_factory = sqlite3.Row\n    connection.execute(\"PRAGMA foreign_keys = ON\")\n    return connection",
   "outputs": []
  },
  {
   "id": "5bfa18fb",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def create_seeded_connection(\n    db_path: str | Path = \":memory:\", *, reset: bool = False\n) -> sqlite3.Connection:\n    connection = connect(db_path)\n    initialize_database(connection, reset=reset)\n    return connection",
   "outputs": []
  },
  {
   "id": "c209a42f",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def initialize_database(connection: sqlite3.Connection, *, reset: bool = False) -> None:\n    if reset:\n        _drop_tables(connection)\n    for statement in SCHEMA:\n        connection.execute(statement)\n    _ensure_product_columns(connection)\n    seed_database(connection)\n    connection.commit()",
   "outputs": []
  },
  {
   "id": "dc8b6ae2",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def seed_database(connection: sqlite3.Connection) -> None:\n    \"\"\"Insert missing catalog, customer, and order rows.\n\n    Existing rows are left unchanged so a later initialize on an already-populated\n    database can fill refund-related tables without rewriting products, inventory,\n    or previously written agent tables (refunds, carts, reservations, exchanges).\n    \"\"\"\n    for product in PRODUCTS:\n        connection.execute(\n            \"\"\"\n            INSERT OR IGNORE INTO products\n            (id, name, category, color, fabric, description, price, available, returnable, final_sale, care)\n            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)\n            \"\"\",\n            (\n                product[\"id\"],\n                product[\"name\"],\n                product[\"category\"],\n                product[\"color\"],\n                product[\"fabric\"],\n                product.get(\"description\", \"\"),\n                product[\"price\"],\n                int(product[\"available\"]),\n                int(product[\"returnable\"]),\n                int(product[\"final_sale\"]),\n                product.get(\"care\", \"\"),\n            ),\n        )\n        connection.executemany(\n            \"INSERT OR IGNORE INTO product_colors (product_id, color) VALUES (?, ?)\",\n            [(product[\"id\"], color) for color in product.get(\"colors\", [product[\"color\"]])],\n        )\n        connection.executemany(\n            \"INSERT OR IGNORE INTO product_sizes (product_id, size) VALUES (?, ?)\",\n            [(product[\"id\"], size) for size in product[\"sizes\"]],\n        )\n\n    connection.executemany(\n        \"\"\"\n        INSERT OR IGNORE INTO inventory (product_id, size, store_id, quantity)\n        VALUES (:product_id, :size, :store_id, :quantity)\n        \"\"\",\n        INVENTORY,\n    )\n\n    connection.executemany(\n        \"\"\"\n        INSERT OR IGNORE INTO customers (customer_id, name, email)\n        VALUES (:customer_id, :name, :email)\n        \"\"\",\n        CUSTOMERS,\n    )\n\n    for order in ORDERS:\n        already_present = connection.execute(\n            \"SELECT 1 FROM orders WHERE order_id = ?\",\n            (order[\"order_id\"],),\n        ).fetchone()\n        if already_present:\n            continue\n        connection.execute(\n            \"\"\"\n            INSERT INTO orders\n            (order_id, email, customer_id, status, tracking_number, carrier, placed_at, estimated_delivery)\n            VALUES (?, ?, ?, ?, ?, ?, ?, ?)\n            \"\"\",\n            (\n                order[\"order_id\"],\n                order[\"email\"],\n                order[\"customer_id\"],\n                order[\"status\"],\n                order[\"tracking_number\"],\n                order[\"carrier\"],\n                order[\"placed_at\"],\n                order.get(\"estimated_delivery\"),\n            ),\n        )\n        connection.executemany(\n            \"\"\"\n            INSERT INTO order_items (order_id, product_id, size, delivered_days_ago)\n            VALUES (?, ?, ?, ?)\n            \"\"\",\n            [\n                (\n                    order[\"order_id\"],\n                    item[\"product_id\"],\n                    item[\"size\"],\n                    item[\"delivered_days_ago\"],\n                )\n                for item in order[\"items\"]\n            ],\n        )\n\n    existing_tracking = {\n        (row[\"order_id\"], row[\"event_time\"], row[\"status\"])\n        for row in connection.execute(\n            \"SELECT order_id, event_time, status FROM tracking_events\"\n        ).fetchall()\n    }\n    for event in TRACKING_EVENTS:\n        key = (event[\"order_id\"], event[\"event_time\"], event[\"status\"])\n        if key in existing_tracking:\n            continue\n        connection.execute(\n            \"\"\"\n            INSERT INTO tracking_events (order_id, event_time, status, location, message)\n            VALUES (:order_id, :event_time, :status, :location, :message)\n            \"\"\",\n            event,\n        )\n        existing_tracking.add(key)\n\n    connection.executemany(\n        \"INSERT OR IGNORE INTO coupons (code, discount_rate) VALUES (?, ?)\",\n        COUPONS.items(),\n    )\n    connection.commit()",
   "outputs": []
  },
  {
   "id": "9e9e9b70",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def list_table_names(connection: sqlite3.Connection) -> list[str]:\n    rows = connection.execute(\n        \"\"\"\n        SELECT name\n        FROM sqlite_master\n        WHERE type = 'table' AND name NOT LIKE 'sqlite_%'\n        ORDER BY name\n        \"\"\"\n    ).fetchall()\n    return [row[\"name\"] for row in rows]",
   "outputs": []
  },
  {
   "id": "f9a0d13c",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def table_rows(\n    connection: sqlite3.Connection, table_name: str, *, limit: int | None = None\n) -> list[dict[str, Any]]:\n    if table_name not in set(list_table_names(connection)):\n        raise ValueError(f\"Unknown table: {table_name}\")\n    sql = f\"SELECT * FROM {table_name}\"\n    if limit is not None:\n        sql += \" LIMIT ?\"\n        rows = connection.execute(sql, (limit,)).fetchall()\n    else:\n        rows = connection.execute(sql).fetchall()\n    return [dict(row) for row in rows]",
   "outputs": []
  },
  {
   "id": "9984915e",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def _table_count(connection: sqlite3.Connection, table_name: str) -> int:\n    return int(connection.execute(f\"SELECT COUNT(*) FROM {table_name}\").fetchone()[0])",
   "outputs": []
  },
  {
   "id": "4a680e10",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def _ensure_product_columns(connection: sqlite3.Connection) -> None:\n    existing_columns = {\n        row[\"name\"]\n        for row in connection.execute(\"PRAGMA table_info(products)\").fetchall()\n    }\n    if \"description\" not in existing_columns:\n        connection.execute(\"ALTER TABLE products ADD COLUMN description TEXT NOT NULL DEFAULT ''\")\n    if \"care\" not in existing_columns:\n        connection.execute(\"ALTER TABLE products ADD COLUMN care TEXT NOT NULL DEFAULT ''\")",
   "outputs": []
  },
  {
   "id": "4e2699b7",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def _drop_tables(connection: sqlite3.Connection) -> None:\n    connection.execute(\"PRAGMA foreign_keys = OFF\")\n    try:\n        for table in reversed(list_table_names(connection)):\n            connection.execute(f\"DROP TABLE IF EXISTS {table}\")\n        connection.commit()\n    finally:\n        connection.execute(\"PRAGMA foreign_keys = ON\")",
   "outputs": []
  }
 ]
}
