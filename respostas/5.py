import os, sys

gabarito_file = "gabarito.txt"
provas_file = "provas.csv"
resultado_file = "resultado.csv"

strDir = os.path.dirname(__file__)
try:
    arqEntrada = open(f'{strDir}\\gabarito.txt', 'r', encoding='utf-8')
except FileNotFoundError:
    sys.exit('\nERROR: Arquivo gabarito.txt não existe...')
except Exception as erro:
    sys.exit(f'\nERROR: {erro}...')

gabarito_linha = arqEntrada.readline().strip()
gabarito = gabarito_linha.split(';')
arqEntrada.close()

print(f"Gabarito lido: {gabarito}")

try:
    arqProvas = open(f'{strDir}\\provas.csv', 'r', encoding='utf-8')
except FileNotFoundError:
    sys.exit('\nERROR: Arquivo provas.csv não existe...')
except Exception as erro:
    sys.exit(f'\nERROR: {erro}...')

dados_alunos = []
arqProvas = open(f'{strDir}\\provas.csv', 'r', encoding='utf-8')
for linha in arqProvas:
    partes = linha.strip().split(';')
    if len(partes) > 0:  # Garante que a linha não está vazia
        dados_alunos.append(partes)
arqProvas.close()

print(f"Dados dos alunos lidos (antes da pontuação): {dados_alunos}")
for aluno_data in dados_alunos:
    if len(aluno_data) > 1:  # Garante que há nome e pelo menos uma resposta
        nome_aluno = aluno_data[0]
        respostas_aluno = aluno_data[1:]
        acertos = 0
        for i in range(min(len(gabarito), len(respostas_aluno))):
            if respostas_aluno[i] == gabarito[i]:
                acertos += 1
        aluno_data.append(acertos)
    else:
        aluno_data.append(0) 
print(f"Dados dos alunos com pontuação: {dados_alunos}")

dados_alunos_ordenados = sorted(dados_alunos, key=lambda x: x[-1], reverse=True)
print(f"Dados dos alunos ordenados: {dados_alunos_ordenados}")
try:
    arqResultados = open(resultado_file, 'w', encoding='utf-8')
    for aluno_data in dados_alunos_ordenados:
        arqResultados.write(";".join(map(str, aluno_data)) + "\n")
    arqResultados.close()
    print(f"\nResultados salvos com sucesso em '{resultado_file}'")
except IOError as e:
    sys.exit(f"Erro ao salvar o arquivo '{resultado_file}': {e}")