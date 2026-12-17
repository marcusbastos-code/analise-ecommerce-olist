import os
import pandas as pd
from sqlalchemy import create_engine
from dotenv import load_dotenv

load_dotenv()  # le a DATABASE_URL do .env local (nunca vai pro GitHub)
engine = create_engine(os.environ["DATABASE_URL"])

clientes = pd.read_csv("data/raw/olist_customers_dataset.csv")
pedidos = pd.read_csv("data/raw/olist_orders_dataset.csv", parse_dates=["order_purchase_timestamp"])
produtos = pd.read_csv("data/raw/olist_products_dataset.csv")
itens = pd.read_csv("data/raw/olist_order_items_dataset.csv")

# Renomeia as colunas em ingles dos CSVs para os nomes em portugues do modelo do Marcus.
clientes = clientes.rename(columns={
    "customer_id": "cliente_id", "customer_city": "cidade_cliente", "customer_state": "estado_cliente"})
pedidos = pedidos.rename(columns={
    "order_id": "pedido_id", "customer_id": "cliente_id",
    "order_status": "status_pedido", "order_purchase_timestamp": "data_compra_pedido"})
produtos = produtos.rename(columns={
    "product_id": "produto_id", "product_category_name": "produto_categoria"})
itens = itens.rename(columns={
    "order_id": "pedido_id", "order_item_id": "item_id", "product_id": "produto_id",
    "price": "preco", "freight_value": "frete_valor"})

clientes[["cliente_id", "cidade_cliente", "estado_cliente"]].to_sql("cliente", engine, if_exists="append", index=False)
pedidos[["pedido_id", "cliente_id", "status_pedido", "data_compra_pedido"]].to_sql("pedido", engine, if_exists="append", index=False)
produtos[["produto_id", "produto_categoria"]].drop_duplicates("produto_id").to_sql("produto", engine, if_exists="append", index=False)
itens[["pedido_id", "item_id", "produto_id", "preco", "frete_valor"]].to_sql("contem", engine, if_exists="append", index=False)
print("Carga concluida")
