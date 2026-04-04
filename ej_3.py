#EJERCICIO 3

lunes_1=""
lunes_2=""
lunes_3=""
lunes_4=""
martes_1=""
martes_2=""
martes_3=""

operador=input("operador nombre: ")
while not operador.isalpha():
    print("Error, ingrese solo letras")
    operador=input("Operador nombre: ") 

sistema=True
while sistema:
    print("""
        1. Reservar turno 
        2. Cancelar turno (por nombre) 
        3. Ver agenda del día 
        4. Ver resumen general 
        5. Cerrar sistema""")
    opcion=input("seleccione una opcion: ")
    while not opcion.isdigit() or  not 1<=int(opcion)<=5:
        print("Error, ingresar opciones del 1 al 5")
        opcion=input("seleccione una opcion: ")
    
    match opcion:
        case "1":
            dia=input("1: Lunes - 2: Martes")
            while not dia.isdigit() or (dia!="1" and dia!="2"):
                print("error, 1 para lunes o 2 para martes")
                dia=input("1: Lunes - 2: Martes")
            paciente=input("ingrese nombre del paciente: ")
            while not paciente.isalpha():
                print("error, debe ingresar solo letras")
                paciente=input("ingrese nombre del paciente: ")

            if dia == "1":
                if paciente== lunes_1 or paciente==lunes_2 or paciente==lunes_3 or paciente==lunes_4:
                    print("El paciente ya tiene reservado un turno")
                elif lunes_1 =="":
                    lunes_1= paciente
                    print("Turno reservado")
                elif lunes_2=="":
                    lunes_2= paciente
                    print("Turno reservado")
                elif lunes_3== "":
                    lunes_3= paciente
                    print("Turno reservado")
                elif lunes_4=="":
                    lunes_4= paciente
                    print("Turno reservado")
                else:
                    print("no hay turnos disponibles.")
            elif dia == "2":
                if paciente==martes_1 or paciente==martes_2 or paciente==martes_3:
                    print("El paciente ya tiene reservado un turno")
                elif martes_1=="":
                    martes_1= paciente
                    print("Turno reservado")
                elif martes_2=="":
                    martes_2= paciente
                    print("Turno reservado")
                elif martes_3=="":
                    martes_3= paciente
                    print("Turno reservado")
                else:
                    print("no hay turnos disponibles.")

                
        case "2":
            dia=input("1: Lunes - 2: Martes")
            while not dia.isdigit() or (dia!="1" and dia!="2"):
                print("error, 1 para lunes o 2 para martes")
                dia=input("1: Lunes - 2: Martes")

            paciente=input("ingrese nombre del paciente: ")
            while not paciente.isalpha():
                print("error, debe ingresar solo letras")
                paciente=input("ingrese nombre del paciente: ")
            if dia == "1":

                if paciente == lunes_1:
                    print("turno cancelado")
                    lunes_1=""
                elif paciente == lunes_2:
                    print("turno cancelado")
                    lunes_2=""
                elif paciente == lunes_3:
                    print("turno cancelado")
                    lunes_3=""
                elif paciente == lunes_4:
                    print("turno cancelado")
                    lunes_4=""
            elif dia == "2":
                if paciente == martes_1:
                    print("turno cancelado")
                    martes_1=""
                elif paciente == martes_2:
                    print("turno cancelado")
                    martes_2=""
                elif paciente == martes_3:
                    print("turno cancelado")
                    martes_3=""
            else:
                print("el paciente no tiene turnos reservado")


        case "3":
            dia=input("1: Lunes - 2: Martes")
            while not dia.isdigit() or (dia!="1" and dia!="2"):
                print("error, 1 para lunes o 2 para martes")
                dia=input("1: Lunes - 2: Martes")
            if dia == "1":
                if lunes_1 == "":
                    print("Libre")
                else:
                    print(lunes_1)
                if lunes_2 == "":
                    print("Libre")
                else:
                    print(lunes_2)
                if lunes_3 == "":
                    print("Libre")
                else:
                    print(lunes_3)
                if lunes_4 == "":
                    print("Libre")
                else:
                    print(lunes_4)
            elif dia =="2":
                if martes_1=="":
                    print("Libre")
                else:
                    print(martes_1)
                if martes_2=="":
                    print("Libre")
                else:
                    print(martes_2)
                if martes_3=="":
                    print("Libre")
                else:
                    print(martes_3)
        case "4":
            turno_lunes=0
            turno_martes=0
            if lunes_1 != "":
                turno_lunes+=1
            if lunes_2 != "":
                turno_lunes+=1
            if lunes_3 != "":
                turno_lunes+=1
            if lunes_4 != "":
                turno_lunes+=1
            if martes_1 != "":
                turno_martes+=1
            if martes_2 != "":
                turno_martes+=1
            if martes_3 != "":
                turno_martes+=1
            if turno_lunes > turno_martes:
                print("Dia Lunes con mas turno")
            elif turno_martes > turno_lunes:
                print("El dia martes tiene mas turnos")
            else:
                print("hay misma cantidad de turnos")
        case "5":
            sistema=False