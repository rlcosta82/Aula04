tempo_casa = float(input('Tempo de casa? '))

if tempo_casa >= 5:
    print('Bônus ')
else: #se nao
    print('Sem bônus')


#---------------------------------------------
# Verifique o consumo do carro
# Se o consumo for maior que 12 Km/L - Carro Econômico
# Menor que 12 - Não econômico
#Entrada
distancia = float(input('Informe a distância percorrida: (Km): '))
combustivel = float(input('Combustivel gasto (litros) '))
#Processamento
consumo = distancia / combustivel

if consumo >= 12:
    print(f'Veículo econômico - Consumo de{consumo} Km/L')
else:
    print(f'Veículo Não Econômico - Consumo de {consumo}')
