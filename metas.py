import json 
from datetime import datetime

def carregar_metas():

    try:
        with open("metas.json", "r") as arquivo:
            metas = json.load(arquivo)

            atualizar_metas(metas)  # ← AQUI

            return metas
    except:
        return {}


def salvar_metas(metas):

    with open("metas.json", "w") as arquivo:
        json.dump(metas, arquivo, indent=4)

    
def barra_progresso(progresso):

    tamanho_barra = 20
    preenchido = int(tamanho_barra * progresso / 100)
    vazio = tamanho_barra - preenchido

    barra = "█" * preenchido + "░" * vazio

    print("\nProgresso da meta")
    print(barra, round(progresso, 2), "%")
   
def mostrar_grid(meta):

    total = meta["valor_meta"] // meta["valor_deposito"]
    feitos = meta["depositos_feitos"]

    tamanho_bloco = 100
    colunas = 10

    print("\n====== MAPA DE DEPÓSITOS ======\n")

    # calcula quantos blocos mostrar

    blocos_para_mostrar = (feitos // tamanho_bloco) + 1

    limite = blocos_para_mostrar * tamanho_bloco

    if limite > total:
        limite = total

    for inicio in range(0, limite, tamanho_bloco):

        fim = min(inicio + tamanho_bloco, total)

        print(f"Bloco {inicio+1} - {fim}")

        for i in range(inicio, fim):

            if i < feitos:
                print("🟩", end="")
            else:
                print("⬜", end="")

            if (i - inicio + 1) % colunas == 0:
                print()

        print()


def criar_meta():

    metas = carregar_metas()

    nome = input("Nome da meta: ")
    valor_meta = int(input("Valor total da meta: "))
    valor_deposito = int(input("Valor de cada depósito: "))

    metas[nome] = {
      "valor_meta": valor_meta,
      "valor_deposito": valor_deposito,
      "depositos_feitos": 0,
      "historico": []
}

    salvar_metas(metas)

    print("\nMeta criada com sucesso!")


def registrar_deposito():

    metas = carregar_metas()

    nome = escolher_meta()

    if nome is None:
        return

    meta = metas[nome]

    valor_meta = meta["valor_meta"]
    valor_deposito = meta["valor_deposito"]
    feitos = meta["depositos_feitos"]

    depositos_totais = valor_meta // valor_deposito

    quantidade = int(input("Quantidade de depósitos: "))

    if feitos + quantidade > depositos_totais:
        print("Esse valor ultrapassa a meta.")
        return

    meta["depositos_feitos"] += quantidade
   
    for i in range(quantidade):

     registro = {
        "data": datetime.now().strftime("%d/%m/%Y"),
        "valor": valor_deposito
    }

     meta["historico"].append(registro)

    salvar_metas(metas)

    if meta["depositos_feitos"] == depositos_totais:
        print("\n🏆 PARABÉNS! META CONCLUÍDA!")

    print("Depósito registrado com sucesso!")


def mostrar_progresso():

    metas = carregar_metas()

    nome = escolher_meta()

    if nome is None:
        return

    meta = metas[nome]

    valor_meta = meta["valor_meta"]
    valor_deposito = meta["valor_deposito"]
    depositos_feitos = meta["depositos_feitos"]

    valor_guardado = depositos_feitos * valor_deposito
    progresso = (valor_guardado / valor_meta) * 100

    depositos_totais = int(valor_meta / valor_deposito)
    depositos_restantes = depositos_totais - depositos_feitos

    print("\n------ PROGRESSO ------")
    print("Meta:", nome)
    print("Valor da meta:", valor_meta)
    print("Valor por depósito:", valor_deposito)
    print("Total de depósitos da meta:", depositos_totais)
    print("Depósitos feitos:", depositos_feitos)
    print("Depósitos restantes:", depositos_restantes)
    print("Valor guardado:", valor_guardado)
    print("Progresso:", round(progresso, 2), "%")

    barra_progresso(progresso)
    mostrar_grid(meta)

    print("-----------------------\n")

def escolher_meta():

    metas = carregar_metas()

    if not metas:
        print("Nenhuma meta cadastrada.")
        return None

    print("\nEscolha uma meta:")

    nomes = list(metas.keys())

    for i, nome in enumerate(nomes, 1):
        print(i, "-", nome)

    try:
        escolha = int(input("Número da meta: "))
    except:
        print("Entrada inválida.")
        return None

    if escolha < 1 or escolha > len(nomes):
        print("Escolha inválida.")
        return None

    return nomes[escolha - 1]
         

def ver_historico():

    metas = carregar_metas()

    nome = escolher_meta()

    if nome is None:
        return

    meta = metas[nome]

    historico = meta.get("historico", [])

    if not historico:
        print("\nNenhum depósito registrado.")
        return

    print("\n------ HISTÓRICO DE DEPÓSITOS ------\n")

    total = 0

    for registro in historico:

        print(registro["data"], "- R$", registro["valor"])

        total += registro["valor"]

    print("\nTotal depositado:", total)
    print("------------------------------------\n")

def atualizar_metas(metas):
    for meta in metas.values():
        if "historico" not in meta:
            meta["historico"] = []

def apagar_meta():

    metas = carregar_metas()

    nome = escolher_meta()

    if nome is None:
        return

    confirmacao = input(f"Tem certeza que deseja apagar a meta '{nome}'? (s/n): ")

    if confirmacao.lower() != "s":
        print("Operação cancelada.")
        return

    del metas[nome]

    salvar_metas(metas)

    print("Meta apagada com sucesso!")         