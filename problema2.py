cordenadasx= float(input("Ingrese la coordenada x: "))
cordenadasy= float(input("Ingrese la coordenada y: "))
if cordenadasx == 0 or cordenadasy == 0:
    print("ninguna cordenada debe ser 0")
elif cordenadasx > 0 and cordenadasy > 0:
    print("la cordenada esta en el primer cuadrante")
elif cordenadasx < 0 and cordenadasy > 0:
    print("la cordenada esta en el segundo cuadrante")
elif cordenadasx < 0 and cordenadasy < 0:
    print("la cordenada esta en el tercer cuadrante")
else:
    print("la cordenada esta en el cuarto cuadrante")