#EJERCICIO 1

"""Cliente: Ana 
Cantidad de productos: 3 
Producto 1 - Precio: 100  Descuento (S/N): s 
Producto 2 - Precio: 50   Descuento (S/N): n 
Producto 3 - Precio: 200  Descuento (S/N): s 
Total sin descuentos: $350 
Total con descuentos: $320.00 
Ahorro: $30.00 
Promedio por producto: $106.67"""

nombre= input("Cliente: ")

while nombre==("") or not nombre.isalpha():   
     print ("Error al ingresar nombre")
     nombre= input("Cliente: ")
     
cantidad_prod=input("ingrese la cantidad de productos: ")

while  not cantidad_prod.isdigit() or int(cantidad_prod)==0:
    print("Error al ingresar la cantidad, debe ser entero y mayor a 0 ") 
    cantidad_prod=input("ingrese la cantidad de productos: ")
    
cantidad_prod= int(cantidad_prod)


precio_sin_descuento=0
precio_con_descuento=0

for i in range (1,cantidad_prod+1):
    precio=input(f"producto {i} - precio: ")
    while not precio.isdigit() or int(precio) <=0:
         print("error: el precio debe ser entero psotivo")
         precio=input(f"producto {i} - precio: ")

    
    precio=int(precio)
    precio_sin_descuento+= precio
    
    descuento=input("¿tine descunto (S/N)?: ").lower()
    
    while  descuento != "s" and  descuento != "n":
        print ("error, ingrese S para SI o N para  NO ")
        descuento=input("¿tine descunto (S/N)?: ").lower()


    if descuento == "s":
            precio_final= precio * 0.9
    else:
         precio_final= precio
    
    
    precio_con_descuento+= precio_final
    
    
    print(f"Producto {i} - Precio: {precio} - Descuento (S/N): {descuento}")

ahorro= precio_sin_descuento-precio_con_descuento
promedio= precio_con_descuento/cantidad_prod

print(nombre)
print(cantidad_prod)

print(f"Total sin descunto: {precio_sin_descuento:.2f}")
print(f"Total con descuento: {precio_con_descuento:.2f}")
print(f"Ahorro: {ahorro:.2f}")
print(f"Promedio de productos: {promedio:.2f}")