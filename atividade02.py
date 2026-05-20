valor = float(input(f'Informe o valor da compra: '))
forma_pagamento = input(f'Informe a forma de pagamento: ').strip()
forma_pagamento = forma_pagamento.upper()

if valor > 250 and forma_pagamento == 'PIX':
    desconto = valor * 0.16
    valor_final = valor - desconto
    print(f'Desconto de 16% aplicado. Valor final: R$: {valor_final:.2f}')
else:
    print(f'Sem desconto. Valor a pagar R$ {valor:.2f}')




# O valor da compra e a forma de pagamento.
# Caso o valor da compra, seja maior que R$ 250,00 e a forma de pagamento PIX: 
# Aplicar um desconto de 16%. 
# Exibir o valor final com o desconto aplicado. 
# Caso qualquer uma dessas condições não seja atendida: 
# Exibir o valor original da compra (sem desconto) 