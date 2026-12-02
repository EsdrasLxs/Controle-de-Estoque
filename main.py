vinho1 = "Portugal", "Bico Amarelo Branco", 51, 79.90
vinho2 = "Chile", "El Raco Carmenere", 35, 39.90
vinho3 = "Chile", "El Raco Chardonnay", 23, 39.90 
vinho4 = "Argentina", "Malma Patagonico Blend Tinto", 12, 89.90
vinho5 = "Italia", "Ricciadoro Sangiovese Tinto", 6, 49.90
while True:
    consulta = str(input('Qual vinho? [0] para sair ')).strip().title()
    if consulta == "0":
        break
    if consulta == 'Bico Amarelo Branco':
        print(f'Vinho: {vinho1[1]}')
        print(f'Origem: {vinho1[0]}')
        print(f'Quantidade(Garrafas): {vinho1[2]}')
        print(f'Preço: {vinho1[3]}')
    if consulta == 'El Raco Carmenere':
        print(f'Vinho: {vinho2[1]}')
        print(f'Origem: {vinho2[0]}')
        print(f'Quantidade(Garrafas): {vinho2[2]}')
        print(f'Preço: {vinho2[3]}')
    if consulta == 'El Raco Chardonnay':
        print(f'Vinho: {vinho3[1]}')
        print(f'Origem: {vinho3[0]}')
        print(f'Quantidade(Garrafas): {vinho3[2]}')
        print(f'Preço: {vinho3[3]}')
    if consulta == 'Malma Patagonico Blend Tinto':
        print(f'Vinho: {vinho4[1]}')
        print(f'Origem: {vinho4[0]}')
        print(f'Quantidade(Garrafas): {vinho4[2]}')
        print(f'Preço: {vinho4[3]}')
    if consulta == 'Ricciadoro Sangiovese Tinto':
        print(f'Vinho: {vinho5[1]}')
        print(f'Origem: {vinho5[0]}')
        print(f'Quantidade(Garrafas): {vinho5[2]}')
        print(f'Preço: {vinho5[3]}')
