
from Inventario import Inventario
from Productos import Producto

def mostrar_menu():
    print("\n" + "="*55)
    print("           Sistema de Gestión de Inventario Mejorado")
    print("="*55)
    print("1. Agregar producto")
    print("2. Eliminar producto")
    print("3. Actualizar producto")
    print("4. Buscar producto")
    print("5. Listar todos los productos")
    print("6. Recargar inventario desde archivo")
    print("7. Salir")
    print("="*55)

def obtener_entero(mensaje: str) -> int:
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print(" Error: Ingrese un número entero válido.")

def obtener_flotante(mensaje: str) -> float:
    while True:
        try:
            return float(input(mensaje))
        except ValueError:
            print(" Error: Ingrese un número válido.")

def main():
    print(" Iniciando sistema...")
    inventario = Inventario()  # Esto ya carga desde inventario.txt (si existe)

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()

        try:
            if opcion == "1":
                id_p = input("ID del producto: ").strip()
                nombre = input("Nombre: ").strip()
                cantidad = obtener_entero("Cantidad: ")
                precio = obtener_flotante("Precio: $")
                producto = Producto(id_p, nombre, cantidad, precio)
                inventario.agregar_producto(producto)
                print(" Producto añadido y guardado en archivo.")

            elif opcion == "2":
                id_p = input("ID del producto a eliminar: ").strip()
                inventario.eliminar_producto(id_p)
                print(" Producto eliminado y archivo actualizado.")

            elif opcion == "3":
                id_p = input("ID del producto a actualizar: ").strip()
                print("(Deje en blanco para no cambiar)")
                nombre = input("Nuevo nombre: ").strip() or None
                cant_input = input("Nueva cantidad: ").strip()
                cantidad = int(cant_input) if cant_input else None
                prec_input = input("Nuevo precio: $").strip()
                precio = float(prec_input) if prec_input else None
                inventario.actualizar_producto(id_p, nombre, cantidad, precio)
                print(" Producto actualizado y guardado.")

            elif opcion == "4":
                termino = input("Buscar por ID o nombre: ").strip()
                if not termino:
                    print(" El término no puede estar vacío.")
                    continue
                resultados = inventario.buscar_producto(termino)
                if resultados:
                    print(f"\n {len(resultados)} resultado(s) encontrados:")
                    for p in resultados:
                        print(f"  • {p}")
                else:
                    print(" No se encontraron productos.")

            elif opcion == "5":
                productos = inventario.listar_productos()
                if productos:
                    print(f"\n Inventario ({len(productos)} productos):")
                    for p in productos:
                        print(f"  • {p}")
                else:
                    print(" El inventario está vacío.")

            elif opcion == "6":
                print(" Recargando desde archivo...")
                inventario.cargar()
                print(" Recarga completada.")

            elif opcion == "7":
                print(" ¡Hasta luego! El inventario se guardó automáticamente.")
                break

            else:
                print(" Opción no válida. Intente de nuevo.")

        except ValueError as ve:
            print(f"⚠ Validación fallida: {ve}")
        except Exception as e:
            print(f" Error inesperado: {e}")

if __name__ == "__main__":
    main()