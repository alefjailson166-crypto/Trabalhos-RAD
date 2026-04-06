import streamlit as st
import pandas as pd

# Configuração da página
st.set_page_config(page_title="Dashboard Escolar")
st.title("📊 Painel de Notas de RAD")

# Dados que você já usou no Trabalho 3
dados = {
    "Nome": ["Ana", "João", "Carlos", "Maria"],
    "Nota": [8.5, 6.0, 7.2, 9.0]
}
df = pd.DataFrame(dados)

# Exibição Visual
st.subheader("Lista de Alunos Registrados")
st.dataframe(df)

# Cálculos Automáticos
media = df["Nota"].mean()
st.divider()
st.metric(label="Média Geral da Turma", value=f"{media:.2f}")

# Botão Interativo
if st.button("Verificar Aprovados"):
    aprovados = df[df["Nota"] > 7.0]
    st.success(f"Temos {len(aprovados)} alunos acima da média!")
    st.table(aprovados)