try:
    peso = float(input("Introduce tu peso en Kg:"))
    litros = (peso * 35) / 1000

    print(f"Debes Beber {litros:.2f} Litros.")
        #Aqui dejo mi logica de Decisión 
    if litros >3:
            print("¡Es Bastante Agua! Asegurate de no Beberla Toda de Golpe")
    elif litros < 1.5:
            print("Parece Poco, No Olvides Hidratarte !")
    else: 
            print("¡Es una Meta Perfecta!")
except ValueError: 
    print("¡Por Favor Introduce un Número Válido!")




 