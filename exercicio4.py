reais = float(input("Quantos reais você tem para viajar? "))
cotacaoD = 5.32
cotacaoE = 6.16
cotacaoUcrania = 0.1274
convD = reais / cotacaoD
convE = reais / cotacaoE
convUc = reais / cotacaoUcrania

print(f"Seus R${reais} convertidos em USD(Dólar Comercial): ${convD:.02f}\n"
      f"Em EUR(Euro Comercial): €{convE:.02f}\n"
      f"Em Hryvnia(Ucranianinhos): ₴{convUc:.02f}")