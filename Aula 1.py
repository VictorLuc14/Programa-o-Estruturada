while True:
    acao = input("a-Explicação\nb-Atividade\nc-Finalizar\nDigite a ação: ")

    if (acao == "a"): #EXPLICAÇÃO

        aluno = input("digite seu nome: ")
        idade = int(input("digite sua idade: "))

        print (f"Olá, meu nome é {aluno} e tenho {idade} anos de idade \nvVocê nasceu no ano de {2026 - idade}")
    
    elif (acao == "b"): #ATIVIDADE
        
        atv = input("1-Bem-vindo\n2-Exibir data\nDigite o número da ação: ")
        
        if (atv == "1"): #BEM-VINDO
            nome = input("digite seu nome: ")
            print(f"Seja bem-vindo, {nome}")
        
        elif (atv == "2"): #DATA STRING
            dia = input("digite o dia: ")
            mes = input("digite o mês: ")
            ano = input("digite o ano: ")
            print (f"A data é {dia}/{mes}/{ano}")
        else:
            pass

    elif (acao == "c"): #FINALIZAR
        
        print("Programa finalizado")

    else:
        pass