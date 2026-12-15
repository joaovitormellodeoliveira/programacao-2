from cadastro import GerenciadorCadastro

def exibir_menu():
    print("\n=== SISTEMA DE CADASTRO ===")
    print("1. Cadastrar usuário")
    print("2. Listar usuários")
    print("3. Remover usuário")
    print("0. Sair")

def main():
    sistema = GerenciadorCadastro()

    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            nome = input("Nome: ")
            email = input("E-mail: ")
            sistema.adicionar(nome, email)
            print("Usuário cadastrado!")

        elif opcao == "2":
            usuarios = sistema.listar()
            if not usuarios:
                print("Nenhum registro encontrado.")
            else:
                for u in usuarios:
                    print(f"[{u['id']}] {u['nome']} - {u['email']}")

        elif opcao == "3":
            id_alvo = int(input("Digite o ID para remover: "))
            if sistema.remover(id_alvo):
                print("Usuário removido.")
            else:
                print("ID não encontrado.")

        elif opcao == "0":
            print("Encerrando...")
            break
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    main()
