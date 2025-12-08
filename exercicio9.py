import os

def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

nome = input('Digite seu nome: ')
saldo = 0
tentativas = 3

while tentativas > 0:
    senha = input('Faça o login com sua senha: ')
    if senha == '123456':
        limpar_tela()
        print(f'Olá {nome}. Seja bem-vindo ao nosso banco!')
        
        while True:
            print(f'\nSeu saldo atual é de R$ {saldo:.2f}')
            print('1 - Depositar')
            print('2 - Ver saldo')
            print('0 - Sair')
            
            opcao = input('\nEscolha uma opção: ')
            
            if opcao == '1':
                limpar_tela()
                valor = float(input('Digite o valor do depósito: R$ '))
                if valor > 0:
                    saldo += valor
                    print(f'Depósito de R$ {valor:.2f} realizado com sucesso!')
                else:
                    print('Valor inválido!')
                limpar_tela()
                
            elif opcao == '2':
                limpar_tela()
                print(f'Seu saldo atual é de R$ {saldo:.2f}')
                input('\n Enter para voltar ao menu')
                limpar_tela()
                
            elif opcao == '0':
                limpar_tela()
                print(f'Até logo')
                break
            else:
                limpar_tela()
                print('Opção inválida!')
        break
    else:
        tentativas -= 1
        if tentativas == 0:
            print('Sua senha foi bloqueada! Por favor, dirija-se a um de nossos caixas.')
        else:
            print(f'Senha incorreta. Você tem mais {tentativas} tentativas.')
