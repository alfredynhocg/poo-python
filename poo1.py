class Perro:
    # constructor de la clase
    def __init__(self,nombre, raza, edad):
        print("Se ha creado un perro")
        # atributos de la clase
        self.nombre = nombre
        self.raza = raza
        self.edad = edad

    def __str__(self):
        return f"El perro se llama {self.nombre} y es de raza {self.raza} y tiene {self.edad} años"
    
    def ladrar(self):
        print("Guau guau")

    def caminar(self):
        print("El perro está caminando")
    
#instancia de class Perro
perro1 = Perro("Firulais", "Labrador", 4)
print(perro1.nombre)
print(perro1.raza)
print(perro1.edad)

perro1.ladrar()
perro1.caminar()