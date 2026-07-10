recorridos = {
'R001': ['Santiago', 'Valparaíso', 120, 'normal', 'dia', True],
'R002': ['Santiago', 'Concepción', 500, 'cama', 'noche', True],
'R003': ['La Serena', 'Coquimbo', 15, 'normal', 'dia', False],
'R004': ['Temuco', 'Valdivia', 165, 'semi-cama', 'dia', True],
'R005': ['Iquique', 'Arica', 310, 'cama', 'noche', False],
'R006': ['Santiago', 'Rancagua', 90, 'normal', 'dia', True]

}

venta = {
'R001': [7990, 20],
'R002': [25990, 0],
'R003': [1990, 35]
}
def validar_codigo(codigo):
    return codigo.strip() !=""
def validar_origen(origen):
    return origen.strip() !=""
def validar_destino(destino):
    return destino.strip() !=""
def validar_distancia(distancia):
    return distancia > 0
def validar_bus(bus):
    return bus in ["normal", "semicama", "cama"]
def validar_turno(turno):
    return turno in ["dia", "noche"]
def validar_wifi(wifi):
    return wifi in["s", "n"]
def validar_precio(precio):
    return precio > 0
def validar_asientos(asientos):
    return asientos >=0

def mostrar_menu():
    print("========MENU========")
    print("1) Asientos por ciudad de origen")
    print("2) Busqueda de recorridos por rango de precios")
    print("3) Actualizar precio de recorrido")
    print("4) Agregar recorrido")
    print("5) Eliminar recorrido")
    print("6) Salir")

def validar_opcion():
    opc= int(input("Ingresa una opcion"))
    while True:
        try:
            if opc =