from agenda import Agenda

def menu():
    print("\n--- LISTA TELEFÔNICA ---")
    print("1 - Adicionar contato")
    print("2 - Listar contatos")
    print("3 - Buscar contato")
    print("4 - Remover contato")
    print("5 - Sair")

agenda = Agenda()

while True:
    menu()
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        nome = input("Nome: ")
        telefone = input("Telefone: ")
        agenda.adicionar_contato(nome, telefone)

    elif opcao == "2":
        agenda.listar_contatos()

    elif opcao == "3":
        nome = input("Nome para buscar: ")
        contato = agenda.buscar_contato(nome)
        if contato:
            print("Encontrado:", contato)
        else:
            print("Contato não encontrado.")

    elif opcao == "4":
        nome = input("Nome para remover: ")
        if agenda.remover_contato(nome):
            print("Removido com sucesso.")
        else:
            print("Contato não encontrado.")

    elif opcao == "5":
        print("Saindo...")
        break

