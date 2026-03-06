from clase import repuestos

class concecionario:
    def __init__(self):
        self.productos =[[repuestos("llanta_unidad", "montaña",400000, 50  ),
                          repuestos("llanta_unidad", "pista",500000, 100),
                          repuestos("carenaje", "yamaha xt660",1200000, 40),
                          repuestos("motor", "yamaha xt660",4000000, 0),]]
    def productos_disponibles(self):
        productos_disponibles = []
        for i in range(len(self.productos)):
            matriz_para_almacenar_productos_disponibles=[]
            for j in range(len(self.productos[i])):
                matriz = self.productos[i][j]
                if matriz.disponibilidad == True:
                     matriz_para_almacenar_productos_disponibles.append(matriz)
            if matriz_para_almacenar_productos_disponibles:
                productos_disponibles.append(matriz_para_almacenar_productos_disponibles)
        return productos_disponibles            
                     
                
            