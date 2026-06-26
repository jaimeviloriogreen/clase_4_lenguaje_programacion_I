from pathlib import Path

# Lectura
path = Path("src/texto.txt")
content = path.read_text()
# message = "I love python.\nI love Javascript.\nI love C#."
# new_task = "3. Practicar Python"


# Escritura
# path.write_text(f"{content}\n{new_task}")
# path.write_text(new_task)


# Leactura por línea
lines = content.splitlines()
print(len(lines))

for line in lines:
    print(f"- {line}")
