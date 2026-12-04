
from modelo.dao.producto_dao import ProductoDAO

dao = ProductoDAO()



print("\n--- CONSULTAR PRODUCTOS ---")

productos = dao.consultar_productos()

if productos is not None:
    for producto in productos:
        print(producto)
else:
    print("No se pudieron consultar los productos.")



print("\n--- BUSCAR PRODUCTO ---")

clave = input("Ingresa la clave del producto: ")

producto = dao.buscar_producto(clave)

if producto:
    print("Producto encontrado:")
    print(producto)
else:
    print("No se encontró el producto.")



print("\n--- INSERTAR PRODUCTO ---")

clave = input("Clave: ")
descripcion = input("Descripción: ")
unidad = input("Unidad: ")
precio = float(input("Precio: ").replace("$", "").replace(",", ""))
existencia = int(input("Existencia: "))

resultado = dao.insertar_producto(
    clave,
    descripcion,
    unidad,
    precio,
    existencia
)

if resultado:
    print("Producto insertado correctamente.")
else:
    print("No se pudo insertar el producto.")


print("\n--- MODIFICAR PRODUCTO ---")

clave = input("Clave del producto que deseas modificar: ")
descripcion = input("Nueva descripción: ")
unidad = input("Nueva unidad: ")
precio = float(input("Nuevo precio: ").replace("$", "").replace(",", ""))
existencia = int(input("Nueva existencia: "))

resultado = dao.modificar_producto(
    clave,
    descripcion,
    unidad,
    precio,
    existencia
)

if resultado:
    print("Producto modificado correctamente.")
else:
    print("No se pudo modificar el producto.")


print("\n--- ELIMINAR PRODUCTO ---")

clave = input("Ingresa la clave del producto que deseas eliminar: ")

confirmacion = input("¿Estás seguro de eliminarlo? (s/n): ")

if confirmacion.lower() == "s":

    resultado = dao.eliminar_producto(clave)

    if resultado:
        print("Producto eliminado correctamente.")
    else:
        print("No se pudo eliminar el producto.")

else:
    print("Eliminación cancelada.")
