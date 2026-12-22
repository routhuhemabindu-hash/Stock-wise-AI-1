CREATE TABLE IF NOT EXISTS app_state (
    id INTEGER PRIMARY KEY CHECK (id = 1),
    state_json TEXT NOT NULL,
    updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS products (
    product_id TEXT PRIMARY KEY, name TEXT NOT NULL, category TEXT,
    cost REAL DEFAULT 0, price REAL DEFAULT 0, stock REAL DEFAULT 0,
    supplier TEXT, expiry TEXT, product_json TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS daily_sales (
    sale_date TEXT NOT NULL, product_id TEXT NOT NULL,
    opening_stock REAL DEFAULT 0, received REAL DEFAULT 0,
    sold REAL DEFAULT 0, returns REAL DEFAULT 0, damaged REAL DEFAULT 0,
    PRIMARY KEY (sale_date, product_id)
);

CREATE TABLE IF NOT EXISTS sales_history (
    product_id TEXT, sale_date TEXT, units REAL, price REAL,
    PRIMARY KEY (product_id, sale_date)
);

CREATE TABLE IF NOT EXISTS festival_events (
    id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, event_date TEXT,
    category TEXT, demand_lift REAL DEFAULT 0
);
