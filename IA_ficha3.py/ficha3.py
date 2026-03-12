import random

'''
                        IA, Tópicos de Python – EI@ESTGD.IPPortalegre
                        Ficha 3

                        Nome : Hugo Reisinho
                        n 14799

'''
''' Func. Auxiliares '''


def ler_ficheiro(path):
    linhas_validas = []
    with open(path, "r", encoding="utf-8") as f:
        for _ in range(6):  # Ignora 6 linhas
            next(f, None)

        for linha in f:
            linhas_validas.append(linha.rstrip())

    return linhas_validas


''' 1. Pretende-se representar informação de uma cidade, a sua identificação/nome e a sua posição
                        (X,Y), usando um tuplo contendo esses três elementos, e.g., (id, X, Y). Este tuplo é denominada
                        iCidade (Informação de Cidade). Construa funções para o manipular. '''

conteudo = ler_ficheiro('berlin52.tsp')
#print(conteudo)


number_of_cities = len(conteudo)
count = 1
lista_valida = []

for _ in conteudo:
    idx = _.strip()

    if idx == "" or idx.upper() == 'EOF':
        continue

    if not idx.split()[0].isdigit():
        continue

    lista_valida.append(idx)

#print(lista_valida)
iCidade = tuple(lista_valida)      # Convert to tuple
print("i: ",iCidade)



''' 2. Construa a função distIC que calcula a distância entre 2 iCidades. '''
def distIC(iCidade, iCid_X, iCid_Y):
    c1 = iCidade[iCid_X]
    c2 = iCidade[iCid_Y]

    _, x1, y1 = c1.split()
    _, x2, y2 = c2.split()

    # converter para float
    x1, y1 = float(x1), float(y1)
    x2, y2 = float(x2), float(y2)
    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)


''' 3. Construa uma função que recebe um número n e retorna uma lista de n iCidades, onde a
identificação é um número sequencial, começando a 1, e as posições são random.'''

def geraICidade(n):
    lista = []
    for i in range(1, n + 1):
        x = random.uniform(0, 1600)
        y = random.uniform(0, 1600)
        xf, yf = round(x, 2), round(y, 2)
        lista.append(f"{i} {xf} {yf}")
    return lista

''' 4. Construa a função distCircularIC que recebe uma lista de iCidades e calcula a distância circular. A
distância circular é a soma das distâncias entre a 1ª e a 2ª, a 2º e a 3ª, a 3ª e a 4ª, até à última, e
somando ainda a distância entre a última e a primeira cidade.'''
def distCircularIC(iCidade):
    total = 0

    return total

''' 5. Construa a função trocaIC que recebe uma lista de iCidades e duas posições, e retorna uma nova
lista com as iCidades dessas posições trocados. '''
def trocaIC(iCidade, pos1, pos2):

    nova = iCidade.copy()

    nova[pos1], nova[pos2] = nova[pos2], nova[pos1]  # trocar os elementos

    return nova




 #### -----------------------------------------------------------------------------------------------------------------
#2
print("2:", distIC(iCidade, 0, 1))

#3
num_cidade = len (lista_valida )     # Number of cities
cidades = geraICidade(num_cidade)
for _ in cidades:
    print(_)

#4

#5
nova = trocaIC(cidade, 1, 3)
print("5: ", nova)
