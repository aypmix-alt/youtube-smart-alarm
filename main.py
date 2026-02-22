"""
YouTube Smart Alarm PRO
Autor: Damián

Aplicación CLI que permite configurar una alarma y reproducir
un video aleatorio de YouTube desde un archivo de texto.
"""

import datetime
import time
import webbrowser
import random
import os
from typing import List


# -------------------------------------
# UTILIDADES
# -------------------------------------

def cargar_enlaces(nombre_archivo: str) -> List[str]:
    """
    Lee un archivo de texto y devuelve una lista de URLs válidas.
    """
    if not os.path.exists(nombre_archivo):
        raise FileNotFoundError(f"El archivo '{nombre_archivo}' no existe.")

    with open(nombre_archivo, "r", encoding="utf-8") as archivo:
        enlaces = [line.strip() for line in archivo if line.strip()]

    if not enlaces:
        raise ValueError("El archivo existe pero no contiene enlaces válidos.")

    return enlaces


def validar_hora(hora_usuario: str) -> bool:
    """
    Valida que el formato sea HH:MM en formato 24 horas.
    """
    try:
        time.strptime(hora_usuario, "%H:%M")
        return True
    except ValueError:
        return False


# -------------------------------------
# LÓGICA PRINCIPAL
# -------------------------------------

def ejecutar_alarma(hora_objetivo: str):
    enlaces = cargar_enlaces("enlaces.txt")

    print(f"\nAlarma configurada para las {hora_objetivo}.")
    print("El programa verificará cada 20 segundos...\n")

    while True:
        ahora = datetime.datetime.now()
        hora_actual = ahora.strftime("%H:%M")

        if hora_actual == hora_objetivo:
            print("¡DESPIERTA! 🎉")
            video = random.choice(enlaces)
            print(f"Abriendo: {video}")
            webbrowser.open(video)
            break

        time.sleep(20)


# -------------------------------------
# EJECUCIÓN
# -------------------------------------

def main():
    print("====================================")
    print("   YOUTUBE SMART ALARM PRO")
    print("====================================")

    hora_alarma = input(
        "¿A qué hora quieres despertar? (Formato 24hs - Ej: 07:30): "
    )

    if not validar_hora(hora_alarma):
        print("❌ Formato inválido. Usa HH:MM (Ej: 06:45)")
        return

    try:
        ejecutar_alarma(hora_alarma)
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()