import sys, math

while True:
    try:
        n = int(input("Digite um número inteiro n (2 <= n <= 10^6)"))
        if n < 2 or n > 10**6:
            sys.exit("ERROR: O número n deve ser um inteiro entre 2 e 10^6.")

        primo = [True] * (n + 1)
        primo[0] = False
        primo[1] = False

        for p in range(2, int(math.sqrt(n)) + 1):
            if primo[p]:
                for multiplo in range(p * p, n + 1, p):
                    primo[multiplo] = False

        primosEnc = []
        for i in range(2, n + 1):
            if primo[i]:
                primosEnc.append(i)
        
        print(f"\nNúmeros primos menores ou iguais a {n}:")
        Strprimos = [str(p) for p in primosEnc]
        print(", ".join(Strprimos))
        print("-" * 30)

    except ValueError as erro:
        sys.exit(f"ERROR: Erro de valor: {erro}. Tente novamente.")
    except Exception as e:
        sys.exit({e})