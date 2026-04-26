class Usuario:
    def __init__(self, nombre, email):
        self.nombre = nombre
        self.email = email

    def __str__(self):
        return f"El usuario se llama {self.nombre} y su email es {self.email}"
    

class Producto:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio
    
    def __str__(self):
        return f"El producto se llama {self.nombre} y su precio es {self.precio}"
    

def decorador_descuento(funcion):
    def nueva_funcion(pedido):
        print("Aplicando descuento del 10%")
        total = funcion(pedido)
        descuento = total * 10 / 100
        total_con_descuento = total - descuento
        print(f"Total con descuento: Bs.{total_con_descuento}")
        return total_con_descuento
    return nueva_funcion


class Pedido:
    def __init__(self, usuario):
        self.usuario = usuario
        self.productos = []

    def agregar_producto(self, producto):
        self.productos.append(producto)

    def calcular_total(self):
        total = 0
        for producto in self.productos:
            total += producto.precio
        return total
    
    @decorador_descuento
    def mostrar_detalles(self):
        print(f"Pedido de {self.usuario.nombre}:")
        for producto in self.productos:
            print(f"- {producto.nombre}: Bs.{producto.precio}")
        total = self.calcular_total()
        print(f"Total: Bs.{total}")
        return total


if __name__ == "__main__":
    usuario = Usuario("Eduardo", "dudu@gmail.com")
    producto1 = Producto("aceite", 18)
    producto2 = Producto("arroz", 5)
    producto3 = Producto("galletas", 10)

    pedido = Pedido(usuario)
    pedido.agregar_producto(producto1)
    pedido.agregar_producto(producto2)
    pedido.agregar_producto(producto3)
    pedido.mostrar_detalles()

    # @decorador_descuento
    # def calcular_total_pedido(pedido):
    #     print("Calculando total del pedido...")
    #     total = pedido.calcular_total()
    #     return total

