from Productos import Producto
import os

class Inventario:
    def __init__(self, archivo="inventario.txt"):
        self.archivo = archivo
        self.productos = {}
        self._cargar_desde_archivo()

    def _crear_archivo_si_no_existe(self):
        """Crea el archivo vacío si no existe."""
        if not os.path.exists(self.archivo):
            try:
                with open(self.archivo, 'w', encoding='utf-8') as f:
                    pass  # Archivo vacío
                print(f" Archivo '{self.archivo}' creado automáticamente.")
            except PermissionError:
                raise PermissionError(f"No se tiene permiso para crear '{self.archivo}'.")
            except OSError as e:
                raise OSError(f"Error al crear el archivo '{self.archivo}': {e}")

    def _cargar_desde_archivo(self):
        """Carga productos desde inventario.txt. Maneja errores con mensajes claros."""
        try:
            self._crear_archivo_si_no_existe()
            with open(self.archivo, 'r', encoding='utf-8') as f:
                lineas = f.readlines()
            self.productos.clear()
            for i, linea in enumerate(lineas, start=1):
                linea = linea.strip()
                if not linea or linea.startswith('#'):
                    continue
                try:
                    prod = Producto.from_line(linea)
                    self.productos[prod.id] = prod
                except Exception as e:
                    print(f" Advertencia (línea {i}): {e} → Línea ignorada: '{linea}'")
            print(f" Cargados {len(self.productos)} productos desde '{self.archivo}'.")
        except FileNotFoundError:
            print(f" Archivo '{self.archivo}' no encontrado. Se creará al guardar.")
            self.productos.clear()
        except PermissionError:
            print(f" Error: No se puede leer '{self.archivo}' (permiso denegado).")
            self.productos.clear()
        except UnicodeDecodeError:
            print(f" Error: El archivo '{self.archivo}' no está en UTF-8. Use codificación compatible.")
            self.productos.clear()
        except Exception as e:
            print(f" Error inesperado al cargar '{self.archivo}': {e}")
            self.productos.clear()

    def _guardar_en_archivo(self):
        """Guarda todos los productos en inventario.txt. Notifica éxito/fallo."""
        try:
            self._crear_archivo_si_no_existe()
            with open(self.archivo, 'w', encoding='utf-8') as f:
                for prod in self.productos.values():
                    f.write(prod.to_line() + '\n')
            print(f" Inventario guardado exitosamente en '{self.archivo}'.")
        except PermissionError:
            print(f" Fallo: No se tiene permiso para escribir en '{self.archivo}'.")
        except OSError as e:
            print(f" Fallo al guardar '{self.archivo}': {e}")
        except Exception as e:
            print(f" Error inesperado al guardar: {e}")

    def agregar_producto(self, producto: Producto):
        if producto.id in self.productos:
            raise ValueError(f"Ya existe un producto con ID '{producto.id}'.")
        self.productos[producto.id] = producto
        # Guardar inmediatamente para persistencia
        self._guardar_en_archivo()

    def eliminar_producto(self, id_producto: str):
        if id_producto not in self.productos:
            raise ValueError(f"No se encontró producto con ID '{id_producto}'.")
        del self.productos[id_producto]
        self._guardar_en_archivo()

    def actualizar_producto(self, id_producto: str, nombre=None, cantidad=None, precio=None):
        if id_producto not in self.productos:
            raise ValueError(f"No se encontró producto con ID '{id_producto}'.")
        prod = self.productos[id_producto]
        if nombre is not None and nombre.strip():
            prod.nombre = nombre.strip()
        if cantidad is not None:
            if cantidad < 0:
                raise ValueError("La cantidad no puede ser negativa.")
            prod.cantidad = cantidad
        if precio is not None:
            if precio < 0:
                raise ValueError("El precio no puede ser negativo.")
            prod.precio = round(precio, 2)
        self._guardar_en_archivo()

    def buscar_producto(self, termino: str):
        termino = termino.lower()
        return [p for p in self.productos.values()
                if termino in p.id.lower() or termino in p.nombre.lower()]

    def listar_productos(self):
        return list(self.productos.values())

    # Métodos públicos para notificación explícita (usados en main.py)
    def guardar(self):
        self._guardar_en_archivo()

    def cargar(self):
        self._cargar_desde_archivo()