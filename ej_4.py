#EJERCICIO 4

energia = 100 
tiempo = 12 
cerraduras_abiertas = 0 
alarma = False 
codigo_parcial = ""
forzar=0
""" 1 _(costo: -20 energía, -2 tiempo)
    Si la energía está por debajo de 40, hay “riesgo de alarma”: 
    ▪ pedir un número 1-3 (validado). Si elige 3 → alarma=True. 
    o Si no hay alarma, abre 1 cerradura. 
    2 _(costo: -10 energía, -3 tiempo) o Debe usar un for de 4 pasos mostrando progreso. 
o En cada paso sumar una letra al codigo_parcial (por ejemplo “A”). 
o Si len(codigo_parcial) >= 8, se abre automáticamente 1 cerradura si 
todavía faltan. 

    3_ Descansar (costo: +15 energía (máx 100), -1 tiempo; si alarma ON: -10 
energía extra)"""

nombre=input("Ingrese nombre de agente: ").lower()
while not nombre.isalpha() or nombre=="":
    print("errror")
    nombre=input("Ingrese nombre de agente: ").lower()



while energia>0 and tiempo>0 and cerraduras_abiertas<3 and not (alarma==True and tiempo<=3):
    print(f"""Nombre del agente: {nombre}
          Energia:{energia}
          Tiempo: {tiempo}
          Cerraduras Abierta: {cerraduras_abiertas}""")
    print("")
    opcion=input("""ingrese una opcion: 
        1 Forzar Cerradura
        2 Hackear
        3 Descansar: """)
    while not opcion.isdigit() or int(opcion)<1 or int(opcion)>3:
        print("error, ingre 1, 2 o 3")
        opcion=input("ingrese una opcion:")
    print("")
   
    opcion = int(opcion)
    if opcion ==1:
        energia-=20
        tiempo-=2
        forzar+=1
        if  forzar==3:
            print("suenan alarmas")
            alarma=True
        else:
            if energia <40:
                print("riesgo de alarma")
                riesgo=input("ingrese 1, 2 o 3")
                while not riesgo.isdigit() or int(riesgo)<1 or int(riesgo)>3:
                    print("error")
                    riesgo=input("ingrese 1, 2 o 3")
                if int(riesgo)==3:
                    print("alarma")
                    alarma=True
            
            if not alarma:
                cerraduras_abiertas+=1
    
    elif opcion==2:
        energia-=10
        tiempo-=3
        forzar=0
        for i in range(4):
            codigo_parcial+="a"
            print(i)

        if len(codigo_parcial) >=8:
            if cerraduras_abiertas<3:
                cerraduras_abiertas+=1
                codigo_parcial=""


    elif opcion==3:
        energia+=15
        tiempo-=1
        forzar=0
        if alarma == True:
            print ("")
            energia-=10
        if energia>100:
            energia=100

if cerraduras_abiertas == 3:
    print (f" VICTORIA, {nombre} ha abierto la boveda")
elif energia <=0 and tiempo < 0:
    print ("DERROTA,sin tiempo o energia")
elif alarma== True and tiempo <=3:
    print("DERROTA, se bloqueo la boveda")
    




