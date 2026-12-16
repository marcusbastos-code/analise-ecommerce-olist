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

clientes[["customer_id", "customer_state", "customer_city"]].to_sql("clientes", engine, if_exists="append", index=False)
pedidos[["order_id", "customer_id", "order_status", "order_purchase_timestamp"]].to_sql("pedidos", engine, if_exists="append", index=False)
produtos[["product_id", "product_category_name"]].drop_duplicates("product_id").to_sql("produtos", engine, if_exists="append", index=False)
itens[["order_id", "product_id", "price", "freight_value"]].to_sql("itens", engine, if_exists="append", index=False)
print("Carga concluida")
