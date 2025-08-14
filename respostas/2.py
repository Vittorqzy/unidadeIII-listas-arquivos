import sys, random, math

while True:
    try:
        n = int(input("Digite a dimensão da lista (n, um número inteiro entre 7 e 60)"))
        if n < 7 or n > 60:
            sys.exit("ERROR: A dimensão n deve ser um número inteiro entre 7 e 60.")
  
        listNum = sorted(random.sample(range(1, 61), n))
        
        print(f"\nNúmeros escolhidos ({n} elementos, únicos e ordenados): {listNum}")
        print("-" * 30)

        ne = 6 
        combPoss = []
        
        if n >= ne:
            indices = list(range(ne))
            
            while True:
                combinacao = [listNum[indices[i]] for i in range(ne)]
                combPoss.append(combinacao)
                j = ne - 1
                while j >= 0 and indices[j] == n - ne + j:
                    j -= 1
                if j < 0:
                    break
                indices[j] += 1
                for i in range(j + 1, ne):
                    indices[i] = indices[i-1] + 1

        print(f"Total de combinações de 6 dezenas geradas: {len(combPoss)}")
        print("-" * 30)

        try:
            with open("NUMEROS_ESCOLHIDOS.TXT", "w") as f:
                
                f.write(" ".join(map(str, listNum)))
            print("Lista de números escolhidos salva em NUMEROS_ESCOLHIDOS.TXT")
        except IOError as e:
            print(f"Erro ao salvar NUMEROS_ESCOLHIDOS.TXT: {e}")

        try:
            with open("COMBINACOES.CSV", "w") as f:
                for comb in combPoss:
                  
                    f.write(";".join(map(str, comb)) + "\n")
            print("Lista de combinações salva em COMBINACOES.CSV")
        except IOError as e:
            print(f"Erro ao salvar COMBINACOES.CSV: {e}")
        
        print("-" * 30)

        total_combinacoes_mega_sena = math.comb(60, 6)

        probabilidade_sena = 1 / total_combinacoes_mega_sena
        print(f"Probabilidade de acertar a Sena (6 acertos): {probabilidade_sena:.10f}") 

        combinacoes_quina = math.comb(6, 5) * math.comb(54, 1)
        probabilidade_quina = combinacoes_quina / total_combinacoes_mega_sena
        print(f"Probabilidade de acertar a Quina (5 acertos): {probabilidade_quina:.10f}")

        combinacoes_quadra = math.comb(6, 4) * math.comb(54, 2)
        probabilidade_quadra = combinacoes_quadra / total_combinacoes_mega_sena
        print(f"Probabilidade de acertar a Quadra (4 acertos): {probabilidade_quadra:.10f}")
        
        print("-" * 30)

    except ValueError as erro:
        sys.exit(f"ERROR: Erro de valor: {erro}. Tente novamente.")
    except Exception as e:
        sys.exit({e})

