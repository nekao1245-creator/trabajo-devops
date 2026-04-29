from pathlib import Path

files_to_check = {
    "Dockerfile app": "app/Dockerfile",
    "Dockerfile helper": "helper/Dockerfile",
    "docker-compose.yml": "docker-compose.yml",
    "README.md": "README.md",
    "infraestructura-base.yaml": "infraestructura-base.yaml"
}

all_found = True

for label, file_path in files_to_check.items():
    if Path(file_path).exists():
        print(f"{label}: encontrado")
    else:
        print(f"{label}: no encontrado")
        all_found = False

if all_found:
    print("Estado general: proyecto listo para validación")
else:
    print("Estado general: proyecto incompleto")