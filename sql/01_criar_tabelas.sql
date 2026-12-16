-- Rode no Neon (editor SQL) antes de carregar os CSVs.
CREATE TABLE IF NOT EXISTS clientes (
    customer_id    TEXT PRIMARY KEY,
    customer_state CHAR(2),
    customer_city  TEXT
);

CREATE TABLE IF NOT EXISTS pedidos (
    order_id                 TEXT PRIMARY KEY,
    customer_id              TEXT REFERENCES clientes(customer_id),
    order_status             TEXT,
    order_purchase_timestamp TIMESTAMP
);

CREATE TABLE IF NOT EXISTS produtos (
    product_id            TEXT PRIMARY KEY,
    product_category_name TEXT
);

CREATE TABLE IF NOT EXISTS itens (
    order_id      TEXT REFERENCES pedidos(order_id),
    product_id    TEXT REFERENCES produtos(product_id),
    price         NUMERIC(10,2),
    freight_value NUMERIC(10,2)
);
