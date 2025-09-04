import math

class figuraGeometrica:
    def __init__(self):
        pass

    def descripcion(self):
        return "soy una figura geometrica"

    def area(self):
        return 0

    def perimetro(self):
        return 0


class Cuadrilatero(figuraGeometrica):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def descripcion(self):
        return "Cuadrilatero"

    def area(self):
        return self.base * self.altura

    def perimetro(self):
        return 2 * (self.base + self.altura)

    def diagonal(self):
        return math.sqrt(self.base ** 2 + self.altura ** 2)


class Triangulo(figuraGeometrica):
    def __init__(self, base, altura, lado1=None, lado2=None, lado3=None):
        self.base = base
        self.altura = altura
        self.lado1 = lado1
        self.lado2 = lado2
        self.lado3 = lado3

    def descripcion(self):
        return "Triangulo"

    def area(self):
        return (self.base * self.altura) / 2

    def perimetro(self):
        # Si los lados estan dados, usamos esos. Si no, asumimos triangulo rectangulo con base y altura.
        if self.lado1 is not None and self.lado2 is not None and self.lado3 is not None:
            return self.lado1 + self.lado2 + self.lado3
        hip = math.hypot(self.base, self.altura)
        return self.base + self.altura + hip

    def tipo_triangulo(self):
        if self.lado1 is not None and self.lado2 is not None and self.lado3 is not None:
            a, b, c = self.lado1, self.lado2, self.lado3
            if a == b == c:
                return "equilatero"
            elif a == b or a == c or b == c:
                return "isoceles"
            else:
                return "escaleno"
        else:
            return "rectangulo (asumido con base y altura)"


class Circulo(figuraGeometrica):
    def __init__(self, radio):
        self.radio = radio

    def descripcion(self):
        return "Circulo"

    def area(self):
        return math.pi * (self.radio ** 2)

    def perimetro(self):
        # longitud de la circunferencia
        return 2 * math.pi * self.radio

    def diametro(self):
        return 2 * self.radio


def main():
    print("Selecciona la figura geometrica")
    print("1. Cuadrilatero")
    print("2. Triangulo")
    print("3. Circulo")
    try:
        opcion = int(input("Ingrese un numero del 1 al 3: "))
    except ValueError:
        print("Error: ingrese un numero valido")
        return

    if opcion == 1:
        try:
            base = float(input("Ingrese el valor de la base: "))
            altura = float(input("Ingrese el valor de la altura: "))
            if base <= 0 or altura <= 0:
                print("Error: los valores deben ser positivos")
                return
            figura = Cuadrilatero(base, altura)
        except ValueError:
            print("Error: ingrese valores numericos para el cuadrilatero")
            return

    elif opcion == 2:
        try:
            base = float(input("Ingrese el valor de la base: "))
            altura = float(input("Ingrese el valor de la altura: "))
            if base <= 0 or altura <= 0:
                print("Error: los valores deben ser positivos")
                return

            # Pregunta opcional para lados (perimetro exacto y tipo)
            lados_opc = input("Desea ingresar los 3 lados para perimetro y tipo? (s/n): ").strip().lower()
            if lados_opc == "s":
                try:
                    l1 = float(input("Lado 1: "))
                    l2 = float(input("Lado 2: "))
                    l3 = float(input("Lado 3: "))
                    if l1 <= 0 or l2 <= 0 or l3 <= 0:
                        print("Error: los lados deben ser positivos")
                        return
                    figura = Triangulo(base, altura, l1, l2, l3)
                except ValueError:
                    print("Error: ingrese valores numericos para los lados")
                    return
            else:
                figura = Triangulo(base, altura)
        except ValueError:
            print("Error: ingrese valores correctos para el triangulo")
            return

    elif opcion == 3:
        try:
            radio = float(input("Ingrese el valor del radio: "))
            if radio <= 0:
                print("Error: el radio debe ser positivo")
                return
            figura = Circulo(radio)
        except ValueError:
            print("Error: ingrese un valor numerico para el circulo")
            return

    else:
        print("Opcion invalida")
        return

    # Unidad opcional para mostrar resultados
    unidad = input("Ingrese la unidad (opcional, ej. cm, m): ").strip()

    print("\n" + figura.descripcion())
    print(f"Area: {figura.area():.2f} {unidad}^2" if unidad else f"Area: {figura.area():.2f}")

    # Perimetro generico si existe
    if hasattr(figura, "perimetro"):
        print(f"Perimetro: {figura.perimetro():.2f} {unidad}" if unidad else f"Perimetro: {figura.perimetro():.2f}")

    # Extras segun la figura
    if isinstance(figura, Cuadrilatero):
        print(f"Diagonal: {figura.diagonal():.2f} {unidad}" if unidad else f"Diagonal: {figura.diagonal():.2f}")

    if isinstance(figura, Circulo):
        print(f"Diametro: {figura.diametro():.2f} {unidad}" if unidad else f"Diametro: {figura.diametro():.2f}")

    if isinstance(figura, Triangulo):
        # Mostrar tipo si se ingresaron los 3 lados, sino muestra el asumido
        print("Tipo de triangulo:", figura.tipo_triangulo())


if __name__ == "__main__":
    main()

