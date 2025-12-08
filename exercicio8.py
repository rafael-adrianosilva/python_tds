nume = 0

for i in range(5):
    numero = int(input(f"Digite o {i+1}° numero: "))
    if numero % 2 == 0:
        print(f"Os números: {numero} são PARES")
        nume += 1
print(f'{nume} são pares')