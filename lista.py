tarefas = []

def mostrar_menu():
    print("\n=== LISTA DE TAREFAS ===")
    print("1. Adicionar tarefa")
    print("2. Listar tarefas")
    print("3. Ver tarefa")
    print("4. Marcar tarefa como concluída")
    print("5. Remover tarefa")
    print("6. Sair")

def main():
    while True:
        mostrar_menu()
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            adicionar()
        elif opcao == "2":
            listar()
        elif opcao == "3":
            ver()
        elif opcao == "4":
            marcar_concluida()
        elif opcao == "5":
            remover()
        elif opcao == "6":
            print("Saindo do programa...")
            break
        else:
            print("Opção inválida. Tente novamente.")

def adicionar():
    tarefa = input("Digite a tarefa: ")
    tarefas.append(tarefa)
    print("Tarefa adicionada com sucesso!")

def listar():
    if not tarefas:
        print("Nenhuma tarefa cadastrada.")
        return
    else:
        print("Tarefas cadastradas:")
        for i, tarefa in enumerate(tarefas, start=1):
            print(f"{i}. {tarefa}")

def ver():
    if not tarefas:
        print("Nenhuma tarefa cadastrada.")
        return
    for i, tarefa in enumerate(tarefas, start=1):
        print(f"{i}. {tarefa}")

def marcar_concluida():
    ver()
    if tarefas:
        numero = int(input("Número da tarefa: "))

        if 1 <= numero <= len(tarefas):
            tarefa = tarefas[numero - 1]
            tarefas[numero - 1] = f"{tarefa} (Concluída)"
            print(f"Tarefa '{tarefa}' marcada como concluída!")
        else:
            print("Número de tarefa inválido.")

def remover():
    ver()

    if tarefas:
        numero = int(input("Número da tarefa: "))

        if 1 <= numero <= len(tarefas):
            removida = tarefas.pop(numero - 1)
            print(f"Tarefa '{removida}' removida com sucesso!")
        else:
            print("Número de tarefa inválido.")

if __name__ == "__main__":
    main()