
# print(5 / 0)
from pathlib import Path
n1: int = int(input("Ingresa un primer número: "))
n2: int = int(input("Ingresa un segundo número: "))
r: float = 0

try:
    # Aquí solo va lo que puede dar error!
    r: float = n1 / n2

except ZeroDivisionError as e:
    print(f"Error: {e}")
# else:
#     r = n1 + n2
#     print("Else")
finally:
    print(f"Resultado: {r}")

# print(f"Resultado: {r}")

# ==== Parte 2

path = Path("src/nombres.txt")
logs = Path("src/logs.txt")

try:
    content = path.read_text()
except FileNotFoundError as e:
    logs.write_text(f"error: {e.args}, type: critical")
    path.write_text("1. Juan Antonio")
else:
    # Se ejecuta si no hay una excepción
    print(content)
finally:
    # Se ejecuta haya o no una excepción
    print("Fin del programa.")
