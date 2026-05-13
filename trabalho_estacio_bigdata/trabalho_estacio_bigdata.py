# -*- coding: utf-8 -*-
"""Trabalho Estacio BigData"""

# ============================================================
# 1) Importações
# ============================================================
import pandas as pd
import numpy as np

# ============================================================
# 2) Configuração do pandas
# ============================================================
pd.options.display.max_rows = 9999

# ============================================================
# 3) Caminho do arquivo CSV
# ============================================================
caminho = r"C:\Users\djase\OneDrive\Desktop\trabalho_estacio_bigdata\dados_bigdata.csv"

# ============================================================
# 4) Ler o CSV
# ============================================================
df = pd.read_csv(
    caminho,
    sep=';',
    engine='python',
    encoding='utf-8'
)

# ============================================================
# 5) Verificar dados importados
# ============================================================
print("=== Informações gerais ===")
print(df.info())

print("\n=== Primeiras 10 linhas ===")
print(df.head(10))

print("\n=== Últimas 10 linhas ===")
print(df.tail(10))

# ============================================================
# 6) Exibir dataframe completo
# ============================================================
print("\n=== DataFrame Completo ===")
print(df.to_string())

# ============================================================
# 7) Criar subconjunto de dados
# ============================================================
subconjunto = df[['Duration', 'Pulse', 'Calories']]

print("\n=== Subconjunto de Dados ===")
print(subconjunto)

# ============================================================
# 8) Criar cópia do DataFrame
# ============================================================
df2 = df.copy()

# ============================================================
# 9) Substituir valores nulos de Calories por 0
# ============================================================
df2['Calories'] = df2['Calories'].fillna(0)

print("\n=== Após substituir Calories nulos ===")
print(df2)

# ============================================================
# 10) Substituir valores nulos de Date por '1900/01/01'
# ============================================================
df2['Date'] = df2['Date'].fillna('1900/01/01')

print("\n=== Após substituir Date nulos ===")
print(df2)

# ============================================================
# 11) Tentar converter Date para datetime
#     (erro previsto)
# ============================================================
print("\n>>> Tentando converter Date para datetime...")

try:
    df2['Date'] = pd.to_datetime(
        df2['Date'],
        format='%Y/%m/%d'
    )

except Exception as e:
    print("Erro ocorrido conforme esperado:")
    print(e)

# ============================================================
# 12) Substituir '1900/01/01' por NaN
# ============================================================
df2['Date'] = df2['Date'].replace(
    '1900/01/01',
    np.nan
)

print("\n=== Após substituir 1900/01/01 por NaN ===")
print(df2)

# ============================================================
# 13) Remover aspas simples da coluna Date
# ============================================================
df2['Date'] = df2['Date'].astype(str).str.replace("'", "")

print("\n=== Após remover aspas simples ===")
print(df2)

# ============================================================
# 14) Corrigir valor 20201226 usando replace
# ============================================================
df2['Date'] = df2['Date'].replace(
    '20201226',
    '2020/12/26'
)

print("\n=== Após corrigir 20201226 ===")
print(df2)

# ============================================================
# 15) Converter toda coluna Date para datetime
# ============================================================
df2['Date'] = pd.to_datetime(
    df2['Date'],
    format='%Y/%m/%d',
    errors='coerce'
)

print("\n=== Após conversão final da coluna Date ===")
print(df2)

# ============================================================
# 16) Remover registros nulos
# ============================================================
df2 = df2.dropna()

# ============================================================
# 17) Resultado final
# ============================================================
print("\n=== DataFrame FINAL ===")
print(df2)

print("\n=== Informações finais ===")
print(df2.info())
