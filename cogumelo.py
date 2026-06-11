valores = {
    "cap-shape": {"b": 0, "c": 1, "x": 2, "f": 3, "k": 4, "s": 5},
    "cap-surface": {"f": 0, "g": 1, "y": 2, "s": 3},
    "cap-color": {"n": 0, "b": 1, "c": 2, "g": 3, "r": 4, "p": 5, "u": 6, "e": 7, "w": 8, "y": 9},
    "bruises": {"t": 0, "f": 1},
    "odor": {"a": 0, "l": 1, "c": 2, "y": 3, "f": 4, "m": 5, "n": 6, "p": 7, "s": 8},
    "gill-attachment": {"a": 0, "d": 1, "f": 2, "n": 3},
    "gill-spacing": {"c": 0, "w": 1, "d": 2},
    "gill-size": {"b": 0, "n": 1},
    "gill-color": {"k": 0, "n": 1, "b": 2, "h": 3, "g": 4, "r": 5, "o": 6, "p": 7, "u": 8, "e": 9, "w": 10, "y": 11},
    "stalk-shape": {"e": 0, "t": 1},
    "stalk-root": {"b": 0, "c": 1, "u": 2, "e": 3, "z": 4, "r": 5, "?": 6},
    "stalk-surface-above-ring": {"f": 0, "y": 1, "k": 2, "s": 3},
    "stalk-surface-below-ring": {"f": 0, "y": 1, "k": 2, "s": 3},
    "stalk-color-above-ring": {"n": 0, "b": 1, "c": 2, "g": 3, "o": 4, "p": 5, "e": 6, "w": 7, "y": 8},
    "stalk-color-below-ring": {"n": 0, "b": 1, "c": 2, "g": 3, "o": 4, "p": 5, "e": 6, "w": 7, "y": 8},
    "veil-type": {"p": 0, "u": 1},
    "veil-color": {"n": 0, "o": 1, "w": 2, "y": 3},
    "ring-number": {"n": 0, "o": 1, "t": 2},
    "ring-type": {"c": 0, "e": 1, "f": 2, "l": 3, "n": 4, "p": 5, "s": 6, "z": 7},
    "spore-print-color": {"k": 0, "n": 1, "b": 2, "h": 3, "r": 4, "o": 5, "u": 6, "w": 7, "y": 8},
    "population": {"a": 0, "c": 1, "n": 2, "s": 3, "v": 4, "y": 5},
    "habitat": {"g": 0, "l": 1, "m": 2, "p": 3, "u": 4, "w": 5, "d": 6}
}

#pegando os valores de k, ntrain e ntest
k = int(input())
ntrain,ntest = map(int, input().split())

#declarando variaveis
linha = []
media = []
med = 0
atributo = list(valores.keys())
i = 0
somaquad = 0
dp = []

#fazendo listas dentro de uma lista de cada linha
for linhas in range(ntrain):
    cog = input().split()
    linha.append(cog)

#calculando media
for colunas in range(22):
    for linhas in range(ntrain):
        elem = linha[linhas][colunas]
        med += valores[atributo[i]][elem]
    med = med/ntrain
    media.append(med)
    med = 0
    i += 1
#calculando o desvio padrao
i = 0
for colunas in range(22):
    for linhas in range(ntrain):
        elem = linha[linhas][colunas]
        somaquad += (valores[atributo[i]][elem] - media[colunas])**2
    i += 1
    somaquad = (somaquad/ntrain)**(1/2)
    dp.append(somaquad)
    somaquad = 0
#calculando os valores normalizados subtraindo a media e dividindo pelo dp
i = 0
aux = []
normalizadostrain = []

for linhas in range(ntrain):
    for colunas in range(22):
        elem = linha[linhas][colunas]
        x = valores[atributo[i]][elem]
        if dp[colunas] != 0:
            x = (x - media[colunas])/(dp[colunas])
        else:
            x = 0
        aux.append(x)
        i += 1
    i = 0
    normalizadostrain.append(aux)
    aux = []
#lendo o ytrain
ytrain = []
for linhas in range(ntrain):
    ytrain.append(input())

#lendo o ntest
linhatest = []
for linhas in range(ntest):
    cog = input().split()
    linhatest.append(cog)

#normalizando o ntest
i = 0
aux = []
normalizadostest = []

for linhas in range(ntest):
    for colunas in range(22):
        elem = linhatest[linhas][colunas]
        x = valores[atributo[i]][elem]
        if dp[colunas] != 0:
            x = (x - media[colunas])/(dp[colunas])
        else:
            x = 0
        aux.append(x)
        i += 1
    i = 0
    normalizadostest.append(aux)
    aux = []

#calculando a distancia dos vetores Xij do xtest para cada vetor de xtrain
distvet = []
distvetores = []
dist = 0
for linhas in range(ntest):
    for linhastrain in range(ntrain):
        for colunas in range(22):
            dist += (normalizadostest[linhas][colunas] - normalizadostrain[linhastrain][colunas])**2
        dist = dist**(1/2)
        distvet.append(dist)
        dist = 0
    distvetores.append(distvet)
    distvet = []

#calculando os k menores
ordemlist = []
kmenores = []
for vetortest in range(ntest):
    for vetortrain in range(ntrain):
        ordemlist.append((distvetores[vetortest][vetortrain], vetortrain))
    ordemlist.sort()
    kmenores.append(ordemlist[:k])
    ordemlist = []
#calculando a maioria
poison = 0
eat = 0
for linhas in range(ntest):
    for dados in range(k):
        casa = kmenores[linhas][dados][1]
        if ytrain[casa] == 'p':
            poison += 1
        else:
            eat += 1
    if poison > eat:
        print('p')
    else:
        print('e')
    poison = 0
    eat = 0