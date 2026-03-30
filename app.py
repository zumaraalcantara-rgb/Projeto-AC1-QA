import streamlit as st
import sqlite3
import pandas as pd

# --- BANCO DE DADOS ---
def init_db():
    conn = sqlite3.connect('bugs.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS falhas 
                 (id INTEGER PRIMARY KEY, titulo TEXT, severidade TEXT, status TEXT)''')
    conn.commit()
    conn.close()

# --- BACK-END COM REGRA DE NEGÓCIO (VALIDAÇÃO) ---
def salvar_bug(titulo, severidade):
    # Simulação de um erro de lógica proposital se o título for "ERRO_TESTE"
    if titulo == "ERRO_TESTE":
        return "BUG_SISTEMA", "Falha crítica simulada no servidor!"

    if len(titulo) < 5:
        return "ERRO_VALIDACAO", "Título muito curto! Mínimo de 5 caracteres."
    
    conn = sqlite3.connect('bugs.db')
    c = conn.cursor()
    c.execute("INSERT INTO falhas (titulo, severidade, status) VALUES (?, ?, ?)", 
              (titulo, severidade, 'Aberto'))
    conn.commit()
    conn.close()
    return "SUCESSO", "Bug registrado com sucesso!"

# --- FRONT-END ---
init_db()
st.set_page_config(page_title="QA System", page_icon="🐞")
st.title("🐞 Sistema de Reporte de Bugs (QA)")

with st.form("novo_bug"):
    titulo = st.text_input("Descrição da Falha (Ex: Erro no Checkout)")
    severidade = st.selectbox("Severidade", ["Baixa", "Média", "Alta", "Crítica"])
    submit = st.form_submit_button("Registrar Bug")
    
    if submit:
        status_acao, mensagem = salvar_bug(titulo, severidade)
        
        if status_acao == "SUCESSO":
            st.success(mensagem)
        elif status_acao == "ERRO_VALIDACAO":
            st.warning(mensagem) # Amarelo para erro de usuário
        else:
            st.error(mensagem) # Vermelho para o bug proposital

st.subheader("Lista de Falhas Encontradas")
conn = sqlite3.connect('bugs.db')
df = pd.read_sql_query("SELECT * FROM falhas", conn)

# --- FUNÇÃO PARA COLORIR A TABELA ---
def colorir_severidade(val):
    if val == 'Crítica':
        color = '#ff4b4b' # Vermelho vivo
    elif val == 'Alta':
        color = '#ffa500' # Laranja
    elif val == 'Média':
        color = '#ffffcc' # Amarelo claro
    else:
        color = '#d4edda' # Verde claro
    return f'background-color: {color}'

# Aplicando a cor apenas na coluna de severidade
if not df.empty:
    df_colorido = df.style.applymap(colorir_severidade, subset=['severidade'])
    st.dataframe(df_colorido, use_container_width=True)
else:
    st.write("Nenhum bug registrado ainda.")

conn.close()