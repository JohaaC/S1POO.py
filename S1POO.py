# Definición de la clase

class Estudiante:
    def __init__(self, nombre, edad, carrera):
        self.nombre = nombre
        self.edad = edad
        self.carrera = carrera

    # Método para mostrar información
    def mostrar_informacion(self):
        print("Nombre:", self.nombre)
        print("Edad:", self.edad)
        print("Carrera:", self.carrera)

    # Método para saludar
    def saludar(self):
        print(f"Hola, mi nombre es {self.nombre} y estudio {self.carrera}.")


# Creación de objetos

estudiante1 = Estudiante("Ana", 20, "Ingeniería en Sistemas")
estudiante2 = Estudiante("Carlos", 22, "Administración de Empresas")

# Uso de los métodos

print("=== Estudiante 1 ===")
estudiante1.mostrar_informacion()
estudiante1.saludar()

print("\n=== Estudiante 2 ===")
estudiante2.mostrar_informacion()
estudiante2.saludar()