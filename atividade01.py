salario = float(input(f'Informe salário: '))
vendas = float(input(f'Informe o total de vendas: '))

if vendas > 1000:
    bonus = 100
    salario_final = salario + bonus
    #print(f'')
else:
    bonus = 20
    salario_final = salario + bonus

print(f'\nSalário inicial: {salario}')
print(f'Bônus: {(salario_final - salario): .2f}')
print(f'Salário final: {salario_final}')




#valor do seu salário e o total de vendas realizadas
#Se o valor das vendas for maior que R$ 1000,00, o funcionário deve receber um bônus de R$ 100,00. Caso contrário, deve receber um bônus de R$ 20,00. 
#Ao final, o programa deve exibir o salário inicial, o valor do bônus recebido e o salário final atualizado. 