#EJRCICIO 2

"""Intento 1/3 - Usuario: alumno 
Clave: xxx 
Error: credenciales inválidas. 
Intento 2/3 - Usuario: alumno 
Clave: python123 
Acceso concedido. 
1) Estado  2) Cambiar clave  3) Mensaje  4) Salir 
Opción: a 
Error: ingrese un número válido. 
Opción: 5 
Error: opción fuera de rango.
Opción: 2 
Nueva clave: 123 
Error:
"""

usuario_correcto="alumno"
clave_correcta="python123"
intento= 1
acceso=False    
while intento<4 and not acceso:
    usuario=(input(f"Intento {intento}/3 - Usuario: "))
    clave=(input("Clave: "))
    if usuario==usuario_correcto and clave==clave_correcta:
        print("Acceso Concedido")
        acceso=True
    else:
        print("Error: credenciales invalidas")
        intento+=1
if intento==4:
    print("cuenta bloquedad")

#acceso=True

while acceso:
    print("""
    1. Ver estado de inscripción 
    2. Cambiar clave 
    3. Mostrar mensaje motivacional 
    4. Salir""")
    print()
    
    opcion=input("Seleccione una opcion: ")
    
    while not opcion.isdigit() or int(opcion)<1 or int(opcion)>4 :
        opcion=input("Seleccione una opcion: ")
        if opcion.isalpha():
            print ("erro: ingrese un numero valido")
        else:
            print("error: opcion fuera de rango")
    match opcion:
        case "1":
            print("Incripto")
        case "2":
            nueva_clave=input("ingrese nueva clave: ")
            confirmacion=input("Confirme la nueva clave: ")
            if len(nueva_clave) >=6:
                if nueva_clave== confirmacion:
                    clave_correcta=nueva_clave
                    print("Cambio exitoso")
                else:
                    print("las claves no coinciden")
            else:
                print("error, la clave de tener al menos 6 carecteres")
        case "3":
            print("Si se puede.")
        case "4":
            acceso=False
        

