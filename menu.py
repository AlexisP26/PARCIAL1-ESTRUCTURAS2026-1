from metodos import concesionario
yamaha = concesionario()

while True:
    print("-----MENU-----")
    print("1. mostrar disponibilidad")
    
    opcion = input("seleccione una opcion")
    if opcion == "1":
        disponibles = yamaha.productos_disponibles()
        if disponibles:
            for fila in disponibles:
                for producto in fila:
                    print(producto.nombre, producto.descripcion, producto.precio,)
        else:
             
             print("no hay productos disponibles")          