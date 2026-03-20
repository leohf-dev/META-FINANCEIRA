import streamlit as st
import json

# -------------------------
# FUNÇÕES
# -------------------------

def carregar_metas():
    try:
        with open("metas.json", "r") as f:
            return json.load(f)
    except:
        return {}

def salvar_metas(metas):
    with open("metas.json", "w") as f:
        json.dump(metas, f, indent=4)

# -------------------------
# INTERFACE
# -------------------------

st.set_page_config(page_title="Meta Financeira", layout="centered")

st.title("💰 Meta Financeira")

metas = carregar_metas()

menu = st.sidebar.selectbox("Menu", [
    "Criar meta",
    "Registrar depósito",
    "Ver progresso"
])

# -------------------------
# CRIAR META
# -------------------------

if menu == "Criar meta":

    st.header("Criar nova meta")

    nome = st.text_input("Nome da meta")
    valor_meta = st.number_input("Valor da meta", min_value=1)
    valor_deposito = st.number_input("Valor por depósito", min_value=1)

    if st.button("Criar"):

        metas[nome] = {
            "valor_meta": valor_meta,
            "valor_deposito": valor_deposito,
            "depositos_feitos": 0,
            "historico": []
        }

        salvar_metas(metas)
        st.success("Meta criada!")

# -------------------------
# REGISTRAR DEPÓSITO
# -------------------------

elif menu == "Registrar depósito":

    st.header("Registrar depósito")

    if metas:

        nome = st.selectbox("Escolha a meta", list(metas.keys()))
        quantidade = st.number_input("Quantidade", min_value=1)

        if st.button("Depositar"):

            meta = metas[nome]

            total = meta["valor_meta"] // meta["valor_deposito"]

            if meta["depositos_feitos"] + quantidade > total:
                st.error("Ultrapassa a meta!")
            else:
                meta["depositos_feitos"] += quantidade
                salvar_metas(metas)
                st.success("Depósito registrado!")

    else:
        st.warning("Nenhuma meta criada")

# -------------------------
# PROGRESSO
# -------------------------

elif menu == "Ver progresso":

    st.header("Progresso")

    if metas:

        nome = st.selectbox("Escolha a meta", list(metas.keys()))
        meta = metas[nome]

        total = meta["valor_meta"] // meta["valor_deposito"]
        feitos = meta["depositos_feitos"]

        progresso = feitos / total

        st.progress(progresso)

        st.write(f"Depósitos feitos: {feitos}")
        st.write(f"Restantes: {total - feitos}")

        # GRID VISUAL 🔥
        st.subheader("Mapa de depósitos")

        cols = 10
        linha = ""

        for i in range(total):

            if i < feitos:
                linha += "🟩"
            else:
                linha += "⬜"

            if (i + 1) % cols == 0:
                st.text(linha)
                linha = ""