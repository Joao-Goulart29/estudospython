produtos = []
print ("cadastro iniciado")
while True: 
    print ("1 - Cadastrar")
    print ("2 - Consultar")
    print ("3 - Sair")
    opcao = input ("Escolha uma opção: ")
    if opcao == "1":
        nome = input ("Digite o nome do produto:")
        quantidade = int (input ("Digite a quantidade do produto:"))
        preco = float (input ("Digite o preço do produto:").replace(",", "."))
        produto = {"nome": nome, "quantidade": quantidade, "preco": preco} 
        produtos.append(produto)
        print ("Produto cadastrado com sucesso!")
    elif opcao == "2":
        print ("consultando cadastro...")
        for produto in produtos:
            print (f"Nome: {produto['nome']}, Quantidade: {produto['quantidade']}, Preço: {produto['preco']}") 
    elif opcao == "3":
        break


