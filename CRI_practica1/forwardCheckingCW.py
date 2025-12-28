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


# Función para encontrar las listas de coordenadas de todas las palabras
def encontrar_huecos_variables(posiciones):
    # Generamos puntos
    listas_huecos = []

    # Recorremos la lista de posiciones
    for i in range(len(posiciones)):
        # Inicializamos una lista vacía para los huecos de cada palabra
        huecos = []

        # Si la palabra es horizontal
        if posiciones[i][3] == "horizontal":
            fila, columna, longitud = posiciones[i][0], posiciones[i][1], posiciones[i][2]
            # Añadimos los puntos correspondientes
            while longitud > 0:
                huecos.append((fila, columna))
                columna += 1  # Nos movemos hacia la derecha
                longitud -= 1  # Reducimos la longitud restante

        # Si la palabra es vertical
        elif posiciones[i][3] == "vertical":
            fila, columna, longitud = posiciones[i][0], posiciones[i][1], posiciones[i][2]
            # Añadimos los puntos correspondientes
            while longitud > 0:
                huecos.append((fila, columna))
                fila += 1  # Nos movemos hacia abajo
                longitud -= 1  # Reducimos la longitud restante

        # Añadimos la lista de huecos para esta palabra a la lista general
        listas_huecos.append(huecos)

    return listas_huecos

# Función para encontrar la cantidad de cruces que tiene cada variable y con que posiciones cruza
def cantidad_cruces_variables(lista_huecos):
    cruces_variables = []
    for i, hueco_actual in enumerate(lista_huecos):
        sublista = []
        contador = 0;
        for j, hueco in enumerate(lista_huecos):
            if i != j:
                for posicion_hueco_actual in hueco_actual:
                    if posicion_hueco_actual in hueco:
                        contador += 1
                        sublista.append(j)
                        break
        cruces_variables.append((contador, sublista))

    return cruces_variables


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

def actualizar_dominios(crossword, posiciones, diccionario, dominios, orientacion, palabras_usadas):
    nuevos_dominios = dominios.copy()

    for var in posiciones:
        _, _, longitud, orienta = var
        if orienta != orientacion:
            posibles_palabras = diccionario[longitud]
            nuevos_dominios[var] = [p for p in posibles_palabras if puede_colocar_palabra(crossword, p, var) and p not in palabras_usadas]
            if not nuevos_dominios[var]:
                return False  # Si algún dominio queda vacío, la asignación no es válida.

    return nuevos_dominios

def forward_checking(crossword, posiciones, diccionario, dominios, tableroAux, palabras_usadas):
    if not posiciones:
        return True

    var = min(posiciones, key=lambda var: len(dominios[var]))
    posibles_palabras = dominios[var]

    for palabra in posibles_palabras:
        if puede_colocar_palabra(crossword, palabra, var):
            colocar_palabra(crossword, palabra, var, tableroAux)
            palabras_usadas.append(palabra)
            nuevos_dominios = actualizar_dominios(crossword, posiciones, diccionario, dominios, var[3], palabras_usadas)

            if nuevos_dominios is not False:
                nuevas_posiciones = [v for v in posiciones if v != var]
                if forward_checking(crossword, nuevas_posiciones, diccionario, nuevos_dominios, tableroAux, palabras_usadas):
                    return True

            quitar_palabra(crossword, var, tableroAux)
            palabras_usadas.remove(palabra)

    return False

if __name__ == "__main__":
    diccionario = read_dic('data/diccionari_A.txt')
    crossword = read_CW('data/crossword_A.txt')

    diccionario_por_longitud = {}
    for palabra in diccionario:
        if len(palabra) in diccionario_por_longitud:
            diccionario_por_longitud[len(palabra)].append(palabra)
        else:
            diccionario_por_longitud[len(palabra)] = [palabra]

    posiciones = find_first_position(crossword)
    tableroAux = [[int(elem) if elem == "0" else elem for elem in fila] for fila in crossword]

    dominios = {var: diccionario_por_longitud[var[2]] for var in posiciones}
    palabras_usadas = []

    if forward_checking(crossword, posiciones, diccionario_por_longitud, dominios, tableroAux, palabras_usadas):
        for fila in crossword:
            print(''.join(fila))
    else:
        print("No se pudo completar el crucigrama.")
