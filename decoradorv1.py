def decorador_eduardo(funcion):
    def nueva_funcion(a, b):
        print("los valores son:", a, b)
        print("calculando el sueldo mas la antiguedad")
        c = funcion(a, b)
        print("Se ha llamado")
        return c
    return nueva_funcion

@decorador_eduardo
def suma_total_sueldo(a, b):
    print("Entra en funcion suma")
    return a + b



resultado = suma_total_sueldo(5, 3)
print(resultado)