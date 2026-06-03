semanaDia = ["Segunda", "Terça", "Quarta", "Quinta", "Sexta", "Sábado", "Domingo"]
semana = []
relatorio = {
    "GastoTotal" : 0,
    "MédiaDia"   : 0,
    "MaiorGasto" : 0,
    "DiaMGasto"  : []
}

for i in range (0, 7):
    while True:
        try:
            dia = float(input(f"Digite o gasto de hoje ({semanaDia[i]}): "))
            if dia >= 0:
                semana.append(dia)

                relatorio["GastoTotal"]+= dia
                relatorio["MédiaDia"]+= dia
                if dia > relatorio["MaiorGasto"]:
                    relatorio["MaiorGasto"] = dia
                break
            else:
                print("Digite um valor igual ou maior que zero!")
        except ValueError:
            print("Digite um número, por favor!")

relatorio["MédiaDia"] = relatorio["MédiaDia"] / 7 

while True:
    if relatorio["MaiorGasto"] in semana:
        posicao = semana.index(relatorio["MaiorGasto"])
        relatorio["DiaMGasto"].append(semanaDia[posicao])
        semana.pop(posicao)
        semanaDia.pop(posicao)
    else:
        break


print(f"\nTotal de gastos da semana: {relatorio["GastoTotal"]:.2f}")
print(f"Média diária de gastos: {relatorio["MédiaDia"]:.2f}")
print(f"Maior gasto: {relatorio["MaiorGasto"]:.2f}")

if len(relatorio["DiaMGasto"]) == 1:
    print(f"Dia do maior gasto: {relatorio["DiaMGasto"][0]}")
else:
    print (f"Dias dos maiores gastos: ", end="")
    for dia in relatorio["DiaMGasto"]:
        print (f"{dia}", end=" ")
    print()