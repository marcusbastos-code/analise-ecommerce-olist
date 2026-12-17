# Análise de Vendas de E-commerce (Olist)

Projeto de portfólio em Ciência de Dados: modelagem de banco de dados, SQL e Python
aplicados aos dados públicos de e-commerce da Olist (Kaggle).

## Perguntas respondidas

Considerando apenas pedidos **entregues** (`status_pedido = 'delivered'`):

1. **Qual categoria gera mais receita?** Beleza e saúde, com R$ 1.233.131,72.
   Relógios/presentes e cama/mesa/banho vêm em seguida, também acima de R$ 1 milhão.
2. **Qual estado compra mais?** São Paulo, com R$ 5.067.633,16 — quase o triplo do
   Rio de Janeiro, segundo colocado. A receita é concentrada no Sudeste (SP, RJ e MG).
3. **Como a receita evolui no tempo?** Cresce ao longo de 2017, com pico em
   novembro de 2017 (R$ 987.765,37), mês da Black Friday. Os meses de 2016 têm
   poucos pedidos e foram excluídos do gráfico mensal.
4. **Qual é o ticket médio?** R$ 137,04 por pedido entregue.
5. **Qual produto vende mais em quantidade?** Um item de móveis/decoração, com
   520 unidades. A base não traz o nome dos produtos, apenas código e categoria.
   Ferramentas de jardim aparece 4 vezes no top 10 em quantidade, mas fora do
   top de receita: vende muito item de baixo valor.

## Ferramentas e fluxo

Kaggle (CSV) → BRModelo (modelagem conceitual e lógica) → Neon/PostgreSQL
(banco e consultas SQL) → Python/pandas/matplotlib (carga e gráficos) →
Git/GitHub.

O modelo tem 4 tabelas: `cliente`, `pedido`, `produto` e `contem`.
A tabela `contem` nasce do relacionamento N:N entre pedido e produto
("pedido contém produto"), com chave primária `(pedido_id, item_id)` e os
atributos `preco` e `frete_valor`.

![Modelo lógico](docs/modelo-logico.png)

## Gráficos

![Receita por categoria](imagens/receita_por_categoria.png)

![Receita por estado](imagens/receita_por_estado.png)

![Receita por mês](imagens/receita_por_mes.png)

## Estrutura do repositório

- `data/raw/` — CSVs originais do Kaggle (fora do Git, pelo tamanho)
- `data/processed/` — resultados agregados das consultas
- `docs/` — modelos do BRModelo e dicionário de dados
- `sql/01_criar_tabelas.sql` — criação das tabelas no PostgreSQL
- `sql/02_consultas_analise.sql` — as 5 perguntas em SQL
- `src/carregar_para_neon.py` — carga dos CSVs para o banco
- `src/gerar_graficos.py` — gráficos a partir das consultas
- `imagens/` — gráficos gerados

## Como reproduzir

1. Baixe o dataset "Brazilian E-Commerce Public Dataset by Olist" no Kaggle e
   coloque os CSVs de clientes, pedidos, itens e produtos em `data/raw/`.
2. Crie um banco PostgreSQL (ex.: Neon) e rode `sql/01_criar_tabelas.sql`.
3. Copie `.env.example` para `.env` e preencha `DATABASE_URL` com a sua
   connection string. O `.env` nunca vai para o Git.
4. Instale as dependências: `pip install -r requirements.txt`
5. Carregue os dados: `python src/carregar_para_neon.py`
6. Gere os gráficos: `python src/gerar_graficos.py`

## Dados

Fonte: [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)
(Kaggle). Registros carregados: 99.441 clientes, 99.441 pedidos,
32.951 produtos e 112.650 itens.
