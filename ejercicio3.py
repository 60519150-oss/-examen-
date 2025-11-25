# Programa: término n-ésimo de una progresión geométrica

a1 = float(input("Ingresa el primer término (a1): "))
r = float(input("Ingresa la razón (r): "))
n = int(input("Ingresa el número de término que quieres (n): "))

if n <= 0:
    print("El número de término debe ser mayor que 0.")
else:
    an = a1 * (r ** (n - 1))

    print("\nEl término número", n, "de la progresión geométrica es:", an)

  
    print("Fórmula: an = a1 * r^(n-1)")


    print("\nLos primeros", n, "términos de la progresión son:")
    for i in range(1, n + 1):
        ai = a1 * (r ** (i - 1))
        print(f"Término {i}: {ai}")
