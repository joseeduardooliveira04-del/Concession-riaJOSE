cliente = {
    "nome": input("Digite seu nome: "), #Guarda o nome do cliente
    "telefone": input("Digite seu telefone: "), #Guarda o telefone do cliente
    "saldo": float(input("Digite seu saldo: ")), #Saldo convertido para float
}

# Tabela de preços de referência (FIPE) para os veículos
#Dicionário com marca/modelo e valor de referência
tabela_precos = {
    "Q7": 159000.0,
    "M5": 290000.0,
    "Escalade": 350000.0,
    "Cayenne": 310000.0,
    "RS6avant": 420000.0,
    "Corvette": 650000.0,
}

# Lista de tuplas
carros_aluguel = [
    ("Audi", "Q7"),
    ("BMW", "M5"),
    ("Cadillac", "Escalade"),
]

carros_vendas = [
    ("Porsche", "Cayenne"),
    ("Audi", "RS6avant"),
    ("Chevrolet", "Corvette"),
    ("BMW", "M5")
]

# Menu principal do sistema
# Exibe as opções para o usuário escolher
def menu():
    print("\n===== JK VEÍCULOS =====")
    print("1 - Vender veículo")
    print("2 - Alugar veículo")
    print("3 - Comprar veículo")
    print("4 - Ver saldo disponível")
    print("0 - Sair")

def vender_veiculo():
    print("\n--- JK VEÍCULOS ---")
    marca = input("Digite o marca do veículo: ")
    modelo = input("Digite o modelo do veículo: ")

    if modelo not in tabela_precos:
        print("Este veículo não está na tabela de referência. Venda não realizada.")
        return

    valor_referencia = tabela_precos[modelo]
    proposta = valor_referencia * 0.80

    print(f"\nValor de referência: R$ {valor_referencia:.2f}")
    print(f"Proposta da concessionária: R$ {proposta:.2f}")

    confirmacao = input("Deseja vender o veículo? (s/n): ").lower()

    if confirmacao == "s":
        cliente["saldo"] += proposta
        print("Venda realizada com sucesso!")
        carros_vendas.append((marca, modelo))
    else:
        print("Venda cancelada!")

def alugar_veiculo():
    print("\n---ALUGUEL DE VEÍCULO--- ")

    if not carros_aluguel:
        print("Não há veículos disponíveis para aluguel.")
        return

    print("\nVeículos disponíveis: ")
    for i, veiculo in enumerate(carros_aluguel):
        print(f"{i + 1} - {veiculo[0]} ({veiculo[1]})")

    escolha = int(input("Escolha o número do veículo: ")) - 1

    if escolha < 0 or escolha >= len(carros_aluguel):
        print("Opção inválida.")
        return

    dias = int(input("Por quantos dias deseja alugar? "))
    daily_rate = 450  # R$450 por dia
    valor_total = dias * daily_rate

    print(f"Valor total do aluguel: R$ {valor_total:.2f}")

    if cliente["saldo"] < valor_total:
        print("Saldo insuficiente.")
        return

    confirmacao = input("Confirmar aluguel? (s/n): ").lower()
    if confirmacao == "s":
        cliente["saldo"] -= valor_total
        carro = carros_aluguel.pop(escolha)
        print(f"Você alugou '{carro[0]} ({carro[1]})'.")
    else:
        print("Aluguel cancelado.")

def comprar_carro():
    print("\n--- COMPRA DE VEÍCULO ---")

    if not carros_vendas:
        print("Não há veículos para venda.")
        return

    print("\nVeículos à venda: ")
    for i, carro in enumerate(carros_vendas):
        print(f"{i + 1} - {carro[0]} ({carro[1]})")

    escolha = int(input("Escolha o número do veículo: ")) - 1

    if escolha < 0 or escolha >= len(carros_vendas):
        print("Opção inválida.")
        return

    modelo = carros_vendas[escolha][1]

    if modelo not in tabela_precos:
        print("Preço do veículo não encontrado na tabela de referência.")
        return

    valor_base = tabela_precos[modelo]
    valor_final = valor_base * 1.20

    print(f"Valor do veículo: R$ {valor_final:.2f}")

    if cliente["saldo"] < valor_final:
        print("Saldo insuficiente.")
        return

    confirmacao = input("Confirmar compra? (s/n): ").lower()
    if confirmacao == "s":
        cliente["saldo"] -= valor_final
        carro = carros_vendas.pop(escolha)
        print(f"Você comprou '{carro[0]} ({carro[1]})'.")
    else:
        print("Compra cancelada.")

# PROGRAMA PRINCIPAL
while True:
    menu()
    opcao = int(input("Escolha uma opção: "))

    if opcao == 1:
        vender_veiculo()
    elif opcao == 2:
        alugar_veiculo()
    elif opcao == 3:
        comprar_carro()
    elif opcao == 4:
        print("\n--- Veículos para aluguel ---")
        if carros_aluguel:
            for marca, modelo in carros_aluguel:
                print(f"- {marca} ({modelo})")
        else:
            print("Nenhum veículo para aluguel.")

        print("\n--- Veículos para venda ---")
        if carros_vendas:
            for marca, modelo in carros_vendas:
                print(f"- {marca} ({modelo})")
        else:
            print("Nenhum veículo à venda.")

        print(f"\nSaldo atual: R$ {cliente['saldo']:.2f}")
    elif opcao == 0:
        print("Saindo do sistema. Até logo!")
        break
    else:
        print("Opção inválida. Tente novamente.")
