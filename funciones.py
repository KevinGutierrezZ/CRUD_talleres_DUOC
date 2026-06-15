#Ejercicio: Sistema CRUD de Talleres Académicos
#Funciones
#Registrar taller
def registrar_taller(talleres):
    print("\n--- Agregar taller ---")
    try:
        codigo_taller = int(input("Por favor, ingrese el codigo del taller: "))
    except ValueError:
        print ("El codigo debe ser numerico.")
        return
    
#Validando que el codigo no se repita
    for taller in talleres:
        if taller["codigo"] == codigo_taller:
            print("Ya existe un taller con ese codigo.")
            return
        
#Nombre de docente y del taller        
    nombre              = input("Ingrese el nombre del taller: ")
    docente_responsable = input("Ingrese el nombre del docente responsable: ")
    if nombre == "" or docente_responsable == "":
        print("El nombre y el nombre del docente responsable no pueden quedar vacíos.")
        return
    
#Cupo maximo
    try:
        cupo = int(input("Ingrese el cupo maximo del taller: "))
    except ValueError:
        print ("El cupo debe ser un valor numerico.")

    if cupo <= 0:
        print ("El cupo debe ser mayor a 0.")
        return
    
    taller = {
        "codigo": codigo_taller,
        "nombre": nombre,
        "nombre docente": docente_responsable,
        "cupo": cupo
    }

    talleres.append(taller)
    print ("Taller agregado correctamente.")

#Listar talleres
def listar_talleres(talleres):
    print("\n--- Lista de talleres ---")

    if len(talleres) == 0:
        print("No hay talleres registrados.")
        return
    
    for taller in talleres:
        print (f"Codigo: {taller['codigo']}")
        print (f"Nombre: {taller['nombre']}")
        print (f"Nombre docente: {taller['nombre docente']}")
        print (f"Cupo: {taller['cupo']}")
        print("----------------------------")

#Buscar taller
def buscar_taller(talleres):
    print("\n--- Buscar taller ---")

    try:
        codigo_buscar = int(input("Ingrese el codigo del taller: "))
    except ValueError:
        print ("¡El codigo debe ser numerico!")
        return
    
    for taller in talleres:
        if taller["codigo"] == codigo_buscar:
            print ("¡Taller encontrado!")
            print (f"Nombre: {taller['nombre']}")
            print (f"Nombre docente: {taller['nombre docente']}")
            print (f"Cupo: {taller['cupo']}")
            print("----------------------------")
            return
        
    print ("¡No se encontro un taller asociado a ese codigo!")

#Actualizar taller
def actualizar_taller(talleres):
    print("\n--- Actualizar taller ---")

    try:
        codigo_buscar = int(input("Ingrese el codigo del taller a actualizar: "))
    except ValueError:
        print ("¡El codigo debe ser numerico!")
        return
    
    for taller in talleres:
        if taller["codigo"] == codigo_buscar:
            nuevo_nombre = input("Ingrese el nuevo nombre: ").strip
            nuevo_docente = input("Ingrese el nuevo nombre del docente: ").strip

            if nuevo_nombre == "" or nuevo_docente == "":
                print ("¡Los datos no pueden quedar vacios!")
                return
            
            try:
                nuevo_cupo = int(input("Ingrese el nuevo cupo: "))
            except ValueError:
                print ("¡El nuevo cupo debe ser numerico!")
                return
            
            if nuevo_cupo <= 0:
                print ("¡El cupo debe ser mayor a 0!")
                return
            
            taller["nombre"] = nuevo_nombre
            taller["nombre docente"] = nuevo_docente
            taller["cupo"] = nuevo_cupo
            print("¡Taller actualizado correctamente!")
            print("----------------------------")
            return
        
    print("¡No se encontro un taller con ese codigo!")

#Eliminar taller
def eliminar_taller(talleres):
    print("\n--- Eliminar taller ---")

    try:
        codigo_buscar = int(input("Ingrese el codigo del taller a eliminar: "))
    except ValueError:
        print("El codigo debe ser numérico.")
        return
    
    for taller in talleres:
        if taller["codigo"] == codigo_buscar:
            talleres.remove(taller)
            print ("Taller eliminado correctamente.")
            return
        
    print("¡No se encontro un taller asociado a ese codigo!")
    