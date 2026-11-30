x = 1,2,3,4
y = 9, 10,11
if x > y:
    print ("x es mayor jijijiji puto")
else:
    print ("Y es mayor que x que naco")


if x > y: 
    print ("x es mayor")
elif x < y:
    print ("y es mayor")
else: 
    print ("son iguanas")


nota = (100, 80, 60)

if nota[0] > 90:
    print ("calificacion: A")
elif  nota > 70:
    print ("calificacion: B")
else:
    print ("calificacion: C")




cantidad_usuario = int(input("Cantidad a ingresar"))

descuento20 = cantidad_usuario * 0.25
descuento10 = cantidad_usuario * 0.10 
total = cantidad_usuario



if cantidad_usuario > 100:
    print ("20% de descuento")
elif cantidad_usuario > 50:
    print ("10% de descuento")
else:
    print ("sin descuento")

    print ("===========LISTADO DE PRODUCTOS==========")
for j in range(len(productos)):
    print("Nombre: ",productos[j].nombre)
    print("Valor: ",productos[j].precio)
    print("Cantidad: ",productos[j].cantidad)
    print("======================================")