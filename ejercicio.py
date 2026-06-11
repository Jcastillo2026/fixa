alumno= {
    "nombre": input("Ingrese el nombre: "),
    "edad": int(input("Ingrese la edad")),
    "telefono":int(input("Ongrese el telefono")),
    "email": input("Ingrese el email:"),
}
while True:

    print("==Menu==")
    print ("[1] Ver ficha" )
    print ("[2Editar dato" )
    print ("[3] Salir" )
    opcion=int(input("Ingrese una opcion"))
    if opcion==1:
        print(alumno)
    elif opcion==2:
        campo=input("Que campo desea modificar")
        nuevo=input("ingrese dato nuevo")
        alumno[campo]=nuevo     
    elif opcion==3:
        print("Saliendo")
        break

print(alumno)
