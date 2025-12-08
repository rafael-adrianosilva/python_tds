plataforma = input("Qual plataforma você assiste: ")
horas = int(input("Quantas horas você assiste por semana: "))
valor = float(input("Qual o valor mensal da plataforma: "))

print(f"O valor da {plataforma} por hora, é de: R${(horas*4)/valor:.02f}")