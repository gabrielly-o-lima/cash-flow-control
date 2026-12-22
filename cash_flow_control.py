import math

# Lê e valida o valor digitado, aceitando vírgula ou ponto como decimal
def ler_valor():
    while True:
        entrada = input('Digite o valor (ex: 25,50): ').strip().replace(' ', '')

        if not entrada:
            print("Valor inválido. Digite um número.")
            continue

        if entrada.count(',') > 1:
            print("Valor inválido. Use apenas uma vírgula para os centavos.")
            continue

        if ',' in entrada:
            # Formato brasileiro: pontos são milhar, vírgula é decimal
            normalizado = entrada.replace('.', '').replace(',', '.')
        else:
            # Sem vírgula: o ponto (se houver) já é o decimal
            normalizado = entrada

        try:
            valor = float(normalizado)
        except ValueError:
            print("Digite apenas números.")
            continue

        if not math.isfinite(valor):
            print("Valor inválido. Por favor, digite um número finito.")
        elif valor <= 0:
            print("Valor inválido. Por favor, digite um número positivo.")
        else:
            return valor


def registrar_lancamento(lancamentos):
    while True:
        try:
            tipo = int(input('Digite o tipo de lançamento (1 para entrada, 2 para saída): '))
            if tipo not in [1, 2]:
                print("Tipo inválido. Por favor, digite 1 ou 2.")
            else:
                break
        except ValueError:
            print('Digite um número válido para o tipo de lançamento.')
    while True:
        descricao = input('Digite a descrição do lançamento: ').strip()
        if not descricao:
            print("Descrição inválida. Por favor, digite uma descrição.")
        else:
            break
    valor = ler_valor()
    lancamento = {'tipo': tipo, 'descricao': descricao, 'valor': valor}
    lancamentos.append(lancamento)


def mostrar_extrato(lancamentos):
    print("\n=== EXTRATO DE LANÇAMENTOS ===")
    if not lancamentos:
        print("Nenhum lançamento registrado.")
        return
    for lancamento in lancamentos:
        if lancamento['tipo'] == 1:
            tipo_descricao = "Entrada"
        else:
            tipo_descricao = "Saída"
        print(f"Tipo: {tipo_descricao}, Descrição: {lancamento['descricao']}, Valor: {lancamento['valor']:.2f}")
    print("===============================")

    
def calcular_saldo(lancamentos):
    saldo = 0
    for lancamento in lancamentos:
        if lancamento['tipo'] == 1:
            saldo += lancamento['valor']
        elif lancamento['tipo'] == 2:
            saldo -= lancamento['valor']
    return saldo


lancamentos = []


while True:
    print("\n=== CONTROLE DE CAIXA ===")
    print("1 - Registrar lançamento")
    print("2 - Ver extrato")
    print("3 - Calcular saldo")
    print("0 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1": 
        registrar_lancamento(lancamentos)
    elif opcao == "2": 
        mostrar_extrato(lancamentos)
    elif opcao == "3":
        saldo = calcular_saldo(lancamentos)
        print(f"Saldo: {saldo:.2f}")
        if saldo < 0: 
            print("Saldo negativo! Atenção aos gastos.")
        elif saldo == 0: 
            print("Saldo zerado!")
        else: 
            print("Saldo positivo! Continue assim.")
    elif opcao == "0":
        print("Até mais!")
        break
    else: 
        print("Opção inválida, tente novamente.")