camisas = int(input("Digite quantas camisas você deseja comprar: "))
valor = camisas * 12.50

if camisas <= 5:
        valorF = valor-(valor*0.03)
        print(f"O valor da camisa com desconto de 3% é de: R${valorF:.02F}")
elif camisas <= 10:
        valorF = valor-(valor*0.05)
        print(f"O valor das camisas com desconto de 5% é de: R${valorF:.02F}")
else:
        valorF = valor-(valor*0.07)
        print(f"O valor das camisas com desconto de 7% é de: R${valorF:.02F}")