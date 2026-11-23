from analisador import analisar_texto
from crud import MENSAGENS, excluir, listar, nova_analise, atualizar


def analisar():
    texto = input("Cole o seu texto: ")
    risco_final, gatilhos = analisar_texto(texto)

    print("Risco final:", risco_final)
    print("Gatilhos:", ", ".join(gatilhos) if gatilhos else "nenhum")
    print(MENSAGENS[risco_final])

    nova_analise(risco_final, gatilhos)
    print("\n" + "*" * 40)


def menu():
    print("\n" + "-" * 40)
    print("Sistema de Análise de Risco para IA")
    print("-" * 40)
    print("1 - Nova Análise")
    print("2 - Listar Análises")
    print("3 - Atualizar Análise")
    print("4 - Excluir Análise")
    print("5 - Sair")
    print("-" * 40)


if __name__ == "__main__":
    while True:
        menu()
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            analisar()
        elif opcao == "2":
            listar()
        elif opcao == "3":
            atualizar()
        elif opcao == "4":
            excluir()
        elif opcao == "5":
            print("Finalizando sistema...")
            break
        else:
            print("Opção inválida.")
