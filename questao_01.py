with open("../arquivos/dados_alunos.txt","r") as file:
    linha = file.readline()
    notas = []
    nomes = []

    while(linha):
        linha = file.readline()

        if(linha == ''):
            break

        else:
            padronizando_linha = linha.split('#')
            notas.append(padronizando_linha[2])
            nomes.append(padronizando_linha[0])
    
    
    notas = [float(i) for i in notas]
    
    print('Média da Turma: ', sum(notas)/float(len(notas)))
    print('Maior nota: ', max(notas), f'({nomes[notas.index(max(notas))]})')
    print('Menor nota: ', min(notas), f'({nomes[notas.index(min(notas))]})')

