import metas

def simular_meta_menu():

    metas_salvas = metas.carregar_metas()

    if not metas_salvas:
        print("Nenhuma meta cadastrada.")
        return

    print("\nEscolha uma meta para simular:\n")

    nomes = list(metas_salvas.keys())

    for i, nome in enumerate(nomes, 1):
        print(i, "-", nome)

    try:
        escolha = int(input("\nNúmero da meta: "))
    except:
        print("Entrada inválida.")
        return

    if escolha < 1 or escolha > len(nomes):
        print("Escolha inválida.")
        return

    nome_meta = nomes[escolha - 1]
    meta = metas_salvas[nome_meta]

    valor_meta = meta["valor_meta"]
    valor_deposito = meta["valor_deposito"]

    depositos_mes = int(input("\nQuantos depósitos você fará por mês? "))

    juros_anual = 10

    simular_meta(valor_meta, valor_deposito, depositos_mes, juros_anual)
    simular_cenarios(valor_meta, valor_deposito, juros_anual)


def simular_meta(meta_total, valor_por_deposito, depositos_por_mes, juros_anual):

    saldo = 0
    meses = 0

    deposito_mensal = valor_por_deposito * depositos_por_mes
    juros_mensal = (1 + juros_anual / 100) ** (1/12) - 1

    while saldo < meta_total:

        saldo += deposito_mensal
        saldo = saldo * (1 + juros_mensal)

        meses += 1

    anos = meses // 12
    meses_restantes = meses % 12

    total_depositado = deposito_mensal * meses
    ganho_juros = saldo - total_depositado

    print("\n------ SIMULAÇÃO DA META ------")
    print("Depósito por mês:", deposito_mensal)
    print("Juros anual estimado:", juros_anual, "%")
    print("Tempo estimado:", anos, "anos e", meses_restantes, "meses")
    print("Total depositado:", int(total_depositado))
    print("Valor final estimado:", int(saldo))
    print("Ganho apenas de juros:", int(ganho_juros))
    print("-------------------------------")

def simular_cenarios(meta_total, valor_deposito, juros_anual):

    cenarios = [1, 5, 10]

    print("\n------ CENÁRIOS POSSÍVEIS ------\n")

    for depositos_mes in cenarios:

        saldo = 0
        meses = 0

        deposito_mensal = valor_deposito * depositos_mes
        juros_mensal = (1 + juros_anual / 100) ** (1/12) - 1

        while saldo < meta_total:

            saldo += deposito_mensal
            saldo = saldo * (1 + juros_mensal)

            meses += 1

        anos = meses // 12
        meses_restantes = meses % 12

        print(depositos_mes, "depósitos por mês →", anos, "anos e", meses_restantes, "meses")

    print("\nJuros estimado:", juros_anual, "% ao ano")
    print("----------------------------------")