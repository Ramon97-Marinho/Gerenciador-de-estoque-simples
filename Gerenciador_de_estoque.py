# Sistema de controle de estoque de eletrônicos
# Aluno: Ramon Marinho Santos

# Descrição:
# Sistema de gerenciamento de estoque para uma loja de eletrônicos.

# Funções: adicionar, atualizar, excluir e visualizar produtos.  


# Sistema de Controle de Estoque, Clientes e Vendas

# Sistema utilizando listas e dicionários para organização dos dados dos clientes e estoque.

# Coloquei um exemplo de uma venda realizada para interação como exemplo.


estoque = {}
clientes = []
vendas = []

# 1.Funções principais
def menu():
    print("\n===== MENU =====")
    print("1 - Adicionar produto")
    print("2 - Atualizar produto")
    print("3 - Excluir produto")
    print("4 - Visualizar estoque")
    print("5 - Cadastrar cliente")
    print("6 - Registrar venda")
    print("7 - Visualizar vendas")
    print("8 - Sair")


# 2. Funções do menu principal.
def adicionar_produto():
    nome = input("Nome do produto: ").lower()

    if nome in estoque:
        print("Produto já cadastrado.")
        return

    preco = float(input("Preço do produto: R$ "))
    quantidade = int(input("Quantidade em estoque: "))

    estoque[nome] = {"preco": preco, "quantidade": quantidade}
    print("Produto adicionado com sucesso!")

# 3. Atualizando o produto no estoque.
def atualizar_produto():
    nome = input("Produto para atualizar: ").lower()

    if nome not in estoque:
        print("Produto não encontrado.")
        return

    estoque[nome]["preco"] = float(input("Novo preço: R$ "))
    estoque[nome]["quantidade"] = int(input("Nova quantidade: "))
    print("Produto atualizado com sucesso!")

# 4. Excluindo do sistema um produto.
def excluir_produto():
    nome = input("Produto para excluir: ").lower()

    if nome not in estoque:
        print("Produto não encontrado.")
        return

    del estoque[nome]
    print("Produto excluído com sucesso!")


# 4. Função para visualizar o estoque.
def visualizar_estoque():
    if not estoque:
        print("Estoque vazio.")
        return

    print("\n===== ESTOQUE =====")
    for nome, dados in estoque.items():
        print(f"Produto: {nome.capitalize()}")
        print(f"Preço: R$ {dados['preco']:.2f}")
        print(f"Quantidade: {dados['quantidade']}")
        print("-" * 25)

def cadastrar_cliente():
    nome = input("Nome do cliente: ").lower()

    if nome in clientes:
        print("Cliente já cadastrado.")
        return

    clientes.append(nome)
    print("Cliente cadastrado com sucesso!")

def registrar_venda():
    cliente = input("Nome do cliente: ").lower()

    if cliente not in clientes:
        print("Cliente não cadastrado.")
        return

    produto = input("Produto vendido: ").lower()

    if produto not in estoque:
        print("Produto não encontrado.")
        return

    quantidade = int(input("Quantidade vendida: "))

    if quantidade > estoque[produto]["quantidade"]:
        print("Quantidade insuficiente em estoque.")
        return

    total = quantidade * estoque[produto]["preco"]
    estoque[produto]["quantidade"] -= quantidade

    vendas.append({
        "cliente": cliente,
        "produto": produto,
        "quantidade": quantidade,
        "total": total
    })

    print(f"Venda registrada com sucesso! Total: R$ {total:.2f}")

def visualizar_vendas():
    if not vendas:
        print("Nenhuma venda registrada.")
        return

    print("\n===== VENDAS REALIZADAS =====")
    for venda in vendas:
        print(f"Cliente: {venda['cliente'].capitalize()}")
        print(f"Produto: {venda['produto'].capitalize()}")
        print(f"Quantidade: {venda['quantidade']}")
        print(f"Total: R$ {venda['total']:.2f}")
        print("-" * 30)

# Menu principal do sistema de controle de estoque.
while True:
    menu()
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        adicionar_produto()
    elif opcao == "2":
        atualizar_produto()
    elif opcao == "3":
        excluir_produto()
    elif opcao == "4":
        visualizar_estoque()
    elif opcao == "5":
        cadastrar_cliente()
    elif opcao == "6":
        registrar_venda()
    elif opcao == "7":
        visualizar_vendas()
    elif opcao == "8":
        print("Encerrando o sistema...")
        break
    else:
        print("Opção inválida.")
        

    
