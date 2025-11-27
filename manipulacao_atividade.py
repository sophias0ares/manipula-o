nome_pessoa = input("Digite o Nome da Pessoa que Deseja Cadastrar: ")
idade_pessoa = int (input("Digite a Idade da Pessoa que Deseja Cadastrar: "))
email_pessoa =input ("Digite o Email da Pessoa que Deseja Cadastrar: ") 
with open ("1cadastro.txt", "a", encoding= "UTF-8") as arquivo:
    arquivo.write(f"{nome_pessoa} | {idade_pessoa} | {email_pessoa} \n")

