meses_trabalhados = int(input("Digite os meses trabalhados : " ))

while meses_trabalhados > 0:
    salario = float(input("Digite um salario : " ))
    ferias_proporcionais = salario * (meses_trabalhados/12)
    print(f"Férias proporcionais de {ferias_proporcionais:.2f}")    