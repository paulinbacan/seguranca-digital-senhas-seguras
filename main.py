
from gerador import gerar_senha
from avaliador import avaliar_senha
from matematica import calcular_combinacoes

def menu():
    while True:
        print("\n===== SEGURANÇA DIGITAL =====")
        print("1 - Gerar senha segura")
        print("2 - Avaliar uma senha")
        print("3 - Calcular combinações possíveis")
        print("4 - Sair")

        opcao = input("\nEscolha uma opção: ")

        if opcao == "1":
            tamanho = int(input("Digite o tamanho da senha: "))
            print("Senha gerada:", gerar_senha(tamanho))

        elif opcao == "2":
            senha = input("Digite sua senha: ")
            print(avaliar_senha(senha))

        elif opcao == "3":
            tamanho = int(input("Tamanho da senha: "))
            calcular_combinacoes(tamanho)

        elif opcao == "4":
            print("Programa encerrado!")
            break

        else:
            print("Opção inválida!")

if __name__ == "__main__":
    menu()
  
