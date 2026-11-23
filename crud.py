MENSAGENS = {
    "BAIXO": "Sem risco identificado. Pode continuar.",
    "MEDIO": "Existem dados internos. Revise antes de usar.",
    "ALTO": "Tem dados sensíveis. Não compartilhe com IA pública.",
}

historico = []


def nova_analise(risco, gatilhos):
    historico.append([risco, len(gatilhos), gatilhos])


def listar():
    print("Histórico de Análises")
    if not historico:
        print("(vazio)")

    for numero, registro in enumerate(historico, 1):
        print("Análise", numero, "-", "Risco:", registro[0], "-", registro[1], "gatilho(s)")
    print("\n" + "*" * 40)


def escolher(mensagem):
    escolha = input(mensagem)
    if escolha.isdigit() and 1 <= int(escolha) <= len(historico):
        return int(escolha)
    return None


def atualizar():
    if not historico:
        print("Lista vazia. Não há análises para atualizar.")
        return

    numero = escolher("Número da análise: ")
    if numero is None:
        print("Essa análise não existe.")
        return

    novo_risco = input("Novo risco (BAIXO, MEDIO, ALTO): ").upper()
    if novo_risco not in MENSAGENS:
        print("Risco inválido.")
        return

    historico[numero - 1][0] = novo_risco
    print("Análise atualizada com sucesso.")
    print("\n" + "*" * 40)


def excluir():
    if not historico:
        print("Lista vazia. Não há análises para excluir.")
        return

    numero = escolher("Número da análise para excluir: ")
    if numero is None:
        print("Essa análise não existe.")
        return

    historico.pop(numero - 1)
    print("Análise excluída com sucesso.")
    print("\n" + "*" * 40)
