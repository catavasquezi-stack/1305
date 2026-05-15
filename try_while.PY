code=6767

while True:

    try:
        pasw=int(input("Ingrese su clave: "))
        if code==pasw:
            print("Clave correcta, bienvenido")
            break
        else:
            print("Clave incorrecta, ingrese de nuevo:")
    except ValueError as er:
        print("Solo numeros enteros")
        print(er)