palabra = input("Ingrese una palabra: ")
contador = len(palabra)
if contador >= 4 and contador <= 8:
    print("el contador esta entre 4 y 8 caracteres")
elif contador < 4:
    print("hacen falta letras. Solo tiene", contador, "caracteres")
else:
    print("sobran letras. Tiene", contador, "caracteres")