print('''
[codigo 1] - Sul
[codigo 2] - Norte
[codigo 3] - Leste
[codigo 4] - Oeste
[codigo 5 ou 6] - Nordeste
[codigo 7, 8 ou 9] - Sudeste
[codigo 10] - Centro-Oeste
[codigo 11] - Nordeste      
''')

codigo = int(input('Escolha uma opção: '))

match codigo:
    case 1:
        print('Sul')
    case 2:
        print('Norte')
    case 3:
        print('Leste')
    case 2:
        print('Oeste')
    case 5 | 6:
        print('Nordeste')
    case n if 7 <= n <= 9:
        print('Sudeste')
    case n if 10 <= n <= 20:
        print('Serviços Gerais')
    case _:
        print('Importado')