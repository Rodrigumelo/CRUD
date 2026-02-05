
usuarios = [] #Essa lista vai guardar todos os usuários.

while True: #while → “enquanto” / True → condição sempre verdadeira. #“Enquanto for verdadeiro (e sempre será), continue executando o bloco de código.”
            
    print("\n======= MENU =======") #\n é um caractere especial de escape que significa nova linha (newline). Ele pula uma linha antes de continuar o texto.
    print("1 - Cadastrar usuário")
    print("2 - Listar usuário")
    print("3 - Atualizar usuário")
    print("4 - Deletar usuário")
    print("0 - sair")
    
    opcao = input("Escolha uma opção: ") #opcao é uma variável que recebe uma entrada do usuário. / Tudo que vem do input() é do tipo string (str), mesmo que o usuário digite um número.

    if opcao == "1":
        nome = input("Digite o nome: ") #Variáveis
        idade = int(input("Digite a idade: "))

        usuario = { #Dicionário
            "nome": nome, 
            "idade": idade
        }

        usuarios.append(usuario) # append adiciona um dicionário dentro da lista
        print("Usuário cadastrado com sucesso!")

    elif opcao == "2":
        if len(usuarios) == 0: #len() → verifica se a lista está vazia
            print("Nenhum usuário cadastrado.")
        else:
            print("\nLista de usuários: ") #\n é um caractere especial de escape que significa nova linha (newline). Ele pula uma linha antes de continuar o texto.
            for i, usuario in enumerate(usuarios): #for → percorre a lista / i índice (posição) / usuario item da lista / in significa “está dentro de” ou “pertence a” / enumerate(usuarios) retorna índice + elemento
                print(f"{i+1} - Nome: {usuario['nome']} | Idade: {usuario['idade']}") #f" → ativa a formatação / {i+1} → imprime o índice + 1 / {usuario['nome']} → pega o valor da chave nome / {usuario['idade']} → pega o valor da chave idade



    elif opcao == "3":
        print("Opção atualizar usuário")
    elif opcao == "4":
        print("Opção deletar usuário")
    elif opcao == "0":
        print("Saindo do sistema")
        break #Quando um break é encontrado, o loop é interrompido e o fluxo de execução continua com a próxima instrução fora do loop.
    else:
        print("Opção inválida")