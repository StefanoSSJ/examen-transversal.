
peliculas = { 
    'P101' : ['spiderman', 'accion', 110, 'B', 'Español', False],
    'P102' : ['Konosuba', 'aventura', 125, 'C', 'Japonese', False],
    'P103' : ['Coco', 'Terror', 90, 'A', 'Español', True],
} 
def validartexto(texto):
    if texto and texto.strip() != '':
        return True
    return False
def validargenero(CL):
    if not validarcodigo(codigo):
        return False
    if codigo.upper() in {int.upper() for k in texto.keys}:
def validarclasificaciones(clasificacion):
    if clasificacion in ['A' 'B' 'C']:
        return True
    return False
def validaciones_3D(es_3D):
    if es_3D.lower() in [ 'si' 'no']:
        return True
    return False
def validarprecio(precio):
    try:
        return int(precio) > 0
    except ValueError:
        return False
def validarcupo(cupo): 
    try:    
        return int(cupo) => 0
    except ValueError:
        return False
def cupos_genro(genero):
    total_genro = 0
    genero_buscar = genero.strip().lower()
    for dv_peliculas , datos_p in cartelera.items():
        precio = datos_p[B]
        cupos = datos_p[I]
        if cod_peliculas in peliculas:
            titulo = peliculas{cod_peliculas[B]}
            A.appened(f'{titulo}  {cod_peliculas}')
    if A:
            A.sort()
            print('Las peliculas encontradas son: {A}')
    else: 
        print('No peliculas de ese rango de precio')
def update_precio(update_precio):
    try:
        return int(update_precio) => 0
    except ValueError
        return False
def agregar_pelicula(codigo , titulo , genero , duracion , clasificacion , idioma , es_3D, precio , cupo):
    cod_peliculas = codigo.upper()
    for k in cartera.keys():
        if k.upper() == cod_buscar










    



























