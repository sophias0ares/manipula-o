nome_produto = input("Digite o nome do Produto: ")
preco_produto = float (input("Digite o preco do Produto: "))
with open ("1compras.txt", "a", encoding= "UTF-8") as arquivo:
    arquivo.write(f"{nome_produto} | {preco_produto} \n")

