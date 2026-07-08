juegos = {
    'G001': ['Eclipse Runner', 'PC', 'accion', 'T', True, 'NovaStudio'],
    'G002': ['Puzzle Atlas', 'Switch', 'puzzle', 'E', False, 'BrightWorks'],
    'G003': ['Sky Legends', 'PS5', 'aventura', 'T', True, 'OrionGames'],
    'G004': ['Racing Pulse', 'PC', 'carreras', 'E', True, 'VelocityLab'],
    'G005': ['Mystic Farm', 'Switch', 'simulacion', 'E', False, 'GreenSeed'],
    'G006': ['Shadow Tactics', 'Xbox', 'estrategia', 'M', False, 'IronGate'],
    
}

inventario = {
    'G001': [9990, 7],
    'G002': [19990, 0],
    'G003': [42990, 3],
    'G004': [14990, 5],
    'G005': [17990, 9],
    'G006': [39990, 2],
    
}

def mostrar(dic):

    for id , datos in dic.items():
        print(f"{id} , {datos}")
        print(f"precio: {inventario[id][0]}")
        print(f"stock : {inventario[id][1]}")

def pausa():
    input("presiona enter para continuar")


def validartitulos(titulo):
     if titulo.strip() == "":
         return True
     
     else:
         return False
     
def validarplataforma(plataforma):
    if plataforma.strip() == "":
        return True
    else:
        return False
    
def validargenero(genero):
    if genero.strip() == "":
        return True
    
    else:
        return False
    
def validarClass(clasif):
    clasif = clasif.strip().upper()

    if clasif not in ["E", "T","M"]:
        return True
    else:
        return False
    
def validarEditor(editor):
    if editor.strip() == "":
        return True
    
    else:
        return False
    
  
     

def validarprecio(precio):

    if precio <= 0:
        return True
    else:
        return False


def validarstock(stock):
        
         if stock < 0:
              return True
        
         else:
            return False
        

def validarcodigo(codigo):
    codigo = codigo.strip().upper()

    if codigo == "":
        return True
    elif codigo in juegos:
        return True
    else:
        return False


def stock_plataforma(plataforma):

    total = 0
    
    for id , datos in inventario.items():

        if datos[1].lower() == plataforma.lower():

            total += inventario[id][1]

    print(f"el total de stock disponible es: {total}")


def busqueda_precio(p_max , p_min):

    encontrados = []

    for id , datos in juegos.items():

        precio = inventario[id][0]

        if p_min <= precio <= p_max:

            encontrados.append(f"{datos[0]} {id}")

        if encontrados:

            encontrados.sort()
            print("los juegos encontrados son:")

            print(encontrados)

        else:
            print("no se encontraron juegos")


def actualizar_precio(codigo , nuevo_precio):
    
    codigo = codigo.strip().upper()

    if codigo in inventario:
        inventario[codigo][0] = nuevo_precio

        return True
    else:
        return False
    
def crearJuegos():

    codigo = input("ingrese codigo del juego: ")

    if validarcodigo(codigo):
        print("codigo incorrecto")
        return
    
    titulo = input("ingrese titulo: ")

    if validartitulos(titulo):
        print("titulo incorrecto")
        return
    
    genero = input("ingrese el genero: ")

    if validargenero(genero):
        print("genero incorrecto")
        return
    
    plataforma = input("ingrese la plataforma: ")

    if validarplataforma(plataforma):
        print("plataforma incorrecta")
        return
    
    clasif = input("ingrese la clasificacion: ")
    
    if  validarClass(clasif):
        print("clasificacion incorrecta")
        return
    
    multi = input("es multijugador (s/n):").strip().lower()

    if multi == "s":
        multiplayer = True
    else:
        multiplayer = False

    editor = input("ingrese el editor:")

    if validarEditor(editor):
        print("editor incorrecto")
        return
    
    try:
        precio = int(input("ingrese el precio: "))
    except ValueError as e:
        print("precio incorrecto", e)
        return
    if validarprecio(precio):
        print("precio incorrecto")
        return
    try:
        stock = int(input("ingrese el stock"))
    except ValueError as e:
        print("stock incorrecto", e)

    if validarstock(stock):
        print("stock incorrecto")
        return
    
    juegos[codigo] = [
        titulo,
        plataforma,
        genero,
        clasif,
        multiplayer,
        editor
    ]
    inventario[codigo] = [precio , stock]

    print("juego agregado correctamente")


def eliminar_juego(codigo):
    codigo = codigo.strip()

    if codigo in juegos:

        del juegos[codigo]
        del inventario[codigo]

        return True
    
    else:
        return False

def menu():
    print("=====MENU=====")
    print("1.- stock por plataforma")
    print("2.- Busqueda de juegos por rango de precio")
    print("3.- Actualizar precio de juego")
    print("4.- Agregar juego")
    print("5.- Eliminar juego")
    print("6.- Mostrar juegos")
    print("7.-  Salir")
    print("================")
 
def verificarop():
    try:
        op = int(input("ingrese su opcion"))
        return op
    
    except Exception as e:
        print("ingrese una opcion valida")


def MainMenu():

    while True:
        menu()
        op = verificarop()

        match op:

            case 1:
                plataforma = input("ingrese la plataforma")
                stock_plataforma(plataforma)
                pausa()
        
            case 2:
                try:
                    p_min = int(input("ingrese precio minimo"))
                    p_max = int(input("ingrese precio maximo"))
                    busqueda_precio(p_min , p_max)
                except ValueError as e:
                    print("ingrese numeros validos", e)
                pausa()


            case 3:
                mostrar(juegos)
                codigo = input("ingrese el codigo")
                try:
                    precio = int(input("ingrese el nuevo precio: "))
                    if validarprecio(precio):
                        print("precio incorrecto")
                    else:
                        if actualizar_precio(codigo , precio):
                            print("precio actualizado correctamente")
                except ValueError as e:
                    print("ingrese un valor valido", e)

                pausa()

            case 4:
                mostrar(juegos)
                crearJuegos()
                pausa()

            case 5:
                mostrar(juegos)
                codigo = input("ingrese el codigo: ")
                if eliminar_juego(codigo):
                    print("juego eLiminado correctamente")
                else:
                    print("codigo no encontrado")

            case 6:
                mostrar(juegos)
                pausa()

            case 7:
                print("programa terminado")
                break

            case _:
                print("error : opcion invalida")


MainMenu() 
    