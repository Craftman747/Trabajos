#backend del sistema SGI de la empresa Barranqueña de Robotica ECOPAZ

LosproductosECOPAZ = []
LasOrdenes = []

def RegistrarProducto (ID, nombre, categoria, precio):
    """Registrar un nuevo producto al inventario de ECOPAZ"""
    producto = {
        "ID": ID,
        "nombre": nombre,
        "categoria": categoria,
        "precio": float(precio)
    }
    LosproductosECOPAZ.append(producto)
    return f"producto {nombre} registrado correctamente"

def EditarProducto (ID, NuevoNombre, Nuevacategoria, Nuevoprecio):
    """Edita un producto """
    for ProductosDeECOPAZ in LosproductosECOPAZ:
        if ProductosDeECOPAZ ["ID"] == ID:
            ProductosDeECOPAZ["nombre"] = NuevoNombre
            ProductosDeECOPAZ["categoria"] = Nuevacategoria
            ProductosDeECOPAZ["precio"] = float(Nuevoprecio)
            return f"producto con ID {ID} registrado correctamente"
    return "Papu papu, el producto no existe >:("

def ListaDeProductos ():
    """Lista de todos los productos de ECOPAZ"""
    return LosproductosECOPAZ

def Orden_backend(IDS):
    """crea una orden de compra"""
    Eltotal = 0
    LosDetalles = []
    for pid in IDS:
        for ProductosDeECOPAZ in LosproductosECOPAZ:
            if ProductosDeECOPAZ["ID"] == pid:
                LosDetalles.append(ProductosDeECOPAZ)
                Eltotal += ProductosDeECOPAZ["precio"]
                break
    if not LosDetalles:
        return "hermano lo siento pero no se encontro el producto", 0
    Orden = {"productos": LosDetalles, "total": Eltotal}
    LasOrdenes.append(Orden)
    return Orden, Eltotal
 
 