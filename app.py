import streamlit as st
import time

dados = [
    {
        "id": 1,
        "nome": "talitinha",
        "email": "talili@",
        "senha":"tata789"
    },
    {
        "id": 2,
        "nome": "dridri",
        "email": "dridriko@",
        "senha":"keni900"    }
]

st.title("Projeto streamlit")

if "email" not in st.session_state:
    st.session_state.email = None

if "nome" not in st.session_state:
    st.session_state.nome = None

def login():
    email = st.text_input("email", placeholder="email")
    senha = st.text_input("senha", placeholder="senha", type="password")
    login = st.button("login")


    if login:
        for user in dados:
            if user["email"] == email and user["senha"] == senha:
                st.session_state.email = user["email"]
                st.session_state.email = user["nome"]
                st.success("login efetuado com sucesso!")
                time.sleep(3)
                st.rerun()
        else:
            st.error("email e senha invalidos!")
     
def logout():
    if st.button("logout"):
        st.session_state.clear()
        st.success("finalizando o sistema")
        time.sleep(3)
        st.rerun()


def main_page():
    tabs = st.tabs(["dashboard", "cadrastro","logout"])
    nome = st.session_state.nome

    with tabs[0]:
        st.subheader("dashboard")
        st.write(f"**usuario logado:** {nome}")

    with tabs[1]:
        st.subheader("cadrastro")

    with tabs[2]:
        st.subheader("logout")
        logout()

    

if st.session_state.email:
    main_page()
else:
    login()

#     if "contador" not in st.session_state:
#         st.session_state.contador = 0

#     if st.button("Adicionar"): 
#         st.session_state.contador += 1

#     if st.button("Diminuir"):
#         if st.session_state.contador > 0:
#             st.session_state.contador -= 1

#     st.write(st.session_state)

# st.write(st.session_state)


