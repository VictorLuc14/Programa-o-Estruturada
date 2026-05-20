# QUESTÃO 1

# numeros = []

# for i in range(5):
#     num = int(input("Digite um número: "))    
#     numeros.append(num)

# for numero  in numeros:
#     print (numero)
#---------------------------------------------

#QUESTÃO 2

# numerosInverso = []
# for i in range(10):
#   num = int(input("Digite um número: "))    
#   numerosInverso.insert(0, num)

# print (numerosInverso)
#---------------------------------------------

#QUESTÃO 3

# notas = []

# for i in range(4):
#     notas.append(float(input(f"Digite sua {i+1} nota:")))
# media = (notas[0]+notas[1]+notas[2]+notas[3])/4

# print(f"Notas: {notas} \nMédia: {media}")
#---------------------------------------------

#QUESTÃO 4
# consoantes = []

# for i in range(10):
#     letra = input("Digite uma letra: ")
#     if letra in "aeiou":
#         continue
#     consoantes.append(letra)

# print(consoantes)
#---------------------------------------------

#QUESTÃO 5

# numeros = []
# impares = []
# pares = []

# for i in range(20):
#     num = int(input("Digite um número: "))
#     numeros.append(num)
#     if num % 2 == 0:
#         pares.append(num)
#     else:
#         impares.append(num)
# print(f"Números: {numeros} \nPares: {pares} \nImpares{impares}")
#---------------------------------------------

#QUESTÃO 6

# medias = []
# maior7 = 0
# for aluno in range(3):
#     media = 0
#     for nota in range(4):
#         media += float(input("Digite sua nota: "))
#     media /= 4
#     medias.append(media)
#     print ("Próximo aluno")

# for num in medias:
#     if num >= 7.0:
#         maior7 += 1
# print (f"Médias: {medias} \nMaiores que 7.0: {maior7}")

#---------------------------------------------

#QUESTÃO 7

# numeros = []
# soma = 0
# multiplicacao = 1

# for num in range(5):
#     numeros.append(int(input("Digite um número: ")))

# for num in numeros:
#     soma += num
#     multiplicacao *= num

# print (f"Números: {numeros} \nSoma: {soma} \nMultiplicação: {multiplicacao}")

#---------------------------------------------

#QUESTÃO 8

# idade = []
# altura = []

# for pessoa in range(5):
#     print(f"Pessoa {pessoa+1}")
#     idade.append(int(input("Digite sua idade: ")))
#     altura.append(float(input("Digite sua altura: ")))

# for pessoa in range(4, -1 , -1):
#     print(f"Idade: {idade[pessoa]} Altura: {altura[pessoa]}")

#---------------------------------------------

#QUESTÃO 9

# numeros = []
# soma = 0

# for num in range(5):
#     numeros.append(int(input("Digite um número: ")))

# for num in numeros:
#     soma += num**2

# print (f"Soma: {soma}") 
