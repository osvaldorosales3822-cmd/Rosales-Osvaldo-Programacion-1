#Nombre: Osvaldo Yahir Rosales Tello
#Codigo de estudiante: 223038226

print ("==================================================")
print (" Bienvenido al sistema de ventas Papeleria El sol")
print ("==================================================")

class Producto:
    def __init__(self,nombre,precio,cantidad):
        self.nombre = nombre 
        self.precio = precio
        self.cantidad = cantidad

print 

#---CATALOGO DE PRODUCTOS DE LA TIENDA--- 

CATALOGO = {
    "4500": {"nombre": "Pintura Oleo", "precio": 120.00},
    "4400": {"nombre": "Pintura Acrilica", "precio": 85.00},
    "4300": {"nombre": "Lienzo Chico", "precio": 60.00},
    "4200": {"nombre": "Lienzo Mediano", "precio": 95.00},
    "4100": {"nombre": "Lienzo Grande", "precio": 150.00},
    "3300": {"nombre": "Cuaderno Raya", "precio": 45.00},
    "3200": {"nombre": "Cuaderno Cuadro", "precio": 45.00},
    "3100": {"nombre": "Cuaderno Blanco", "precio": 50.00},
    "2200": {"nombre": "Lapiz 2B", "precio": 12.00},
    "2100": {"nombre": "Pluma NRA", "precio": 15.00},
    "1200": {"nombre": "Hojas Blancas (Paquete)", "precio": 85.00},
    "1100": {"nombre": "Hojas Color (Paquete)", "precio": 95.00}
}

productos_comprados = []


c = (input("Ingrese la cantidad de productos: "))

productos = []

for i in range(int(c)):
    print(f"\n--- Producto {i + 1} de {c} ---")

codigo_valido = False
nombre_producto = ""
precio_producto = 0.0

while not codigo_valido:
        codigo = input("Ingrese el codigo numérico del producto: ").strip()
        if codigo in CATALOGO:
            nombre_producto = CATALOGO[codigo]["nombre"]
            precio_producto = CATALOGO[codigo]["precio"]
            print(f"-> Seleccionado: {nombre_producto} (${precio_producto:.2f})")
            codigo_valido = True
        else:
            print("Codigo no encontrado. Intente de nuevo (ej. 4500, 3300, 1100).")


cantidad_input = input(f"Ingrese la cantidad de {nombre_producto}: ")
while not cantidad_input.isdigit() or int(cantidad_input) <= 0:
        print(" ERROR: La cantidad debe ser un número entero mayor a 0.")
        cantidad_input = input(f"Ingrese la cantidad de {nombre_producto}: ")

cantidad_producto = int(cantidad_input)

nuevo_producto = Producto(nombre_producto, precio_producto, cantidad_producto)
productos_comprados.append(nuevo_producto)

while not c.isdigit():
    print ("ERROR ingresar un numero entero valido")
    c=(input("Ingrese la cantidad de productos: "))

c = int(c)

for i in range(c):
    print ("Numero de producto:  ",i+1)
    n = input("Nombre del producto: ") 
    pr = int(input("Precio del producto: "))
    cant = int(input("Cantidad del producto: "))
p = Producto(n,pr,cant)
productos.append(p)

subtotal_general = 0.0

print("\n==================================================")
print("                 RECIBO DE COMPRA                 ")
print("==================================================")
print(f"{'Producto':<25} {'Cant.':<6} {'Precio':<9} {'Subtotal':<9}")
print("--------------------------------------------------")

# Listado dinámico de los artículos adquiridos
for prod in productos_comprados:
    subtotal_producto = prod.precio * prod.cantidad
    subtotal_general += subtotal_producto
    
    # Formateo de columnas alineadas con montos a 2 decimales
    print(f"{prod.nombre:<25} {prod.cantidad:<6} ${prod.precio:<8.2f} ${subtotal_producto:<8.2f}")

print("--------------------------------------------------")

# Calculo de impuestos vigentes (IVA 16%)
iva = subtotal_general * 0.16
total_pagar = subtotal_general + iva

# Desglose financiero final
print(f"{'Subtotal General:':<33} ${subtotal_general:>8.2f}")
print(f"{'IVA (16%):':<33} ${iva:>8.2f}")
print("==================================================")
print(f"{'TOTAL A PAGAR:':<33} ${total_pagar:>8.2f}")
print("==================================================\n")
print("¡Gracias por su compra en Papelería El Sol!")






