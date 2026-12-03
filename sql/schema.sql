CREATE TABLE IF NOT EXISTS buyers (
    buyer_id TEXT PRIMARY KEY
);
CREATE TABLE IF NOT EXISTS categories (
    category TEXT PRIMARY KEY
);
-- Grain: one final-state order, rather than one payment or status event.
CREATE TABLE IF NOT EXISTS orders (
    order_id TEXT PRIMARY KEY,
    buyer_id TEXT NOT NULL REFERENCES buyers(buyer_id),
    category TEXT NOT NULL REFERENCES categories(category),
    order_date TEXT NOT NULL,
    price_yen INTEGER NOT NULL CHECK(price_yen > 0),
    status TEXT NOT NULL CHECK(status IN ('completed', 'cancelled', 'refunded'))
);
CREATE INDEX IF NOT EXISTS orders_date_idx ON orders(order_date);
CREATE INDEX IF NOT EXISTS orders_buyer_idx ON orders(buyer_id);
