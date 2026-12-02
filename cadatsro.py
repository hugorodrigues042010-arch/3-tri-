 #Função para salvar o jogador no arquivo TXT (Persistência de Dados)
def salvar_jogador(nome, pontuacao):
    # O modo 'a' (append) adiciona o texto ao final do arquivo sem apagar o que já existe
    with open("jogadores.txt", "a", encoding="utf-8") as arquivo:
        arquivo.write(f"{nome}\n{pontuacao}\n")
    print(f"🎮 Jogador {nome} cadastrado com sucesso!\n")


# Função principal do cadastro
def menu():
    while True:
        print("=== CADASTRO DE JOGADORES ===")
        print("1 - Cadastrar Novo Jogador")
        print("2 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            nome = input("Digite o nome do jogador: ")
            
            # Validação simples para garantir que a pontuação seja um número inteiro
            while True:
                pontuacao = input("Digite a pontuação inicial: ")
                if pontuacao.isdigit():
                    break
                print("❌ Erro: A pontuação deve conter apenas números. Tente novamente.")

            salvar_jogador(nome, pontuacao)

        elif opcao == "2":
            print("Saindo do programa. Até logo!")
            break
            
        else:
            print("❌ Opção inválida! Tente novamente.\n")


# Executa o programa
if __name__ == "_main_":
    menu()
    if opcao == "1":
    name = input("Digite o nome do jogador: ")
    pontuacao = input("Digite a pontuação inicial: ")
    salvar_jogador(nome, pontuacao)
elif opcao == "2":
    print("Saindo do programa. Até logo!")   