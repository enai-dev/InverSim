import json

def leer_cartera():
    #esta función lee la cartera y devuelve un diccionario json.
    try:
        with open("data/cartera.json", "r") as archivo:
            cartera = json.load(archivo)
    except FileNotFoundError:
        cartera = {}
    return cartera

def guardar_cartera(cartera):
    with open("data/cartera.json", "w") as archivo:
        json.dump(cartera, archivo, indent=4)