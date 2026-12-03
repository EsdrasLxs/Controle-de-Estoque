vinho1 = "Portugal", "Bico Amarelo Branco", 51, 79.90
vinho2 = "Chile", "El Raco Carmenere", 35, 39.90
vinho3 = "Chile", "El Raco Chardonnay", 23, 39.90 
vinho4 = "Argentina", "Malma Patagonico Blend Tinto", 12, 89.90
vinho5 = "Italia", "Ricciadoro Sangiovese Tinto", 6, 49.90
total1 = vinho1[2] * vinho1[3]
total2 = vinho2[2] * vinho2[3]
total3 = vinho3[2] * vinho3[3]
total4 = vinho4[2] * vinho4[3]
total5 = vinho5[2] * vinho5[3]
while True:
    consulta = str(input('Qual vinho? [0] para sair [1] para consultar a lista de vinhos  ')).strip().title()
    if consulta == "0":
        break
    elif consulta == "1":
        print(f'{vinho1[0]}: {vinho1[1]}')
        print(f'{vinho2[0]}: {vinho2[1]}, {vinho3[1]}')
        print(f'{vinho4[0]}: {vinho4[1]}')
        print(f'{vinho5[0]}: {vinho5[1]}')
        print(f'Valor total do estoque: R$ {total1 + total2 + total3 + total4 + total5 :.2f}')        
    elif consulta == 'Bico Amarelo Branco':
        print(f'Vinho: {vinho1[1]}')
        print(f'Origem: {vinho1[0]}')
        print(f'Quantidade(Garrafas): {vinho1[2]}')
        print(f'Preço: {vinho1[3]}')
        print(f'Valor total deste produto: R${total1}')
    elif consulta == 'El Raco Carmenere':
        print(f'Vinho: {vinho2[1]}')
        print(f'Origem: {vinho2[0]}')
        print(f'Quantidade(Garrafas): {vinho2[2]}')
        print(f'Preço: {vinho2[3]}')
        print(f'Valor total deste produto: R${total2}')
    elif consulta == 'El Raco Chardonnay':
        print(f'Vinho: {vinho3[1]}')
        print(f'Origem: {vinho3[0]}')
        print(f'Quantidade(Garrafas): {vinho3[2]}')
        print(f'Preço: {vinho3[3]}')
        print(f'Valor total deste produto: R${total3}')
    elif consulta == 'Malma Patagonico Blend Tinto':
        print(f'Vinho: {vinho4[1]}')
        print(f'Origem: {vinho4[0]}')
        print(f'Quantidade(Garrafas): {vinho4[2]}')
        print(f'Preço: {vinho4[3]}')
        print(f'Valor total deste produto: R${total4}')
    elif consulta == 'Ricciadoro Sangiovese Tinto':
        print(f'Vinho: {vinho5[1]}')
        print(f'Origem: {vinho5[0]}')
        print(f'Quantidade(Garrafas): {vinho5[2]}')
        print(f'Preço: {vinho5[3]}')
        print(f'Valor total deste produto: R${total5}')
    else:
        print('Vinho não encontrado')
