from pathlib import Path

path = Path("src/nombres.txt")
logs = Path("src/logs.txt")

try:
    content = path.read_text()
except FileNotFoundError as e:
    logs.write_text(f"[error]: {e.args[1]}, [type]: critical")
    path.write_text("1. Juan Antonio")
else:
    # Se ejecuta si no hay una excepción
    print(content)
finally:
    # Se ejecuta haya o no una excepción
    print("Fin del programa.")
