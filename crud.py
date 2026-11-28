import re

palavras_chaves = [
    ["nome", "baixo"], ["cargo", "baixo"], ["cpf", "alto"], ["salario", "alto"],
    ["bancario", "alto"], ["conta bancaria", "alto"], ["setor", "baixo"],
    ["despesa", "medio"], ["orcamento", "medio"], ["faturamento", "alto"],
    ["software", "baixo"], ["mensagem de erro", "baixo"], ["servidor", "alto"],
    ["codigo-fonte", "alto"], ["codigo fonte", "alto"], ["senha", "alto"],
    ["credencial", "alto"], ["token", "alto"], ["api key", "alto"],
    ["chave de api", "alto"], ["fornecedor", "baixo"], ["contrato", "medio"],
    ["valor do contrato", "alto"], ["clausula", "alto"], ["projeto", "medio"],
    ["cronograma", "medio"], ["produto nao lancado", "alto"], ["lancamento", "alto"],
    ["estrategia", "alto"], ["plano de expansao", "alto"], ["meta de vendas", "alto"],
    ["concorrente", "alto"],
]

octeto = r"(?:25[0-5]|2[0-4]\d|1?\d?\d)"

padroes = [
    ["CPF", r"\b\d{3}\.?\d{3}\.?\d{3}-?\d{2}\b", "alto"],
    ["Cartão", r"\b(?:\d{4}[ -]?){3}\d{4}\b", "alto"],
    ["IP", r"\bip\b", "alto"],
    ["Endereço IP", r"\b(?:" + octeto + r"\.){3}" + octeto + r"\b", "alto"],
    ["Banco", r"\bbanco\b(?!\s+de\s+dados)", "alto"],
    ["Chave de API", r"\b(?:sk|pk)[-][a-z0-9-]{16,}\b|\bakia[a-z0-9]{16}\b|\bghp_[a-z0-9]{20,}\b", "alto"],
    ["Senha informada", r"\b(?:senha|password|pwd)\s*[:=]\s*\S+", "alto"],
    ["Agência", r"\bagencia\s*:?\s*\d{3,5}", "alto"],
    ["Conta", r"\bconta\s*(?:corrente\s*)?:?\s*\d{4,}", "alto"],
    ["Número de contrato", r"\bcontrato\D{0,12}\d{3,}", "medio"],
    ["Valor em R$", r"r\$\s*\d[\d.,]*", "medio"],
]

mensagens = {
    "BAIXO": "Sem risco identificado. Pode continuar.",
    "MEDIO": "Existem dados internos. Revise antes de usar.",
    "ALTO": "Tem dados sensíveis. Não compartilhe com IA pública.",
}

com_acento = "áàãâéêíóõôúç"
sem_acento = "aaaaeeiooouc"

ARQUIVO = "historico.txt"


def carregar_historico():
    historico = []

    try:
        with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
            for linha in arquivo:
                partes = linha.rstrip("\n").split("\t", 2)

                if len(partes) == 3:
                    risco = partes[0]
                    quantidade = int(partes[1])

                    if partes[2] == "-":
                        gatilhos = []
                    else:
                        gatilhos = partes[2].split(";")

                    historico.append([risco, quantidade, gatilhos])

    except FileNotFoundError:
        with open(ARQUIVO, "w", encoding="utf-8"):
            pass

    except (ValueError, OSError):
        print("Erro ao ler o histórico de análises.")

    return historico


def salvar_historico(historico):
    try:
        with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
            for registro in historico:
                risco = registro[0]
                quantidade = registro[1]

                if registro[2]:
                    gatilhos = ";".join(registro[2])
                else:
                    gatilhos = "-"

                arquivo.write(f"{risco}\t{quantidade}\t{gatilhos}\n")

        return True

    except OSError:
        print("Não foi possível salvar o histórico.")
        return False


def analisar():
    texto = input("\nCole o seu texto para análise: ")

    if not texto.strip():
        print("O texto está vazio.")
        return

    texto = texto.lower()

    texto_sem_acento = ""
    for letra in texto:
        posicao = com_acento.find(letra)
        if posicao != -1:
            texto_sem_acento += sem_acento[posicao]
        else:
            texto_sem_acento += letra

    texto = texto_sem_acento

    gatilhos = []
    riscos = []

    for palavra, risco in palavras_chaves:
        if re.search(r"\b" + re.escape(palavra) + r"\b", texto):
            gatilhos.append(palavra)
            riscos.append(risco)

    for nome, regex, risco in padroes:
        if re.search(regex, texto):
            gatilhos.append(nome)
            riscos.append(risco)

    if "alto" in riscos:
        risco_final = "ALTO"
    elif "medio" in riscos:
        risco_final = "MEDIO"
    else:
        risco_final = "BAIXO"

    print("Risco final:", risco_final)
    print("Gatilhos:", ", ".join(gatilhos) if gatilhos else "nenhum")
    print(mensagens[risco_final])

    historico = carregar_historico()
    historico.append([risco_final, len(gatilhos), gatilhos])

    if salvar_historico(historico):
        print("Análise salva no histórico.")

    print("\n" + "*" * 40)


def listar():
    historico = carregar_historico()

    print("Histórico de Análises")

    if not historico:
        print("(vazio)")
        print("\n" + "*" * 40)
        return

    for numero, registro in enumerate(historico, 1):
        print(
            "Análise", numero,
            "-", "Risco:", registro[0],
            "-", registro[1], "gatilho(s)"
        )

    print("\n" + "*" * 40)


def escolher(mensagem, historico):
    escolha = input(mensagem)

    if escolha.isdigit() and 1 <= int(escolha) <= len(historico):
        return int(escolha)

    return None


def atualizar():
    historico = carregar_historico()

    if not historico:
        print("Lista vazia. Não há análises para atualizar.")
        return

    numero = escolher("Número da análise: ", historico)

    if numero is None:
        print("Essa análise não existe.")
        return

    novo_risco = input("Novo risco (BAIXO, MEDIO, ALTO): ").upper()

    if novo_risco not in mensagens:
        print("Risco inválido.")
        return

    historico[numero - 1][0] = novo_risco

    if salvar_historico(historico):
        print("Análise atualizada com sucesso.")

    print("\n" + "*" * 40)


def excluir():
    historico = carregar_historico()

    if not historico:
        print("Lista vazia. Não há análises para excluir.")
        return

    numero = escolher("Número da análise para excluir: ", historico)

    if numero is None:
        print("Essa análise não existe.")
        return

    historico.pop(numero - 1)

    if salvar_historico(historico):
        print("Análise excluída com sucesso.")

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
