# Dicionario de dados
| Tabela | Coluna | Significado |
|---|---|---|
| clientes | customer_id | ID unico do cliente |
| clientes | customer_state / customer_city | UF e cidade do cliente |
| pedidos | order_id | ID unico do pedido |
| pedidos | customer_id | Cliente que fez o pedido (FK) |
| pedidos | order_status | delivered, shipped etc. (usar so delivered) |
| pedidos | order_purchase_timestamp | Data/hora da compra |
| produtos | product_id | ID unico do produto |
| produtos | product_category_name | Categoria do produto |
| itens | order_id / product_id | Pedido e produto (FKs) |
| itens | price / freight_value | Preco do item e frete (R$) |
