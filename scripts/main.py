from cartera import leer_cartera, guardar_cartera

print("===INVERSIM1.2===")

cartera = leer_cartera()

while True:
    print("1- Mostrar cartera")
    print("2- Añadir acción")
    print("3- Borrar acción")
    print("4- Salir")

    opcion = input("Elige una opción: ")

    if opcion == "1":
        if not cartera:
            print("La cartera está vacía 🗂️")
        else:
            print(f"{'Ticker':<8} | {'Cantidad':<8} | {'Precio':<8}")
            print("-" * 30)
            
            for ticker, info in cartera.items():
                cantidad = info.get("cantidad", 0)
                precio = info.get("precio", 0)
                print(f"{ticker:<8} | {cantidad:<8} | {precio:<8}")


    if opcion == "2":
        Ticker = input("Introduce el ticker de la acción: ").upper()
        Cantidad = float(input("Introduce la cantidad que has comprado: "))
        Precio = float(input("Introduce el precio: "))

        cartera[Ticker] = {
            "cantidad": Cantidad,
            "precio": Precio
        }
        guardar_cartera(cartera)
        print("Acción añadida con éxito y cartera guardada")

    if opcion == "3":
        ticker_a_borrar = input("Introduce el ticker a borrar: ").upper()

        if ticker_a_borrar in cartera:
            del cartera[ticker_a_borrar]
            guardar_cartera(cartera)
            print(f"Acción {ticker_a_borrar} borrada y cartera actualizada")
        else:
            print("No se encontró la acción en la cartera")

    if opcion == "4":
        print("Saliendo de InverSim… ¡Hasta luego!")
        break
