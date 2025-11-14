import requests
class Usuario:
    def __init__(self,nombre,email,habilidad,dinero_en_cuenta,experiencia):
        self.nombre = nombre
        self.email = email
        self.habilidad = habilidad
        self.dinero_en_cuenta = dinero_en_cuenta
        self.experiencia = experiencia
    def __str__(self):
        return(f"EL nombre del usuario es {self.nombre}, el email {self.email}, su habilidad es {self.habilidad}, su dinero en cuenta {self.dinero_en_cuenta} y sus años de experiencia {self.experiencia}.")
lista_cargas=[]

def ingreso_mi_informacion():
    print("Su INFORMACION ")
    while True:
        nombre = input("Ingrese su nombre completo: ")
        contiene_numero = False
        for n in nombre:
            if n.isdigit():
                contiene_numero = True
                break
        if not contiene_numero:
            break
        else:
            print("Lo ingresado no puede contener números. Intente de nuevo.")
    while True:
        email = input("Ingrese el email: ")
        if "@" in email:
            break
        else:
            print("Recuerde que el email ingresado debe contener un @.")
    while True:
        habilidad = input("Ingrese su habilidad digital: ")
        contiene_numero = False
        for n in habilidad:
            if n.isdigit():
                contiene_numero = True
                break
        if not contiene_numero:
            break
        else:
            print("Lo ingresado no puede contener números. Intente de nuevo.")
    while True:
        try:
            dinero_en_cuenta = int(input("Ingrese su dinero en cuenta: "))
            if dinero_en_cuenta>=0:
                break
            else:
                print("Usted no puede ingresar un dato como dinero negativo, vuelva a intentarlo")
        except:
            print("El dinero en cuenta no es un numero, Por favor vuelva a intentarlo")
    while True:
        try:
            experiencia = int(input("Ingrese sus años de experiencia en el rubro: "))
            if experiencia<=60 and experiencia>=0:
                break
            else:
                print("Usted no puede ingresar un dato como años de experiencia mayores a 60 años ni menor a 0")
        except:
            print("La experiencia no es un numero, Por favor vuelva a intentarlo")

    nuevo_usuario=Usuario(nombre, email, habilidad, dinero_en_cuenta, experiencia)
    print(f"Su INFORMACION: {nuevo_usuario}")
    lista_cargas.append(nuevo_usuario)
    datos_nuevo_usuario = {"nombre": nombre,"email": email,"habilidad": habilidad,"dinero_en_cuenta": dinero_en_cuenta,"experiencia": experiencia}
    url_api = "http://127.0.0.1:5000/api/usuarios"

    try:
        respuesta = requests.post(url_api, json=datos_nuevo_usuario)

        if respuesta.status_code == 201:
            print("\n¡Usuario creado exitosamente en el servidor!")
            print(respuesta.json().get('mensaje'))
        else:
            print(f"Error del servidor: {respuesta.json().get('error')}")

    except requests.exceptions.ConnectionError:
        print("\nError: No se pudo conectar con el servidor (api.py).")
    except Exception as e:
        print(f"\nOcurrió un error inesperado: {e}")
def llamar_habilidoso():
    print(" Usted está en el sector de habilidoso")
    while True:
        habilidad_a_buscar = input("Ingrese la habilidad que está buscando: ")
        if not habilidad_a_buscar:
            print("No ingresó nada. Cancelando.")
            break
        url_api = f"http://127.0.0.1:5000/api/habilidosos/{habilidad_a_buscar}"
        try:
            respuesta = requests.get(url_api)
            if respuesta.status_code == 200:
                resultados_json = respuesta.json()
                print("\nLos usuarios que cumplen con la habilidad solicitada son:")
                for usuario in resultados_json:
                    print(f"  - Nombre: {usuario['nombre']}, Email: {usuario['email']}, "
                          f"Experiencia: {usuario['experiencia']} años")
                break
            elif respuesta.status_code == 404:
                print(f"Su habilidad, '{habilidad_a_buscar}', aún no existe o no tiene usuarios.")
                cancelar = input("¿Desea cancelar la búsqueda o intentar con otra? (s/n): ")
                if cancelar.lower() == 's':
                    print("Operación cancelada.")
                    break
            else:
                print(f"Error inesperado del servidor (Código: {respuesta.status_code})")
                print(f"Detalle: {respuesta.json().get('error')}")
                break
        except requests.exceptions.ConnectionError:
            print("\nError: No se pudo conectar con el servidor (api.py). ¿Está encendido?")
            break
        except Exception as e:
            print(f"\nOcurrió un error: {e}")
            break
def realizar_pago_servicio():
    print("\n--- Por el momento esta opción no se encuentra disponible---")
def mostrar_informacion():
    for info in lista_cargas:
        print(info)
def menu_de_opciones():
    while True:
        print('\nMENU DE OPCIONES')
        print('================')
        print('1. Ingresar informacion personal (Crear usuario)')
        print('2. Buscar a un habilidoso')
        print('3. Realizar pago por servicio (Escrow)')
        print('4. Mostrar Estadísticas')
        print('5. Salir')
        ingreso = input('Ingrese una opción: ')

        if ingreso == "1":
            ingreso_mi_informacion()
        elif ingreso == "2":
            llamar_habilidoso()
        elif ingreso == "3":
            realizar_pago_servicio()
        elif ingreso == "4":
            mostrar_informacion()
        elif ingreso == "5":
            print("Gracias por utilizar el programa")
            break
        else:
            print("Opción no válida, intente nuevamente.")

if __name__ == '__main__':
    menu_de_opciones()