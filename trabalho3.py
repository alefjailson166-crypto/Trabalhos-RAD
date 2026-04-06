import pandas as pd

# Criando o dicionário de dados
dados = {
    "Nome": ["Ana", "João", "Carlos", "Maria"],
    "Nota": [8.5, 6.0, 7.2, 9.0]
}

# Criando o DataFrame
df = pd.DataFrame(dados)

print("--- Tabela de Alunos ---")
print(df)

print("\nMédia das notas:")
print(df["Nota"].mean())

print("\nAlunos com nota maior que 7:")
print(df[df["Nota"] > 7])