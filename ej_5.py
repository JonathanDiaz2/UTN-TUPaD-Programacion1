#EJERCICIO 5

"""• • Vida del Gladiador: 100 (int)  
• • Vida del Enemigo: 100 (int)  
• • Pociones de Vida: 3 (int)  
• • Daño base "Ataque Pesado": 15 (int)  
• • Daño base del enemigo: 12 (int)  
• • Turno Gladiador : True (booleano) """

gladiador=100
enemigo=100
pociones=3
arena=True
ataque_pesado=15
ataque_enemigo=12

print("--- BIENVENIDO A LA ARENA---")
nombre_gladiador=input("Nombre del gladiador: ").lower()
while not nombre_gladiador.isalpha() or nombre_gladiador=="":
    print("error, solo se admiten letras")
    nombre_gladiador=input("Nombre del gladiador: ").lower()

while arena:
    if gladiador>0 and enemigo >0:
        print(f"Nombre del Gladiador: {nombre_gladiador} (HP: {gladiador}) vs. Enemigo: (HP:{enemigo}) - Pociones: {pociones}." )
        print("""Elige una accion:
                 1. Ataque pesado
                 2. Rafaga Veloz
                 3. Curar""")
        accion=input()
        while not accion.isdigit() or int(accion)<1 or int(accion)>3:
            print("Error, ingrese un numero valido")
            accion=input()
        accion=int(accion)
        print(f"accion: {accion} ")
        if accion==1:
            
            print("Ataque pesado")
            if enemigo<= 20:
                enemigo-= 1.5 * ataque_pesado
                print(f"Atacaste al Enemigo por {ataque_pesado * 1.5} puntos de daño")
            else:
                enemigo-=ataque_pesado
                print(f"Atacaste al Enemigo por {ataque_pesado} puntos de daño")
        elif accion== 2:
            print("Ataque, Rafaga Veloz")
            for i in range(1,3+1):
                print(f"{i}, Golpe Conectado por 5 de daño")
                enemigo-=5
        elif accion == 3:
            if pociones >0:
                gladiador +=30
                pociones-=1
                print("Utilizaste una pocion")
            else:
                print("No te quedan pociones, pierdes el turno")
    
    if enemigo>0:
        print("El enemigo contrataca por 12 puntos")
        gladiador-= ataque_enemigo
        if gladiador>0:
            print("===NUEVO TURNO===")

    else:
        arena=False
if gladiador >0:
    print(f"VICTORIA, {nombre_gladiador} Has ganado la batalla")
elif gladiador <=0:
    print(f"DERROTA, Has caido en batallaS")