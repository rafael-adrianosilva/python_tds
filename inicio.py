# print('Hello World')
# print('Olá Mundo!')
# print('P.O.V')

# from datetime import datetime
# ano_atual = datetime.now().year
# clube = "SCCP"
# campeonato_mundial = 2
# ano_fundacao = 1910
# print(f"{clube} possui {campeonato_mundial} títulos mundiais.")
# print(f"São {ano_atual - ano_fundacao} anos de existência.")

# escola = 'Senai'
# curso = 'Técnico em Desenvolvimento de Sistemas'
# uc = 'Lógica de Programação e Algoritmos';
# print(
#     f"Escola: {escola}\n"
#     f"Curso: {curso}\n"
#     f"Unidade Curricular: {uc}"
# )

# print(f"Matrícula do Junior é {25:06d}.")
# print(f"Matrícula da Alice é {14785:06d}.")
# print(f"Matrícula do José é {100258:06d}.")


# print(f"Valor de pi é {3.14159265352384633}.")
# print(F"Valor de pi é {3.14159265352384633:.20f}.")

# notal = int(input("Informe a nota do bimestre 1 (0-100): "))
# nota2 = int(input("Informe a nota do bimestre 2 (0-100): "))
# media = (notal + nota2) / 2
# if media >= 60:
#     print("Aprovado")
# else:
#     print("Reprovado")

print (f'Programa de empréstimos. '
       f'Responda: (0-Não ou 1-Sim) ')
nome_negativado = int(input('Possui nome negativado? ')) 
if nome_negativado == 1: #SIM
    print('Não pode realizar empréstimo ')
else:
    carteira_assinada = int(input('Possui carteira assinada? '))
    if carteira_assinada == 0: #NÃO
        print('Não pode realizar empréstimo ')
    else:
        possui_casa_propria = int(input('Possui casa própria? '))
        if possui_casa_propria == 0: #NÃO
            print('Não pode realizar empréstimo ')
        else:
            print('Conceder empréstimo ')