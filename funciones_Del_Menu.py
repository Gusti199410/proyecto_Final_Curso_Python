from ast import Tuple
from nt import system
import os
from turtle import back
from colorama import Back, Fore, Style
import tkinter as tk
from sql3 import Agregar_Alumno, mostrar_Alumno

print("\n")

def menu(conexion):
    print(Back.BLUE + Fore.WHITE)
    print("\t\t\t========================================")
    print("\t\t\t|     SISTEMA DE ALUMNOS – MENÚ        |")
    print("\t\t\t========================================" + Style.RESET_ALL)

    while True:
        print(Fore.GREEN + "1. REGISTRAR NUEVO ALUMNO" + Style.RESET_ALL)
        print(Fore.GREEN + "2. OPCIONES DE ALUMNO" + Style.RESET_ALL)
        print(Fore.GREEN + "3. SALIR" + Style.RESET_ALL)

        opcion = input(Fore.YELLOW + "\nINGRESE UNA OPCIÓN: " + Style.RESET_ALL)
        os.system("cls")

        if opcion >= "1" and opcion < "4":

            if opcion == "1":
                print(Fore.CYAN + "\n→ Abriendo registro de alumnos...\n" + Style.RESET_ALL)
                Agregar_Alumno(conexion)

            elif opcion == "2":
                print(Fore.CYAN + "\n→ Mostrando alumnos registrados...\n" + Style.RESET_ALL)
                mostrar_Alumno(conexion)

            elif opcion == "3":
                print(Fore.RED + "\nSALIENDO DEL SISTEMA...\n" + Style.RESET_ALL)
                break

        else:
            print(Back.RED + Fore.WHITE)
            print("\t\t\t========================================")
            print("\t\t\t|  OPCIÓN INVÁLIDA, INGRESE 1, 2 o 3   |")
            print("\t\t\t========================================" + Style.RESET_ALL)

            print(Back.BLUE + Fore.WHITE)
            print("\t\t\t========================================")
            print("\t\t\t|     SISTEMA DE ALUMNOS – MENÚ        |")
            print("\t\t\t========================================" + Style.RESET_ALL)
