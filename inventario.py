import os


class Producto:
    def __init__(self, nombre, cantidad, precio):
        self.nombre = nombre
        self.cantidad = int(cantidad)
        self.precio = float(precio)

    def __str__(self):
        return f"{self.nombre},{self.cantidad},{self.precio}"


class Inventario:
    def __init__(self, archivo="inventario.txt"):
        self.archivo = archivo
        self.productos = []
        self.cargar_inventario()

    def cargar_inventario(self):
        try:
            if not os.path.exists(self.archivo):
                open(self.archivo, "w").close()

            with open(self.archivo, "r") as f:
                for linea in f:
                    if linea.strip() != "":
                        nombre, cantidad, precio = linea.strip().split(",")
                        producto = Producto(nombre, cantidad, precio)
                        self.productos.append(producto)

            print("Inventario cargado correctamente.")

        except FileNotFoundError:
            print("Error: El archivo no fue encontrado.")
        except PermissionError:
            print("Error: No tienes permisos para leer el archivo.")
        except Exception as e:
            print(f"Error inesperado al cargar inventario: {e}")

    def guardar_inventario(self):
        try:
            with open(self.archivo, "w") as f:
                for producto in self.productos:
                    f.write(str(producto) + "\n")

            print("Archivo actualizado correctamente.")

        except PermissionError:
            print("Error: No tienes permisos para escribir en el archivo.")
        except Exception as e:
            print(f"Error inesperado al guardar: {e}")

    def agregar_producto(self, nombre, cantidad, precio):
        try:
            producto = Producto(nombre, cantidad, precio)
            self.productos.append(producto)
            self.guardar_inventario()
            print("Producto agregado correctamente.")
        except ValueError:
            print("Error: Cantidad o precio inválido.")

    def eliminar_producto(self, nombre):
        for producto in self.productos:
            if producto.nombre == nombre:
                self.productos.remove(producto)
                self.guardar_inventario()
                print("Producto eliminado correctamente.")
                return
        print("Producto no encontrado.")

    def actualizar_producto(self, nombre, cantidad, precio):
        try:
            for producto in self.productos:
                if producto.nombre == nombre:
                    producto.cantidad = int(cantidad)
                    producto.precio = float(precio)
                    self.guardar_inventario()
                    print("Producto actualizado correctamente.")
                    return
            print("Producto no encontrado.")
        except ValueError:
            print("Error: Cantidad o precio inválido.")

    def mostrar_inventario(self):
        if not self.productos:
            print("Inventario vacío.")
        else:
            for producto in self.productos:
                print(f"Nombre: {producto.nombre}, Cantidad: {producto.cantidad}, Precio: {producto.precio}")