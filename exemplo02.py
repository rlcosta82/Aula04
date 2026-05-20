#Teste para duas situações
#setor A e Tempo de Casa 3 anos (18%)

# Entradas
tempo = float(input('Informe o tempo de casa:'))
setor = input('Informe o setor:').strip().upper()
print(setor)
salario = float(input('Informe o salário: '))

if setor == 'A' or tempo >= 3:      #and - or
    # aumento
    print('18%')
    aumento = salario * 0.18
    novo_salario = salario + aumento
else:
    print('9%')
    aumento = salario * 0.09
    novo_salario = salario + aumento

    print(f'\nAumento de {aumento: .2f}')
    print(f'Novo salário {novo_salario: .2f}')