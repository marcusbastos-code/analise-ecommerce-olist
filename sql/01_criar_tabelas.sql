-- Sessão 3: rode no Neon (editor SQL) ANTES de carregar os CSVs.
-- Nomes ajustados ao modelo do Marcus no BRModelo (16/12):
-- CLIENTE, PEDIDO, PRODUTO e CONTEM (o relacionamento N:N Pedido x Produto).
-- Tipos certos para os dados da Olist, mesmo que o BRModelo trave os IDs como INT no desenho.

CREATE TABLE IF NOT EXISTS cliente (
    cliente_id    TEXT PRIMARY KEY,
    cidade_cliente TEXT,
    estado_cliente CHAR(2)
);

CREATE TABLE IF NOT EXISTS pedido (
    pedido_id        TEXT PRIMARY KEY,
    cliente_id       TEXT REFERENCES cliente(cliente_id),
    status_pedido    TEXT,
    data_compra_pedido TIMESTAMP
);

CREATE TABLE IF NOT EXISTS produto (
    produto_id       TEXT PRIMARY KEY,
    produto_categoria TEXT
);

-- CONTEM nasce do relacionamento "contém" (N:N). A chave e (pedido_id, item_id):
-- o mesmo produto pode aparecer 2x no mesmo pedido, e o CSV traz order_item_id (1, 2, 3...).
CREATE TABLE IF NOT EXISTS contem (
    pedido_id   TEXT REFERENCES pedido(pedido_id),
    item_id     INT,
    produto_id  TEXT REFERENCES produto(produto_id),
    preco       NUMERIC(10,2),
    frete_valor NUMERIC(10,2),
    PRIMARY KEY (pedido_id, item_id)
);
