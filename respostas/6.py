import os, sys


strDir = os.path.dirname(__file__)

try:
    arqEntrada = open(f'{strDir}\\alunos_ifrn.csv', 'r', encoding='utf-8')
except FileNotFoundError:
    sys.exit('\nERROR: Arquivo não existe...')
except Exception as erro:
    sys.exit(f'\nERROR: {erro}...')

linhas = arqEntrada.readlines()
arqEntrada.close()

cabecalho = linhas[0].strip().split(';')
dados = linhas[1:]

try:
    idxCampus = cabecalho.index('campus')
    idxCurso = cabecalho.index('curso')
    idxAno = cabecalho.index('ano_ingresso') if 'ano_ingresso' in cabecalho else -1
except ValueError as erro:
    sys.exit(f"ERRO: Coluna essencial não encontrada no cabeçalho do CSV: {erro}. Cabeçalho encontrado: {cabecalho}")

alunos = []
for linha in dados:
    partes = linha.strip().split(';')
    if len(partes) > max(idxCampus, idxCurso, idxAno if idxAno != -1 else 0):
        alunos.append(partes)

totalAlunos = len(alunos)
print(f"Total de alunos lidos: {totalAlunos}")
print("-" * 30)

contagemCampus = {}
for aluno in alunos:
    campus = aluno[idxCampus].strip()
    contagemCampus[campus] = contagemCampus.get(campus, 0) + 1

listaCampus = []
for campus, quantidade in contagemCampus.items():
    percentual = (quantidade / totalAlunos) * 100 if totalAlunos > 0 else 0
    listaCampus.append([campus, quantidade, f"{percentual:.2f}%"])

listaCampusOrdenada = sorted(listaCampus, key=lambda x: x[1], reverse=True)

try:
    arqSaida = open(os.path.join(strDir, "ALUNOS_IFRN_CAMPUS.CSV"), mode='w', encoding='utf-8')
    arqSaida.write("SIGLA_CAMPUS;QUANTIDADE_ALUNOS;PERCENTUAL\n")
    for item in listaCampusOrdenada:
        arqSaida.write(";".join(map(str, item)) + "\n")
    arqSaida.close()
    print("Dados por campus salvos em 'ALUNOS_IFRN_CAMPUS.CSV'")
except IOError as erro:
    sys.exit(f"ERRO: Erro ao salvar o arquivo 'ALUNOS_IFRN_CAMPUS.CSV': {erro}")
print("-" * 30)

if idxAno != -1:
    contagemAno = {}
    for aluno in alunos:
        ano = aluno[idxAno].strip()
        contagemAno[ano] = contagemAno.get(ano, 0) + 1

    listaAno = []
    for ano, quantidade in contagemAno.items():
        listaAno.append([ano, quantidade])

    listaAnoOrdenada = sorted(listaAno, key=lambda x: x[1], reverse=True)

    try:
        arqSaida = open(os.path.join(strDir, "ALUNOS_IFRN_ANO.CSV"), mode='w', encoding='utf-8')
        arqSaida.write("ANO_INGRESSO;QUANTIDADE_ALUNOS\n")
        for item in listaAnoOrdenada:
            arqSaida.write(";".join(map(str, item)) + "\n")
        arqSaida.close()
        print("Dados por ano de ingresso salvos em 'ALUNOS_IFRN_ANO.CSV'")
    except IOError as erro:
        sys.exit(f"ERRO: Erro ao salvar o arquivo 'ALUNOS_IFRN_ANO.CSV': {erro}")
    print("-" * 30)
else:
    print("Análise por Ano de Ingresso Ignorada (coluna não encontrada)")
    print("-" * 30)

campiDisponiveis = sorted(list(contagemCampus.keys()))
print("Campi disponíveis:")
for i, campus in enumerate(campiDisponiveis):
    print(f"{i+1}. {campus}")

campusEscolhido = None
while campusEscolhido not in campiDisponiveis:
    escolha = input(f"Escolha um campus pelo número (1-{len(campiDisponiveis)}) ou pela sigla: ").strip()
    if escolha.isdigit() and 1 <= int(escolha) <= len(campiDisponiveis):
        campusEscolhido = campiDisponiveis[int(escolha) - 1]
    elif escolha.upper() in campiDisponiveis:
        campusEscolhido = escolha.upper()
    else:
        print("Escolha inválida. Por favor, digite o número ou a sigla de um campus válido.")

print(f"Você escolheu o campus: {campusEscolhido}")

contagemCursoCampus = {}
for aluno in alunos:
    if aluno[idxCampus].strip() == campusEscolhido:
        curso = aluno[idxCurso].strip()
        contagemCursoCampus[curso] = contagemCursoCampus.get(curso, 0) + 1

listaCursoCampus = []
for curso, quantidade in contagemCursoCampus.items():
    listaCursoCampus.append([curso, quantidade])

listaCursoCampusOrdenada = sorted(listaCursoCampus, key=lambda x: x[1], reverse=True)

try:
    nomeArquivoCursoCampus = f"ALUNOS_IFRNCE_CURSO.CSV"
    arqSaida = open(os.path.join(strDir, nomeArquivoCursoCampus), mode='w', encoding='utf-8')
    arqSaida.write("NOME_CURSO;QUANTIDADE_ALUNOS\n")
    for item in listaCursoCampusOrdenada:
        arqSaida.write(";".join(map(str, item)) + "\n")
    arqSaida.close()
    print(f"Dados de cursos para '{campusEscolhido}' salvos em '{nomeArquivoCursoCampus}'")
except IOError as erro:
    sys.exit(f"ERRO: Erro ao salvar o arquivo '{nomeArquivoCursoCampus}': {erro}")
print("-" * 30)