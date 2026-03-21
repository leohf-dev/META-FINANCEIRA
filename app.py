import streamlit as st
import metas
from datetime import datetime

# -------------------------
# CONFIG
# -------------------------

st.set_page_config(page_title="Meta Financeira", layout="centered")

st.title("💰 Meta Financeira")

metas_data = metas.carregar_metas()

menu = st.sidebar.selectbox("Menu", [
    "Criar meta",
    "Registrar depósito",
    "Ver progresso",
    "Ver histórico",
    "Simular meta",
    "Apagar meta"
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

        if nome == "":
            st.error("Digite um nome")
        else:
            metas_data[nome] = {
                "valor_meta": valor_meta,
                "valor_deposito": valor_deposito,
                "depositos_feitos": 0,
                "historico": []
            }

            metas.salvar_metas(metas_data)
            st.success("Meta criada!")

# -------------------------
# REGISTRAR DEPÓSITO
# -------------------------

elif menu == "Registrar depósito":

    st.header("Registrar depósito")

    if metas_data:

        nome = st.selectbox("Escolha a meta", list(metas_data.keys()))
        quantidade = st.number_input("Quantidade", min_value=1)

        if st.button("Depositar"):

            meta = metas_data[nome]

            total = meta["valor_meta"] // meta["valor_deposito"]

            if meta["depositos_feitos"] + quantidade > total:
                st.error("Ultrapassa a meta!")
            else:
                meta["depositos_feitos"] += quantidade

                # HISTÓRICO
                for i in range(quantidade):
                    registro = {
                        "data": datetime.now().strftime("%d/%m/%Y"),
                        "valor": meta["valor_deposito"]
                    }
                    meta["historico"].append(registro)

                metas.salvar_metas(metas_data)
                st.success("Depósito registrado!")

    else:
        st.warning("Nenhuma meta criada")

# -------------------------
# PROGRESSO
# -------------------------

elif menu == "Ver progresso":

    st.header("Progresso")

    if metas_data:

        nome = st.selectbox("Escolha a meta", list(metas_data.keys()))
        meta = metas_data[nome]

        total = meta["valor_meta"] // meta["valor_deposito"]
        feitos = meta["depositos_feitos"]

        progresso = feitos / total if total > 0 else 0

        st.progress(progresso)
        st.write(f"Progresso: {round(progresso * 100, 2)}%")

        st.write(f"Depósitos feitos: {feitos}")
        st.write(f"Restantes: {total - feitos}")
        st.write(f"Guardado: R$ {feitos * meta['valor_deposito']}")

        # 🔥 GRID 
        st.subheader("Mapa de depósitos")

        tamanho_bloco = 250
        colunas = 25

        import math
        total_blocos = math.ceil(total / tamanho_bloco)

        for bloco in range(total_blocos):

            inicio = bloco * tamanho_bloco
            fim = min(inicio + tamanho_bloco, total)

            st.write(f"Bloco {bloco + 1} ({inicio + 1} até {fim})")

            grid = ""

            for i in range(inicio, fim):

                if i < feitos:
                    grid += "🟩"
                else:
                    grid += "⬜"

                if (i - inicio + 1) % colunas == 0:
                    grid += "\n"

            st.markdown(f"```\n{grid}\n```")

    else:
        st.warning("Nenhuma meta criada")

# -------------------------
# HISTÓRICO
# -------------------------

elif menu == "Ver histórico":

    st.header("Histórico")

    if metas_data:

        nome = st.selectbox("Escolha a meta", list(metas_data.keys()))
        meta = metas_data[nome]

        historico = meta.get("historico", [])

        if not historico:
            st.warning("Nenhum depósito ainda")
        else:
            total = 0

            for registro in historico:
                st.write(f"{registro['data']} - R$ {registro['valor']}")
                total += registro["valor"]

            st.write(f"Total depositado: R$ {total}")

    else:
        st.warning("Nenhuma meta criada")


elif menu == "Apagar meta":

    st.header("Apagar meta")

    if metas_data:

        nome = st.selectbox("Escolha a meta para apagar", list(metas_data.keys()))

        confirmacao = st.checkbox("Tenho certeza que quero apagar")

        if st.button("Apagar"):

            if not confirmacao:
                st.warning("Confirme antes de apagar")
            else:
                del metas_data[nome]
                metas.salvar_metas(metas_data)
                st.success("Meta apagada com sucesso!")

    else:
        st.warning("Nenhuma meta criada")


elif menu == "Simular meta":

    st.header("Simulação financeira")

    if metas_data:

        nome = st.selectbox("Escolha a meta", list(metas_data.keys()))
        meta = metas_data[nome]

        valor_meta = meta["valor_meta"]
        valor_deposito = meta["valor_deposito"]

        depositos_mes = st.number_input("Depósitos por mês", min_value=1)
        juros_anual = st.number_input("Juros anual (%)", min_value=0, value=10)

        if st.button("Simular"):

            saldo = 0
            meses = 0

            deposito_mensal = valor_deposito * depositos_mes
            juros_mensal = (1 + juros_anual / 100) ** (1/12) - 1

            while saldo < valor_meta:
                saldo += deposito_mensal
                saldo = saldo * (1 + juros_mensal)
                meses += 1

            anos = meses // 12
            meses_restantes = meses % 12

            total_depositado = deposito_mensal * meses
            ganho_juros = saldo - total_depositado

            st.success("Resultado da simulação")

            st.write(f"Tempo: {anos} anos e {meses_restantes} meses")
            st.write(f"Total depositado: R$ {int(total_depositado)}")
            st.write(f"Valor final: R$ {int(saldo)}")
            st.write(f"Ganho com juros: R$ {int(ganho_juros)}")

    else:
        st.warning("Nenhuma meta criada")