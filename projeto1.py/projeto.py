import random


def carregar_produtos():
    produtos = []
    try:
        with open("produtos.txt", "r") as arquivo:
            for linha in arquivo:
                linha = linha.strip()
                if linha:  
                    partes = linha.split(";")
                    if len(partes) == 2: 
                        nome, preco = partes
                        produtos.append({"nome": nome, "preco": float(preco)})
    except FileNotFoundError:
        
        with open("produtos.txt", "w") as arquivo:
            arquivo.write("Abacaxi;30.0\n")
        produtos = [{"nome": "Abacaxi", "preco": 30.0}]
    return produtos


def salvar_produtos(produtos):
    with open("produtos.txt", "w") as arquivo:
        for p in produtos:
            arquivo.write(f"{p['nome']};{p['preco']}\n")


def menu_administrador(produtos):
    print("\n--- MENU DO ADMINISTRADOR ---")
    print("1 - Cadastrar produto")
    print("2 - Listar produtos")
    print("3 - Voltar")
    opcao = input("Escolha: ")

    if opcao == "1":
        nome_produto = input("Nome do produto: ")
        preco_aleatorio = random.randint(10, 100)
        produtos.append({"nome": nome_produto, "preco": preco_aleatorio})
        salvar_produtos(produtos)
        print(f"Produto '{nome_produto}' cadastrado com preço R${preco_aleatorio}.")
    elif opcao == "2":
        print("\n--- PRODUTOS CADASTRADOS ---")
        for p in produtos:
            print(f"- {p['nome']} - R${p['preco']}")
    elif opcao == "3":
        return  
    else:
        print("Opção inválida!")
    
    menu_administrador(produtos)  


def menu_operador(produtos):
    print("\n--- MENU DO OPERADOR ---")
    print("1 - Listar produtos")
    print("2 - Comprar produtos")
    print("3 - Voltar")
    opcao = input("Escolha: ")

    if opcao == "1":
        print("\n--- PRODUTOS DISPONÍVEIS ---")
        for i, p in enumerate(produtos):
            print(f"{i+1} - {p['nome']} - R${p['preco']}")
    elif opcao == "2":
        carrinho = []
        while True:
            print("\n--- COMPRAR PRODUTOS ---")
            for i, p in enumerate(produtos):
                print(f"{i+1} - {p['nome']} - R${p['preco']}")
            print("0 - Finalizar compra")

            escolha = int(input("Escolha o número do produto: "))
            if escolha == 0:
                break
            elif 1 <= escolha <= len(produtos):
                carrinho.append(produtos[escolha-1])
                print(f"{produtos[escolha-1]['nome']} adicionado ao carrinho.")
            else:
                print("Opção inválida!")

        if carrinho:
            total = sum(item['preco'] for item in carrinho)
            print(f"\nTotal da compra: R${total}")
            print("Forma de pagamento: ")
            print("1 - Débito\n2 - Crédito\n3 - Pix")
            pagamento = input("Escolha: ")
            print("Compra finalizada com sucesso!")
        else:
            print("Nenhum produto comprado.")
    elif opcao == "3":
        return  
    else:
        print("Opção inválida!")

    menu_operador(produtos)  


def menu_principal():
    produtos = carregar_produtos()

    opcao = 0
    while opcao != 3:
        print("\n=== MENU PRINCIPAL ===")
        print("1 - Entrar como Administrador")
        print("2 - Entrar como Operador")
        print("3 - Sair")
        opcao = int(input("Escolha: "))

        if opcao == 1:
            nome_adm = input("Digite seu nome, Administrador: ")
            print(f"Bem-vindo, {nome_adm}!")
            menu_administrador(produtos)
        elif opcao == 2:
            nome_op = input("Digite seu nome, Operador: ")
            print(f"Bem-vindo, {nome_op}!")
            menu_operador(produtos)
        elif opcao == 3:
            print("Encerrando o programa...")
        else:
            print("Opção inválida! Tente novamente.")


menu_principal()
