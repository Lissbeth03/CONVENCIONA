# PROYECTO: CONVENCIONA
# Integrante: [Dauris Lisbeth Rodríguez Jaimes]
# País: Colombia

class Municipio:

    def __init__(self, nombre, departamento):
        self.nombre = nombre
        self.departamento = departamento
        self.emprendimientos = []

    def agregar_emprendimiento(self, emprendimiento):
        self.emprendimientos.append(emprendimiento)
        print("Emprendimiento agregado correctamente.")

    def listar_emprendimientos(self):
        print("Emprendimientos de", self.nombre)

        for emprendimiento in self.emprendimientos:
            print(emprendimiento.nombre)


class Emprendimiento:

    def __init__(self, nombre, categoria, contacto):
        self.nombre = nombre
        self.categoria = categoria
        self.contacto = contacto
        self.experiencias = []

    def mostrar_informacion(self):
        print("Nombre:", self.nombre)
        print("Categoría:", self.categoria)
        print("Contacto:", self.contacto)

    def agregar_experiencia(self, experiencia):
        self.experiencias.append(experiencia)
 feature/mejorar-experiencias
        print("Experiencia agregada correctamente.")    


    def mostrar_experiencias(self):
    print("Experiencias de", self.nombre)

    for experiencia in self.experiencias:
        print("-", experiencia.nombre)   

        print("Experiencia agregada correctamente.")

    def mostrar_experiencias(self):
        print("Experiencias de", self.nombre + ":")
        for experiencia in self.experiencias:
            print("-", experiencia.nombre)
 main


class Experiencia:

    def __init__(self, nombre, descripcion, precio, disponible):
        self.nombre = nombre
        self.descripcion = descripcion
        self.precio = precio
        self.disponible = disponible

    def mostrar_detalle(self):
        print("Experiencia:", self.nombre)
        print("Descripción:", self.descripcion)
        print("Precio:", self.precio)

    def solicitar_informacion(self):
        if self.disponible:
            print("La experiencia está disponible.")
        else:
            print("La experiencia no está disponible.")


# CREACIÓN DE OBJETOS

municipio1 = Municipio("Ocaña", "Norte de Santander")
municipio2 = Municipio("Ábrego", "Norte de Santander")

emprendimiento1 = Emprendimiento(
    "Taller de Ilustración Local",
    "Arte y cultura",
    "3000000000"
)

emprendimiento2 = Emprendimiento(
    "Experiencias de Aventura",
    "Turismo",
    "3100000000"
)

experiencia1 = Experiencia(
    "Recorrido cultural",
    "Conoce lugares representativos de Ocaña",
    25000,
    True
)

experiencia2 = Experiencia(
    "Día de aventura",
    "Actividad turística en Ábrego",
    40000,
    True
)


# RELACIONAR MUNICIPIOS Y EMPRENDIMIENTOS

municipio1.agregar_emprendimiento(emprendimiento1)
municipio2.agregar_emprendimiento(emprendimiento2)

# RELACIONAR EMPRENDIMIENTOS Y EXPERIENCIAS

emprendimiento1.agregar_experiencia(experiencia1)
emprendimiento2.agregar_experiencia(experiencia2)


# MOSTRAR INFORMACIÓN

print("\n--- MUNICIPIO 1 ---")
municipio1.listar_emprendimientos()

print("\n--- EMPRENDIMIENTO 1 ---")
emprendimiento1.mostrar_informacion()
emprendimiento1.mostrar_experiencias()

print("\n--- EXPERIENCIA 1 ---")
experiencia1.mostrar_detalle()
experiencia1.solicitar_informacion()

print("\n--- MUNICIPIO 2 ---")
municipio2.listar_emprendimientos()

print("\n--- EMPRENDIMIENTO 2 ---")
emprendimiento2.mostrar_informacion()
emprendimiento2.mostrar_experiencias()

print("\n--- EXPERIENCIA 2 ---")
experiencia2.mostrar_detalle()
experiencia2.solicitar_informacion()


print("\n--- EXPERIENCIAS DEL EMPRENDIMIENTO 1 ---")
emprendimiento1.mostrar_experiencias()

print("\n--- EXPERIENCIAS DEL EMPRENDIMIENTO 2 ---")
emprendimiento2.mostrar_experiencias()