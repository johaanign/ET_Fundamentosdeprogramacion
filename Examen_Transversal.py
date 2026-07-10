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
'R003': [1990, 35],
'R004': [12990, 8],
'R005': [18990, 3],
'R006': [4990, 12]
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
            if opc >=1 and opc <=6:
                return opc
        except ValueError:
            print("Ingresa una opcion valida")
            return

def asientos_origen(recorridos, venta, origen):
    total= 0
    for codigo in recorridos:
        if codigo[recorridos][0].lower() == origen.lower():
            total = total + venta[codigo][2]
            print(f"el total de asientos es: {total} ")

def busqueda_rango_precio(prec_min, prec_max, recorridos, venta):
    encontrado = []
    for codigo in recorridos:
        precio = venta[codigo][0]
        asientos = venta[codigo][1]
        if (prec_min<= precio and prec_max >= precio) and (asientos != 0):
            origen = recorridos[codigo][0]
            encontrado.append(origen+"--"+codigo)
    encontrado.sort()
    if not encontrado:
        print("No hay productos en ese rango de precio")
    else:
        print(f"Los productos encontrados son: {encontrado}")

def buscar_codigo(venta, codigo):
    for clave in venta:
        if clave.lower()== codigo.lower():
            return True
        return False

def actualizar_precio(codigo,nuevo_precio,recorridos, venta):
    if buscar_codigo(codigo, recorridos):
        recorridos[codigo].lower() = nuevo_precio.lower()
        venta[codigo][0] = nuevo_precio
        return True
    return False


def eliminar_recorrido(codigo, recorridos, venta):
    if buscar_codigo(codigo, venta):
        del recorridos[codigo]
        del venta[codigo]
        return True
    return False

def main():
    recorridos = {
    'R001': ['Santiago', 'Valparaíso', 120, 'normal', 'dia', True],
    'R002': ['Santiago', 'Concepción', 500, 'cama', 'noche', True],
    'R003': ['La Serena', 'Coquimbo', 15, 'normal', 'dia', False],
    'R004': ['Temuco', 'Valdivia', 165, 'semi-cama', 'dia', True],
    'R005': ['Iquique', 'Arica', 310, 'cama', 'noche', False],
    'R006': ['Santiago', 'Rancagua', 90, 'normal', 'dia', True],
    
    }

    venta = {
    'R001': [7990, 20],
    'R002': [25990, 0],
    'R003': [1990, 35],
    'R004': [12990, 8],
    'R005': [18990, 3],
    'R006': [4990, 12]
    }

    while True:
        mostrar_menu()
        opcion = validar_opcion()
        if opcion == 1:
            asientos_origen(recorridos, venta, origen)
        elif opcion == 2: 