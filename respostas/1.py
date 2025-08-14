import random, sys
try:
    numSUB = int(input("Digite a quantidade de sub-listas (linhas): "))
    if numSUB <= 0:
        print("A quantidade de sub-listas deve ser um número inteiro positivo.")
    else:
        elementoSUB = int(input("Digite a quantidade de elementos em cada sub-lista (colunas): "))
        if elementoSUB <= 0:
            print("A quantidade de elementos por sub-lista deve ser um número inteiro positivo.")
        else:
            lista = [
                [random.randint(1, 100) for _ in range(elementoSUB)]
                for _ in range(numSUB)
            ]
            print("\n--- Lista Principal Gerada ---")
            for i in lista:
                print(i)
            list_Col = [[0 for _ in range(numSUB)] for _ in range(elementoSUB)]
            for i in range(numSUB):
                for j in range(elementoSUB):
                    list_Col[j][i] = lista[i][j]
            print("\n--- Lista Transposta ---")
            for i in list_Col:
                print(i)
except ValueError:
    sys.exit("ERRO: Entrada inválida. Por favor, digite apenas números inteiros.")
except Exception as e:
    sys.exit(f"Ocorreu um erro inesperado: {e}")