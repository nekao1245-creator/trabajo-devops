#!/bin/bash

echo "Actualizando paquetes..."
echo "sudo apt update && sudo apt upgrade -y"

echo "Instalando Git..."
echo "sudo apt install git -y"

echo "Instalando Python3..."
echo "sudo apt install python3 python3-pip -y"

echo "Instalando Docker..."
echo "sudo apt install docker.io -y"

echo "Creando carpetas del proyecto..."
mkdir -p app helper .github/workflows

echo "Entorno preparado correctamente."