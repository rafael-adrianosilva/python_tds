# a1 = list(range(10, 16))
# a2 = list(range(10, 16, 2))
# a3 = list(range(16, 10, -1))
# a4 = list(range(16, 10, -2))

# print(a1, a2, a3, a4)

# print('GoToSleep')
# while True:
#     n1 = int(input('Informe o primeiro GoToSleep: '))
#     n2 = int(input('Informe o segundo GoToSleep: '))
#     if n2 == 0:
#         print('Divisor não pode ser 0.')
#         break
#     print(f"{n1} / {n2} = { (n1/n2) :.2f}")
#     print('Fim da Operação GoToSleep')

a1 = int(input('Quantos números quer digitar? '))

if a1 <= 0:
    print('Digite um número positivo')
else:
    soma = 0

    for i in range(a1):
        numero = float(input(f"Digite o {i+1}° numero: "))
        soma += numero

    media = soma / a1

    print(f'A média aritmética dos {a1} números é: {media:.2f}')