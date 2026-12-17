import os
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sqlalchemy import create_engine
from dotenv import load_dotenv

load_dotenv()
engine = create_engine(os.environ["DATABASE_URL"])
os.makedirs("imagens", exist_ok=True)
os.makedirs("data/processed", exist_ok=True)

# 1) Receita por categoria (top 10)
categorias = pd.read_sql("""
    SELECT pr.produto_categoria, SUM(c.preco) AS receita
    FROM contem c
    JOIN pedido p ON p.pedido_id = c.pedido_id
    JOIN produto pr ON pr.produto_id = c.produto_id
    WHERE p.status_pedido = 'delivered'
    GROUP BY pr.produto_categoria
    ORDER BY receita DESC LIMIT 10
""", engine)
categorias.to_csv("data/processed/receita_por_categoria.csv", index=False)
plt.figure(figsize=(10, 6))
plt.barh(categorias["produto_categoria"][::-1], categorias["receita"][::-1])
plt.xlabel("Receita (R$)")
plt.title("Top 10 categorias por receita (pedidos entregues)")
plt.tight_layout()
plt.savefig("imagens/receita_por_categoria.png", dpi=150)
plt.close()

# 2) Receita por estado (top 10)
estados = pd.read_sql("""
    SELECT cl.estado_cliente, SUM(c.preco) AS receita
    FROM contem c
    JOIN pedido p ON p.pedido_id = c.pedido_id
    JOIN cliente cl ON cl.cliente_id = p.cliente_id
    WHERE p.status_pedido = 'delivered'
    GROUP BY cl.estado_cliente
    ORDER BY receita DESC LIMIT 10
""", engine)
estados.to_csv("data/processed/receita_por_estado.csv", index=False)
plt.figure(figsize=(10, 6))
plt.bar(estados["estado_cliente"], estados["receita"])
plt.ylabel("Receita (R$)")
plt.title("Top 10 estados por receita (pedidos entregues)")
plt.tight_layout()
plt.savefig("imagens/receita_por_estado.png", dpi=150)
plt.close()

# 3) Receita por mes (a partir de 2017; 2016 tem poucos pedidos)
meses = pd.read_sql("""
    SELECT DATE_TRUNC('month', p.data_compra_pedido) AS mes, SUM(c.preco) AS receita
    FROM contem c
    JOIN pedido p ON p.pedido_id = c.pedido_id
    WHERE p.status_pedido = 'delivered'
      AND p.data_compra_pedido >= '2017-01-01'
    GROUP BY mes ORDER BY mes
""", engine)
meses.to_csv("data/processed/receita_por_mes.csv", index=False)
plt.figure(figsize=(12, 6))
plt.plot(meses["mes"], meses["receita"], marker="o")
plt.ylabel("Receita (R$)")
plt.title("Receita mensal (pedidos entregues, a partir de 2017)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("imagens/receita_por_mes.png", dpi=150)
plt.close()

print("Graficos gerados em imagens/ e CSVs em data/processed/")
