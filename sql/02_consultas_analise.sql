-- As 5 perguntas do projeto (so pedidos entregues).
-- 1) Categorias com mais receita
SELECT pr.product_category_name, SUM(i.price) AS receita
FROM itens i
JOIN pedidos p ON p.order_id = i.order_id
JOIN produtos pr ON pr.product_id = i.product_id
WHERE p.order_status = 'delivered'
GROUP BY pr.product_category_name
ORDER BY receita DESC LIMIT 10;

-- 2) Estado que mais compra
SELECT c.customer_state, SUM(i.price) AS receita
FROM itens i JOIN pedidos p ON p.order_id = i.order_id
JOIN clientes c ON c.customer_id = p.customer_id
WHERE p.order_status = 'delivered'
GROUP BY c.customer_state ORDER BY receita DESC;

-- 3) Receita por mes
SELECT DATE_TRUNC('month', p.order_purchase_timestamp) AS mes, SUM(i.price) AS receita
FROM itens i JOIN pedidos p ON p.order_id = i.order_id
WHERE p.order_status = 'delivered'
GROUP BY mes ORDER BY mes;

-- 4) Ticket medio por pedido
SELECT AVG(total_pedido) AS ticket_medio FROM (
    SELECT i.order_id, SUM(i.price) AS total_pedido
    FROM itens i JOIN pedidos p ON p.order_id = i.order_id
    WHERE p.order_status = 'delivered' GROUP BY i.order_id
) t;

-- 5) Produto mais vendido em quantidade
SELECT i.product_id, pr.product_category_name, COUNT(*) AS qtd
FROM itens i JOIN produtos pr ON pr.product_id = i.product_id
GROUP BY i.product_id, pr.product_category_name
ORDER BY qtd DESC LIMIT 10;
