"""
Proyecto M2 - Fundamentos de Python
Autor:  Jose Murillo
Fecha: Diciembre 2026
Descripción: Programa que integra dos retos:
             1. Cálculo de distancia entre dos puntos
             2. Identificación del cuadrante de un punto
"""


# ==================================================
#       RETO 1: CÁLCULO DE LONGITUD / DISTANCIA
# ==================================================
def calcular_distancia():
    """
    Calcula la distancia euclidiana entre dos puntos en el plano cartesiano.
    Recibe coordenadas ingresadas por el usuario, valida la entrada y muestra el resultado.
    """
    print("\n" + "=" * 50)
    print("📏 RETO 1: CÁLCULO DE DISTANCIA ENTRE DOS PUNTOS")
    print("=" * 50)

    try:
        # Ingreso de datos
        x1_str = input("Ingrese coordenada x del primer punto: ")
        y1_str = input("Ingrese coordenada y del primer punto: ")
        x2_str = input("Ingrese coordenada x del segundo punto: ")
        y2_str = input("Ingrese coordenada y del segundo punto: ")

        # Conversión de tipos (str → float)
        x1 = float(x1_str)
        y1 = float(y1_str)
        x2 = float(x2_str)
        y2 = float(y2_str)

        # Cálculo de distancia
        distancia = ((x2 - x1)**2 + (y2 - y1)**2)** 0.5

        print(f"\n✅ La distancia entre ({x1}, {y1}) y ({x2}, {y2}) es: {distancia:.4f}")

    except ValueError:
        print("\n❌ Error: Por favor ingrese solo números.")
    except Exception as e:
        print(f"\n⚠️ Ocurrió un error inesperado: {e}")


# ==================================================
#       RETO 2: IDENTIFICACIÓN DE CUADRANTES
# ==================================================
def identificar_cuadrante():
    """
    Determina en qué cuadrante se encuentra un punto (x, y).
    Muestra también si el punto está sobre algún eje o en el origen.
    """
    print("\n" + "=" * 50)
    print("📍 RETO 2: IDENTIFICACIÓN DE CUADRANTE")
    print("=" * 50)

    try:
        # Ingreso de datos
        x_str = input("Ingrese coordenada x: ")
        y_str = input("Ingrese coordenada y: ")

        # Conversión de tipos (str → float)
        x = float(x_str)
        y = float(y_str)

        # Lógica de control para determinar la posición
        if x == 0 and y == 0:
            ubicacion = "el ORIGEN de coordenadas"
        elif x == 0:
            ubicacion = f"el eje Y (x = {x}, y = {y})"
        elif y == 0:
            ubicacion = f"el eje X (x = {x}, y = {y})"
        elif x > 0 and y > 0:
            ubicacion = "el CUADRANTE I (+, +)"
        elif x < 0 and y > 0:
            ubicacion = "el CUADRANTE II (-, +)"
        elif x < 0 and y < 0:
            ubicacion = "el CUADRANTE III (-, -)"
        else:
            ubicacion = "el CUADRANTE IV (+, -)"

        print(f"\n✅ El punto ({x}, {y}) está en {ubicacion}")

    except ValueError:
        print("\n❌ Error: Por favor ingrese solo números.")
    except Exception as e:
        print(f"\n⚠️ Ocurrió un error inesperado: {e}")


# ==================================================
#                    MENÚ PRINCIPAL
# ==================================================
def menu_principal():
    """
    Muestra el menú principal y permite elegir qué reto ejecutar.
    """
    while True:
        print("\n" + "=" * 50)
        print("         🌟 PROYECTO FINAL M2 🌟")
        print("=" * 50)
        print(" 1. 📏 Calcular distancia entre dos puntos")
        print(" 2. 📍 Identificar cuadrante")
        print(" 3. ❌ Salir")
        print("=" * 50)

        opcion = input("Seleccione una opción (1-3): ")

        if opcion == "1":
            calcular_distancia()
        elif opcion == "2":
            identificar_cuadrante()
        elif opcion == "3":
            print("\n👋 ¡Gracias por usar el programa! Hasta pronto.")
            break
        else:
            print("\n⚠️ Opción no válida. Por favor elija 1, 2 o 3.")


# Ejecutar el programa
if __name__ == "_main_":
    menu_principal()