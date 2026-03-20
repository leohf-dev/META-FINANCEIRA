import metas
import financeiro

while True:

   print("1 - Criar meta")
   print("2 - Registrar depósito")
   print("3 - Ver progresso")
   print("4 - Simular meta")
   print("5 - Ver histórico")
   print("6 - Apagar meta")
   print("7 - Sair")

   opcao = input("Escolha uma opção: ")

   if opcao ==   "1":
        metas.criar_meta()

   elif opcao == "2":
        metas.registrar_deposito()

   elif opcao == "3":
        metas.mostrar_progresso()

   elif opcao == "4":
        financeiro.simular_meta_menu()

   elif opcao == "5":
        metas.ver_historico()

   elif opcao == "6":
        metas.apagar_meta()    

   elif opcao == "7":
       print("Programa encerrado.")
       break