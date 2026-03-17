# ============================================================
# Calculadora Geometrica - Python
# Calcula area, perimetro y volumen de figuras 2D y 3D
# ============================================================

# Valor de PI declarado como constante (sin usar libreria math)
PI = 3.14159265358979


# -------------------------------------------------------
# FUNCIONES DE UTILIDAD
# -------------------------------------------------------

def pedir_numero(mensaje):
    """Pide un numero al usuario y valida que sea valido y positivo."""
    # Intentamos obtener un numero valido del usuario
    entrada = input(mensaje)
    
    # Verificamos que no este vacio
    if entrada.strip() == "":
        print("  [!] No puedes dejar este campo vacio.")
        return None
    
    # Intentamos convertir a float
    try:
        valor = float(entrada)
    except ValueError:
        print("  [!] Eso no es un numero valido. Usa solo digitos (ej: 5, 3.14).")
        return None
    
    # Verificamos que sea positivo
    if valor <= 0:
        print("  [!] El valor debe ser mayor a 0.")
        return None
    
    return valor


def pedir_angulo(mensaje):
    """Pide un angulo al usuario, valida que sea positivo y menor a 180."""
    entrada = input(mensaje)
    
    if entrada.strip() == "":
        print("  [!] No puedes dejar este campo vacio.")
        return None
    
    try:
        valor = float(entrada)
    except ValueError:
        print("  [!] Eso no es un numero valido.")
        return None
    
    # Un angulo en un triangulo debe estar entre 0 y 180 (sin incluirlos)
    if valor <= 0 or valor >= 180:
        print("  [!] El angulo debe ser mayor a 0 y menor a 180 grados.")
        return None
    
    return valor


def raiz_cuadrada(numero):
    """Calcula la raiz cuadrada usando el metodo de Newton (sin libreria math)."""
    # Validamos que el numero no sea negativo
    if numero < 0:
        return None
    if numero == 0:
        return 0
    
    # Metodo de Newton-Raphson para aproximar la raiz cuadrada
    estimado = numero / 2.0
    for _ in range(100):  # 100 iteraciones es mas que suficiente para precision
        estimado = (estimado + numero / estimado) / 2.0
    
    return estimado


def mostrar_separador():
    """Muestra una linea separadora para mejor lectura."""
    print("\n" + "-" * 45)


def mostrar_titulo(titulo):
    """Muestra un titulo formateado."""
    print("\n" + "=" * 45)
    print(f"  {titulo}")
    print("=" * 45)


def preguntar_continuar():
    """Pregunta al usuario si desea calcular otra cosa o volver al menu."""
    print("\n  ¿Que deseas hacer ahora?")
    print("  [1] Calcular otra figura")
    print("  [2] Volver al menu principal")
    print("  [0] Salir")
    opcion = input("\n  Tu opcion: ").strip()
    return opcion


# -------------------------------------------------------
# FIGURAS 2D
# -------------------------------------------------------

def triangulo_rectangulo():
    """Calcula datos de un triangulo rectangulo: angulos, lados, area y perimetro."""
    mostrar_titulo("TRIANGULO RECTANGULO")
    print("  El angulo recto (90°) ya esta incluido.")
    print("  Puedes calcular: angulos, lados, area o perimetro.\n")

    print("  ¿Que deseas calcular?")
    print("  [1] Angulo faltante")
    print("  [2] Lado faltante (Teorema de Pitagoras)")
    print("  [3] Area")
    print("  [4] Perimetro")
    opcion = input("\n  Tu opcion: ").strip()

    mostrar_separador()

    # --- Calcular angulo faltante ---
    if opcion == "1":
        print("\n  Ya sabemos que hay un angulo de 90°.")
        print("  Proporciona el otro angulo conocido (diferente al de 90°):\n")
        
        angulo_conocido = pedir_angulo("  Angulo conocido (grados): ")
        if angulo_conocido is None:
            return
        
        # La suma de los 3 angulos debe ser exactamente 180
        suma_parcial = 90 + angulo_conocido
        
        if suma_parcial >= 180:
            print(f"\n  [!] Error: 90° + {angulo_conocido}° = {suma_parcial}°.")
            print("      La suma de los tres angulos no puede superar 180°.")
            return
        
        angulo_faltante = 180 - suma_parcial
        print(f"\n  Angulo 1 (recto):   90.00°")
        print(f"  Angulo 2 (dado):    {angulo_conocido:.2f}°")
        print(f"  Angulo 3 (faltante): {angulo_faltante:.2f}°")
        print(f"  Suma total:         {90 + angulo_conocido + angulo_faltante:.2f}°")

    # --- Calcular lado faltante con Pitagoras ---
    elif opcion == "2":
        print("\n  Teorema de Pitagoras: hipotenusa² = cateto_a² + cateto_b²")
        print("  Deja en blanco el lado que quieres calcular.\n")
        
        print("  [1] Calcular la hipotenusa (necesitas cateto_a y cateto_b)")
        print("  [2] Calcular cateto_a (necesitas hipotenusa y cateto_b)")
        print("  [3] Calcular cateto_b (necesitas hipotenusa y cateto_a)")
        sub = input("\n  Tu opcion: ").strip()
        
        mostrar_separador()
        
        if sub == "1":
            # Hipotenusa = raiz(a² + b²)
            cateto_a = pedir_numero("  Cateto A: ")
            if cateto_a is None:
                return
            cateto_b = pedir_numero("  Cateto B: ")
            if cateto_b is None:
                return
            
            hipotenusa = raiz_cuadrada(cateto_a**2 + cateto_b**2)
            print(f"\n  Hipotenusa = raiz({cateto_a}² + {cateto_b}²)")
            print(f"  Hipotenusa = {hipotenusa:.4f}")
        
        elif sub == "2":
            # Cateto A = raiz(hipotenusa² - b²)
            hipotenusa = pedir_numero("  Hipotenusa: ")
            if hipotenusa is None:
                return
            cateto_b = pedir_numero("  Cateto B: ")
            if cateto_b is None:
                return
            
            # Validamos que la hipotenusa sea mayor al cateto
            if hipotenusa <= cateto_b:
                print("  [!] La hipotenusa debe ser mayor que cualquier cateto.")
                return
            
            cateto_a = raiz_cuadrada(hipotenusa**2 - cateto_b**2)
            print(f"\n  Cateto A = raiz({hipotenusa}² - {cateto_b}²)")
            print(f"  Cateto A = {cateto_a:.4f}")
        
        elif sub == "3":
            # Cateto B = raiz(hipotenusa² - a²)
            hipotenusa = pedir_numero("  Hipotenusa: ")
            if hipotenusa is None:
                return
            cateto_a = pedir_numero("  Cateto A: ")
            if cateto_a is None:
                return
            
            if hipotenusa <= cateto_a:
                print("  [!] La hipotenusa debe ser mayor que cualquier cateto.")
                return
            
            cateto_b = raiz_cuadrada(hipotenusa**2 - cateto_a**2)
            print(f"\n  Cateto B = raiz({hipotenusa}² - {cateto_a}²)")
            print(f"  Cateto B = {cateto_b:.4f}")
        
        else:
            print("  [!] Opcion no valida.")

    # --- Calcular area ---
    elif opcion == "3":
        print("\n  Area = (cateto_a * cateto_b) / 2")
        print("  Proporciona los dos catetos:\n")
        
        cateto_a = pedir_numero("  Cateto A: ")
        if cateto_a is None:
            return
        cateto_b = pedir_numero("  Cateto B: ")
        if cateto_b is None:
            return
        
        area = (cateto_a * cateto_b) / 2
        print(f"\n  Area = ({cateto_a} * {cateto_b}) / 2")
        print(f"  Area = {area:.4f} unidades²")

    # --- Calcular perimetro ---
    elif opcion == "4":
        print("\n  Perimetro = cateto_a + cateto_b + hipotenusa")
        print("  Proporciona los tres lados o calcula primero la hipotenusa.\n")
        
        cateto_a = pedir_numero("  Cateto A: ")
        if cateto_a is None:
            return
        cateto_b = pedir_numero("  Cateto B: ")
        if cateto_b is None:
            return
        
        # Calculamos la hipotenusa automaticamente
        hipotenusa = raiz_cuadrada(cateto_a**2 + cateto_b**2)
        perimetro = cateto_a + cateto_b + hipotenusa
        
        print(f"\n  Hipotenusa calculada = {hipotenusa:.4f}")
        print(f"  Perimetro = {cateto_a} + {cateto_b} + {hipotenusa:.4f}")
        print(f"  Perimetro = {perimetro:.4f} unidades")
    
    else:
        print("  [!] Opcion no valida.")


def rectangulo():
    """Calcula area y perimetro de un rectangulo."""
    mostrar_titulo("RECTANGULO")
    print("  Necesitas: base y altura.\n")

    print("  ¿Que deseas calcular?")
    print("  [1] Area")
    print("  [2] Perimetro")
    opcion = input("\n  Tu opcion: ").strip()

    mostrar_separador()

    base = pedir_numero("  Base: ")
    if base is None:
        return
    altura = pedir_numero("  Altura: ")
    if altura is None:
        return

    if opcion == "1":
        area = base * altura
        print(f"\n  Area = base * altura")
        print(f"  Area = {base} * {altura}")
        print(f"  Area = {area:.4f} unidades²")

    elif opcion == "2":
        perimetro = 2 * (base + altura)
        print(f"\n  Perimetro = 2 * (base + altura)")
        print(f"  Perimetro = 2 * ({base} + {altura})")
        print(f"  Perimetro = {perimetro:.4f} unidades")

    else:
        print("  [!] Opcion no valida.")


def trapecio():
    """Calcula area y perimetro de un trapecio."""
    mostrar_titulo("TRAPECIO")
    print("  Necesitas: base mayor, base menor, altura y lados laterales.\n")

    print("  ¿Que deseas calcular?")
    print("  [1] Area")
    print("  [2] Perimetro")
    opcion = input("\n  Tu opcion: ").strip()

    mostrar_separador()

    if opcion == "1":
        # Para el area solo necesitamos las bases y la altura
        base_mayor = pedir_numero("  Base mayor: ")
        if base_mayor is None:
            return
        base_menor = pedir_numero("  Base menor: ")
        if base_menor is None:
            return
        altura = pedir_numero("  Altura: ")
        if altura is None:
            return
        
        # Validamos que la base mayor sea mas grande
        if base_menor >= base_mayor:
            print("  [!] La base mayor debe ser mas grande que la base menor.")
            return
        
        area = ((base_mayor + base_menor) * altura) / 2
        print(f"\n  Area = ((base_mayor + base_menor) * altura) / 2")
        print(f"  Area = (({base_mayor} + {base_menor}) * {altura}) / 2")
        print(f"  Area = {area:.4f} unidades²")

    elif opcion == "2":
        # Para el perimetro necesitamos todos los lados
        base_mayor = pedir_numero("  Base mayor: ")
        if base_mayor is None:
            return
        base_menor = pedir_numero("  Base menor: ")
        if base_menor is None:
            return
        lado_izq = pedir_numero("  Lado izquierdo: ")
        if lado_izq is None:
            return
        lado_der = pedir_numero("  Lado derecho: ")
        if lado_der is None:
            return
        
        if base_menor >= base_mayor:
            print("  [!] La base mayor debe ser mas grande que la base menor.")
            return
        
        perimetro = base_mayor + base_menor + lado_izq + lado_der
        print(f"\n  Perimetro = base_mayor + base_menor + lado_izq + lado_der")
        print(f"  Perimetro = {base_mayor} + {base_menor} + {lado_izq} + {lado_der}")
        print(f"  Perimetro = {perimetro:.4f} unidades")

    else:
        print("  [!] Opcion no valida.")


def circulo():
    """Calcula area y perimetro (circunferencia) de un circulo."""
    mostrar_titulo("CIRCULO")
    print("  Necesitas: el radio.\n")

    print("  ¿Que deseas calcular?")
    print("  [1] Area")
    print("  [2] Circunferencia (perimetro)")
    opcion = input("\n  Tu opcion: ").strip()

    mostrar_separador()

    radio = pedir_numero("  Radio: ")
    if radio is None:
        return

    if opcion == "1":
        area = PI * radio**2
        print(f"\n  Area = PI * radio²")
        print(f"  Area = {PI} * {radio}²")
        print(f"  Area = {area:.4f} unidades²")

    elif opcion == "2":
        circunferencia = 2 * PI * radio
        print(f"\n  Circunferencia = 2 * PI * radio")
        print(f"  Circunferencia = 2 * {PI} * {radio}")
        print(f"  Circunferencia = {circunferencia:.4f} unidades")

    else:
        print("  [!] Opcion no valida.")


def rombo():
    """Calcula area y perimetro de un rombo."""
    mostrar_titulo("ROMBO")
    print("  Necesitas: diagonal mayor, diagonal menor y lado.\n")

    print("  ¿Que deseas calcular?")
    print("  [1] Area")
    print("  [2] Perimetro")
    opcion = input("\n  Tu opcion: ").strip()

    mostrar_separador()

    if opcion == "1":
        # Area = (d1 * d2) / 2
        diagonal_mayor = pedir_numero("  Diagonal mayor (D): ")
        if diagonal_mayor is None:
            return
        diagonal_menor = pedir_numero("  Diagonal menor (d): ")
        if diagonal_menor is None:
            return
        
        if diagonal_menor >= diagonal_mayor:
            print("  [!] La diagonal mayor debe ser mas grande que la menor.")
            return
        
        area = (diagonal_mayor * diagonal_menor) / 2
        print(f"\n  Area = (D * d) / 2")
        print(f"  Area = ({diagonal_mayor} * {diagonal_menor}) / 2")
        print(f"  Area = {area:.4f} unidades²")

    elif opcion == "2":
        # Perimetro = 4 * lado
        lado = pedir_numero("  Lado del rombo: ")
        if lado is None:
            return
        
        perimetro = 4 * lado
        print(f"\n  Perimetro = 4 * lado")
        print(f"  Perimetro = 4 * {lado}")
        print(f"  Perimetro = {perimetro:.4f} unidades")

    else:
        print("  [!] Opcion no valida.")


# -------------------------------------------------------
# FIGURAS 3D
# -------------------------------------------------------

def esfera():
    """Calcula area y volumen de una esfera."""
    mostrar_titulo("ESFERA")
    print("  Necesitas: el radio.\n")

    print("  ¿Que deseas calcular?")
    print("  [1] Volumen")
    print("  [2] Area superficial")
    opcion = input("\n  Tu opcion: ").strip()

    mostrar_separador()

    radio = pedir_numero("  Radio: ")
    if radio is None:
        return

    if opcion == "1":
        volumen = (4 / 3) * PI * radio**3
        print(f"\n  Volumen = (4/3) * PI * radio³")
        print(f"  Volumen = (4/3) * {PI} * {radio}³")
        print(f"  Volumen = {volumen:.4f} unidades³")

    elif opcion == "2":
        area = 4 * PI * radio**2
        print(f"\n  Area = 4 * PI * radio²")
        print(f"  Area = 4 * {PI} * {radio}²")
        print(f"  Area = {area:.4f} unidades²")

    else:
        print("  [!] Opcion no valida.")


def cubo():
    """Calcula area y volumen de un cubo."""
    mostrar_titulo("CUBO")
    print("  Necesitas: el lado del cubo.\n")

    print("  ¿Que deseas calcular?")
    print("  [1] Volumen")
    print("  [2] Area superficial")
    opcion = input("\n  Tu opcion: ").strip()

    mostrar_separador()

    lado = pedir_numero("  Lado: ")
    if lado is None:
        return

    if opcion == "1":
        volumen = lado**3
        print(f"\n  Volumen = lado³")
        print(f"  Volumen = {lado}³")
        print(f"  Volumen = {volumen:.4f} unidades³")

    elif opcion == "2":
        area = 6 * lado**2
        print(f"\n  Area = 6 * lado²")
        print(f"  Area = 6 * {lado}²")
        print(f"  Area = {area:.4f} unidades²")

    else:
        print("  [!] Opcion no valida.")


def cilindro():
    """Calcula area y volumen de un cilindro."""
    mostrar_titulo("CILINDRO")
    print("  Necesitas: radio de la base y altura.\n")

    print("  ¿Que deseas calcular?")
    print("  [1] Volumen")
    print("  [2] Area superficial total")
    opcion = input("\n  Tu opcion: ").strip()

    mostrar_separador()

    radio = pedir_numero("  Radio: ")
    if radio is None:
        return
    altura = pedir_numero("  Altura: ")
    if altura is None:
        return

    if opcion == "1":
        volumen = PI * radio**2 * altura
        print(f"\n  Volumen = PI * radio² * altura")
        print(f"  Volumen = {PI} * {radio}² * {altura}")
        print(f"  Volumen = {volumen:.4f} unidades³")

    elif opcion == "2":
        # Area total = 2 tapas + lateral
        area_tapas = 2 * PI * radio**2
        area_lateral = 2 * PI * radio * altura
        area_total = area_tapas + area_lateral
        print(f"\n  Area total = 2 tapas + area lateral")
        print(f"  Area tapas = 2 * PI * radio² = {area_tapas:.4f}")
        print(f"  Area lateral = 2 * PI * radio * altura = {area_lateral:.4f}")
        print(f"  Area total = {area_total:.4f} unidades²")

    else:
        print("  [!] Opcion no valida.")


def piramide_cuadrada():
    """Calcula area y volumen de una piramide de base cuadrada."""
    mostrar_titulo("PIRAMIDE DE BASE CUADRADA")
    print("  Necesitas: lado de la base y altura.\n")

    print("  ¿Que deseas calcular?")
    print("  [1] Volumen")
    print("  [2] Area superficial total")
    opcion = input("\n  Tu opcion: ").strip()

    mostrar_separador()

    lado = pedir_numero("  Lado de la base: ")
    if lado is None:
        return
    altura = pedir_numero("  Altura: ")
    if altura is None:
        return

    if opcion == "1":
        volumen = (lado**2 * altura) / 3
        print(f"\n  Volumen = (lado² * altura) / 3")
        print(f"  Volumen = ({lado}² * {altura}) / 3")
        print(f"  Volumen = {volumen:.4f} unidades³")

    elif opcion == "2":
        # Apotema lateral = raiz( (lado/2)² + altura² )
        apotema = raiz_cuadrada((lado / 2)**2 + altura**2)
        
        area_base = lado**2
        area_lateral = 2 * lado * apotema  # 4 triangulos = 4*(base*apotema/2) = 2*lado*apotema
        area_total = area_base + area_lateral
        
        print(f"\n  Apotema lateral = {apotema:.4f}")
        print(f"  Area base = lado² = {area_base:.4f}")
        print(f"  Area lateral = 2 * lado * apotema = {area_lateral:.4f}")
        print(f"  Area total = {area_total:.4f} unidades²")

    else:
        print("  [!] Opcion no valida.")


# -------------------------------------------------------
# MENUS
# -------------------------------------------------------

def menu_2d():
    """Muestra el menu de figuras 2D y permite seleccionar una."""
    mostrar_titulo("FIGURAS 2D")
    print("  Selecciona una figura:")
    print("  [1] Triangulo Rectangulo")
    print("  [2] Rectangulo")
    print("  [3] Trapecio")
    print("  [4] Circulo")
    print("  [5] Rombo")
    print("  [0] Volver al menu principal")

    opcion = input("\n  Tu opcion: ").strip()

    # Mapeamos cada opcion a su funcion correspondiente
    if opcion == "1":
        triangulo_rectangulo()
    elif opcion == "2":
        rectangulo()
    elif opcion == "3":
        trapecio()
    elif opcion == "4":
        circulo()
    elif opcion == "5":
        rombo()
    elif opcion == "0":
        return  # Volvemos al menu principal
    else:
        print("\n  [!] Opcion no valida. Por favor elige un numero del menu.")

    # Preguntamos si quiere continuar
    if opcion in ["1", "2", "3", "4", "5"]:
        siguiente = preguntar_continuar()
        if siguiente == "1":
            menu_2d()     # Volvemos al menu 2D
        elif siguiente == "2":
            return        # Volvemos al menu principal
        elif siguiente == "0":
            print("\n  Hasta luego! Gracias por usar la calculadora geometrica.")
            exit()        # Salimos del programa
        else:
            print("\n  [!] Opcion no reconocida, volviendo al menu principal.")


def menu_3d():
    """Muestra el menu de figuras 3D y permite seleccionar una."""
    mostrar_titulo("FIGURAS 3D")
    print("  Selecciona una figura:")
    print("  [1] Esfera")
    print("  [2] Cubo")
    print("  [3] Cilindro")
    print("  [4] Piramide de base cuadrada")
    print("  [0] Volver al menu principal")

    opcion = input("\n  Tu opcion: ").strip()

    if opcion == "1":
        esfera()
    elif opcion == "2":
        cubo()
    elif opcion == "3":
        cilindro()
    elif opcion == "4":
        piramide_cuadrada()
    elif opcion == "0":
        return
    else:
        print("\n  [!] Opcion no valida. Por favor elige un numero del menu.")

    # Preguntamos si quiere continuar
    if opcion in ["1", "2", "3", "4"]:
        siguiente = preguntar_continuar()
        if siguiente == "1":
            menu_3d()     # Volvemos al menu 3D
        elif siguiente == "2":
            return        # Volvemos al menu principal
        elif siguiente == "0":
            print("\n  Hasta luego! Gracias por usar la calculadora geometrica.")
            exit()
        else:
            print("\n  [!] Opcion no reconocida, volviendo al menu principal.")


def menu_principal():
    """Muestra el menu principal del programa."""
    mostrar_titulo("CALCULADORA GEOMETRICA")
    print("  Bienvenido! Elige una categoria:\n")
    print("  [1] Figuras 2D  (Triangulo, Rectangulo, Circulo...)")
    print("  [2] Figuras 3D  (Esfera, Cubo, Cilindro...)")
    print("  [0] Salir")

    opcion = input("\n  Tu opcion: ").strip()

    if opcion == "1":
        menu_2d()
        # Despues de salir del menu 2D, volvemos a mostrar el menu principal
        menu_principal()

    elif opcion == "2":
        menu_3d()
        # Despues de salir del menu 3D, volvemos a mostrar el menu principal
        menu_principal()

    elif opcion == "0":
        print("\n  Hasta luego! Gracias por usar la calculadora geometrica.\n")

    else:
        print("\n  [!] Opcion no valida. Por favor escribe 1, 2 o 0.\n")
        # Volvemos a mostrar el menu si la opcion no fue valida
        menu_principal()


# -------------------------------------------------------
# PUNTO DE ENTRADA DEL PROGRAMA
# -------------------------------------------------------

# Iniciamos el programa mostrando el menu principal
menu_principal()