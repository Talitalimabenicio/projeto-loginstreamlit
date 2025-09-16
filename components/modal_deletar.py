
import streamlit as st

@st.dialog("Deletar dados do Aluno")
def modal_deletar(id_aluno, nome_aluno):
  st.subheader(f"""
Você deseja DELETAR o aluno {nome_aluno},
Se sim clique em deletar, se não clique em cancelar
""")
