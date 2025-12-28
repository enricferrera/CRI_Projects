#Pràctica1 partA
#Membres: Eduard José García Mendeleac, Adrià Fernàndez Ortiz, Enric Ferrera González

def read_dic(path_dic):
    with open(path_dic, 'r') as f:
        return [word.strip() for word in f.readlines()]

def read_CW(path_CW):
    with open(path_CW, 'r') as f:
        return [line.strip().split('\t') for line in f.readlines()]

def find_first_position(crossword):
    posiciones = []

    # Horizontal
    for i in range(len(crossword)):
        for j in range(len(crossword[i])):
            if crossword[i][j] == '0':
                # Comenzar a buscar una palabra
                if j == 0 or crossword[i][j - 1] == '#':
                    # Buscar el fin de la palabra
                    longitud = 0
                    while j + longitud < len(crossword[i]) and crossword[i][j + longitud] == '0':
                        longitud += 1
                    if longitud > 1:  # Al menos 2 letras para formar una palabra
                        posiciones.append((i, j, longitud, 'horizontal'))

    # Vertical
    for j in range(len(crossword[0])):
        for i in range(len(crossword)):
            if crossword[i][j] == '0':
                # Comenzar a buscar una palabra
                if i == 0 or crossword[i - 1][j] == '#':
                    # Buscar el fin de la palabra
                    longitud = 0
                    while i + longitud < len(crossword) and crossword[i + longitud][j] == '0':
                        longitud += 1
                    if longitud > 1:  # Al menos 2 letras para formar una palabra
                        posiciones.append((i, j, longitud, 'vertical'))

    return posiciones

def puede_colocar_palabra(crossword, palabra, posicion):
    x, y, longitud, direccion = posicion
    if len(palabra) != longitud:
        return False

    if direccion == 'horizontal':
        for j in range(longitud):
            if crossword[x][y + j] != '0' and crossword[x][y + j] != palabra[j]:
                return False
    elif direccion == 'vertical':
        for i in range(longitud):
            if crossword[x + i][y] != '0' and crossword[x + i][y] != palabra[i]:
                return False

    return True

def colocar_palabra(crossword, palabra, posicion, tableroAux):
    x, y, longitud, direccion = posicion
    if direccion == 'horizontal':
        for j in range(longitud):
            crossword[x][y + j] = palabra[j]
            tableroAux[x][y + j] += 1
    elif direccion == 'vertical':
        for i in range(longitud):
            crossword[x + i][y] = palabra[i]
            tableroAux[x + i][y] += 1

def quitar_palabra(crossword, posicion, tableroAux):
    x, y, longitud, direccion = posicion
    if direccion == 'horizontal':
        for j in range(longitud):
            if tableroAux[x][y + j] == 1:
                crossword[x][y + j] = '0'
                tableroAux[x][y + j] -= 1
            else:
                tableroAux[x][y + j] -= 1
    elif direccion == 'vertical':
        for i in range(longitud):
            if tableroAux[x + i][y] == 1:
                crossword[x + i][y] = '0'
                tableroAux[x + i][y] -= 1
            else:
                tableroAux[x + i][y] -= 1

def backtracking(crossword, vocabulario, posiciones,palabras_usadas, tableroAux):
    if not posiciones:
        return True

    posicion = posiciones[0]

    # Intentamos colocar cada palabra en la posición actual
    for palabra in vocabulario:
        # Verificamos si la palabra no ha sido utilizada y si puede ser colocada
        if palabra not in palabras_usadas and puede_colocar_palabra(crossword, palabra, posicion):
            # Colocamos la palabra en el crucigrama
            colocar_palabra(crossword, palabra, posicion, tableroAux)
            palabras_usadas.add(palabra)  # Marcamos la palabra como usada

            # Recursivamente intentamos con las siguientes posiciones
            if backtracking(crossword, vocabulario, posiciones[1:], palabras_usadas, tableroAux):
                return True

            # Si no funcionó, retrocedemos: quitamos la palabra y seguimos buscando
            quitar_palabra(crossword, posicion, tableroAux)
            palabras_usadas.remove(palabra)

    # Si no se pudo colocar ninguna palabra válida en esta posición, retrocedemos
    return False

if __name__ == "__main__":
    diccionario=read_dic('data/diccionari_CB_v3.txt')
    crossword=read_CW('data/crossword_CB_v3.txt')
    posiciones=find_first_position(crossword)
    tableroAux = [[int(elem) if elem == "0" else elem for elem in fila] for fila in crossword]

    palabras_usadas = set()

    if backtracking(crossword, diccionario, posiciones, palabras_usadas, tableroAux):
        for fila in crossword:
            print(''.join(fila))
    else:
        print("No se pudo completar el crucigrama.")


