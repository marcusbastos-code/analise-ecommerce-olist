-- Sessão 5: as 5 perguntas do projeto (so pedidos entregues), com os nomes do modelo do Marcus.

-- 1) Categorias com mais receita
SELECT pr.produto_categoria, SUM(c.preco) AS receita
FROM contem c
JOIN pedido p ON p.pedido_id = c.pedido_id
JOIN produto pr ON pr.produto_id = c.produto_id
WHERE p.status_pedido = 'delivered'
GROUP BY pr.produto_categoria
ORDER BY receita DESC LIMIT 10;

-- 2) Estado que mais compra
SELECT cl.estado_cliente, SUM(c.preco) AS receita
FROM contem c
JOIN pedido p ON p.pedido_id = c.pedido_id
JOIN cliente cl ON cl.cliente_id = p.cliente_id
WHERE p.status_pedido = 'delivered'
GROUP BY cl.estado_cliente ORDER BY receita DESC;

-- 3) Receita por mes
SELECT DATE_TRUNC('month', p.data_compra_pedido) AS mes, SUM(c.preco) AS receita
FROM contem c JOIN pedido p ON p.pedido_id = c.pedido_id
WHERE p.status_pedido = 'delivered'
GROUP BY mes ORDER BY mes;

-- 4) Ticket medio por pedido
SELECT AVG(total_pedido) AS ticket_medio FROM (
    SELECT c.pedido_id, SUM(c.preco) AS total_pedido
    FROM contem c JOIN pedido p ON p.pedido_id = c.pedido_id
    WHERE p.status_pedido = 'delivered' GROUP BY c.pedido_id
) t;

-- 5) Produto mais vendido em quantidade
SELECT c.produto_id, pr.produto_categoria, COUNT(*) AS qtd
FROM contem c JOIN produto pr ON pr.produto_id = c.produto_id
GROUP BY c.produto_id, pr.produto_categoria
ORDER BY qtd DESC LIMIT 10;
