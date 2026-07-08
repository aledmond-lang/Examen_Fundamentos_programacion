planes = {
    'F001': ['Plan Básico', 'mensual', 1, False, False, 'libre'],
    'F002': ['Plan Full', 'mensual', 1, True, True, 'libre'],
    'F003': ['Plan Estudiante', 'trimestral', 3, False, True, 'tarde'],
    'F004': ['Plan Senior', 'trimestral', 3, True, False, 'mañana'],
    'F005': ['Plan Anual Pro', 'anual', 12, True, True, 'libre'],
    'F006': ['Plan Nocturno', 'mensual', 1, False, True, 'noche'],
}


inscripciones = {
    'F001': [14990, 30],
    'F002': [22990, 10],
    'F003': [39990, 0],
    'F004': [35990, 6],
    'F005': [159990, 2],
    'F006': [18990, 15],
}


def leer_opcion():
    while True:
        try:
            print("========== MENÚ PRINCIPAL ==========")
            print("1. Cupos por tipo de plan")
            print("2. Búsqueda de planes por rango de precio")
            print("3. Actualizar precio de plan")
            print("4. Agregar plan")
            print("5. Eliminar plan")
            print("6. Salir")
            print("=====================================")

            opcion = int(input("Ingrese una opcion del menu: "))

            if opcion >= 1 and opcion <= 6:
                return opcion
            else:
                print("Debe seleccionar una opción válida (1-6)")
        
        except ValueError:
            print(">>> [ERROR] Ingresa un número entero positivo para continuar")

def cupos_tipo(tipo, diccionario_planes, diccionario_inscripciones): 
    cupos_acumulada = 0

    for codigo_planes, planes in diccionario_planes.items():

         if planes[1] == tipo:
             
             for codigo_inscripciones, inscripciones in diccionario_inscripciones.items():
                 
                 if codigo_planes == codigo_inscripciones:
                     
                     cupos_acumulada += inscripciones[1]

    print(f"El total de cupos disponibles es: {cupos_acumulada}")

def busqueda_precio(p_min, p_max,diccionario_planes, diccionario_inscripciones):

    lista_planes = []
    for codigo_inscripciones, inscripciones in diccionario_inscripciones.items():

        precio = inscripciones[0]

        if precio >= p_min and precio <= p_max and inscripciones[1] > 0:

            for codigo_planes, planes in diccionario_planes.items():
                if codigo_inscripciones == codigo_planes:

                    lista_planes.append(f"{planes[0]} -- {codigo_planes}")
    
    print(f"Los planes encontrados son: {lista_planes}")

def buscar_codigo(codigo_buscado,diccionario_inscripciones):

    for codigo_inscripciones in diccionario_inscripciones.keys():
        
        if codigo_buscado == codigo_inscripciones:
            return True
    return False

def actualizar_precio(codigo_buscado, nuevo_precio,diccionario_inscripciones):
     
    nuevo_precio
    if buscar_codigo(codigo_buscado,diccionario_inscripciones) == True:
        precio = codigo_buscado[0]
        nuevo_precio = precio

def validaccion_codigo(codigo, diccionario_planes):
    
    if codigo.strip() and codigo not in diccionario_planes:
        return True
    else:
        return False

def validacion_nombre(nombre):
    if nombre.strip():
        return True

def validacion_horario(horario):
    if horario.strip():
        return True

def validacion_tipo(tipo):
    if tipo == "mensual" or tipo == "trimestral" or tipo == "anual":
        return True
    else:
        return False

def validacion_duracion(duracion):

    if duracion > 0:
        return True
    else:
        return False

def validacion_piscina(acceso):
    if acceso == "s":
        return True
    else:
        return False
    
def validacion_clases(clases):
    if clases == "s":
        return True
    else:
        return False

def validacion_precio(precio):
    if precio > 0:
        return True
    else:
        return False

def validacion_cupos(cupos):
    if cupos > 0:
        return True
    else:
        return False
    
def agregar_plan(codigo, nombre, tipo, duracion, acceso_piscina, incluye_clases, horario, precio, cupos, diccionario_planes, diccionario_inscripciones):
    
    for codigo,plan in diccionario_planes.items():
        
         codigo = [codigo, nombre, tipo, duracion, acceso_piscina, incluye_clases, horario]

    nueva_inscripcion = [codigo]

def eliminar_plan(codigo,diccionario_planes,diccionario_inscripciones):

    if buscar_codigo (codigo) == True:

        del diccionario_planes[codigo]
        del diccionario_inscripciones[codigo]
        return True
    else:
        return False


while True:

    opcion_selecionada = leer_opcion()


    if opcion_selecionada == 1: 
        tipo_buscado = input("Ingrese el tipo de plan a buscar: ").strip().lower()

        cupos_tipo(tipo_buscado,planes,inscripciones)
    

    elif opcion_selecionada == 2: 
        
        while True:
            try:
                precio_minimo = int(input("Ingrese el precio minimo a buscar: "))

                precio_maximo = int(input("Ingrese el precio maximo a buscar: "))

                if precio_minimo >= 0 and precio_maximo >= 0:
                    busqueda_precio(precio_minimo,precio_maximo,planes,inscripciones)
                    break
                else:
                    print("Debe ingresar valores enteros")
            except ValueError: 
                print(">>> [ERROR] Ingrese número enteros positivos para continuar")

        
    elif opcion_selecionada == 3: 
        
        while True:
            try:
                codigo_actualizar = input("Ingrese el código del plan a actualizar: ").strip().upper()

                precio_actualizar = int(input("Ingrese el nuevo precio a agregar: "))

                actualizada = actualizar_precio(codigo_actualizar, precio_actualizar, inscripciones)

                if actualizada == True:
                    print("Precio actualizado")
                    break
                else:
                    print("El código no existe")
            except ValueError:
                print(">>>> [ERROR] Ingrese un número para continuar")


    elif opcion_selecionada == 4: 
        
        codigo_agregar = input("Ingrese el codigo del plan a agregar: ").strip().upper()
        codigo_validada = validacion_duracion(codigo_agregar,planes)

        nombre_agregar = input("Ingrese el nombre del plan a agregar: ")
        nombre_validada = validacion_nombre(nombre_agregar)

        tipo_agregar = input("Ingrese el tipo de plan a agregar: ")
        tipo_validada = validacion_tipo(tipo_agregar)

        duracion_agregar = int(input("Ingrese la duración del plan a agregar: "))
        duracion_validada = validacion_duracion(duracion_agregar)

        acceso_agregar = input("El usuario tiene acceso a la piscina? (s/n): ").strip().lower()
        acceso_validada = validacion_piscina(acceso_agregar)

        clases_agregar = input("Incluye clases?: ").strip().lower()
        clases_validada = validacion_clases

        horario_agregar = input("Ingrese el horario del plan a agregar: ")
        horario_validada = validacion_nombre(horario_agregar)

        precio_agregar = int(input("Ingrese el precio del plan a agregar: "))    
        precio_validada = validacion_precio(precio_agregar)

        cupos_agregar = int(input("Ingrese los cupos del plan a agregar"))
        cupos_validada = validacion_cupos(cupos_agregar)

        if codigo_validada and nombre_validada and tipo_validada and duracion_validada and acceso_validada and clases_validada and horario_validada and precio_validada and cupos_validada:
            print()
        else:
            print("Los datos no están validados")

    elif opcion_selecionada == 5: 
        codigo_eliminar = input("Ingrese el codigo del plan a eliminar: ").strip().upper()

        eliminado = eliminar_plan(codigo_eliminar,planes,inscripciones)

        if eliminado:
            print("Plan eliminado")
        else:
            print("El código no existe")

    elif opcion_selecionada == 6: 
        print("Programa finalizado.")
        break
    












