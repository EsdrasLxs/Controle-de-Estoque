vinho1 = "Portugal", "Bico Amarelo Branco", 51, 79.90
vinho2 = "Chile", "El Raco Carmenere", 35, 39.90
vinho3 = "Chile", "El Raco Chardonnay", 23, 39.90
vinho4 = "Argentina", "Malma Patagonico Blend Tinto", 12, 89.90
vinho5 = "Italia", "Ricciadoro Sangiovese Tinto", 6, 49.90
c = 1
while True:
        consulta = str(input('Qual o nome do vinho? [0] Sair [1] Lista de Vinhos')).title().strip()
        print(f'Vinho: {vinho{c}[1]}')
        print(f'Origem: {vinho{c}[0]}')
        print(f'Quantidade(Garrafas): {vinho{c}[2]}')
        print(f'Preço: {vinho{c}[3]}')
