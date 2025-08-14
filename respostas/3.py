import sys, random, math 


while True:
    try:
        n = int(input("Digite a dimensão da lista (n, um número inteiro positivo): "))
        if n <= 0:
             sys.exit("ERROR: A dimensão n deve ser um número inteiro positivo.")
        
        listAleatoria = [random.randint(0, 99) for _ in range(n)]
        print(f"\nLista gerada ({n} elementos): {listAleatoria}")
        print("-" * 30)
        SomaElmnt = sum(listAleatoria)
        media = SomaElmnt / n
        print(f"Média: {media:.2f}")
        listOrdenada = sorted(listAleatoria)
        
        if n % 2 == 1:
            mediana = listOrdenada[n // 2]
        else:
            meio1 = listOrdenada[n // 2 - 1]
            meio2 = listOrdenada[n // 2]
            mediana = (meio1 + meio2) / 2
        print(f"Mediana: {mediana:.2f}")

        # Fórmula: sum((xi - media)^2) / N
        somaDiferencas = sum([(x - media)**2 for x in listAleatoria])
        varPopulacional = somaDiferencas / n
        print(f"Variância Populacional: {varPopulacional:.2f}")


        desPadraoPopulacional = math.sqrt(varPopulacional)
        print(f"Desvio-Padrão Populacional: {desPadraoPopulacional:.2f}")
        
        print("-" * 30)
    except ValueError as erro:
        sys.exit(f"ERROR: Erro de valor: {erro}. Tente novamente.")
    except Exception as e:
        sys.exit({e})

