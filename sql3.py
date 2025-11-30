from ast import For, Return
import sqlite3
from turtle import back
from typing import final
from colorama import Back, Fore, Style, init
import os  
import pandas as pd

init(autoreset=True)

#CREAR CONEXION 
def crear_Conexion(database):
    conexion=sqlite3.connect(database) 
    return conexion 

#CREAR TABLAS 
def crear_Tabla(conexion):
    cursor=conexion.cursor()
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS alumnos(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        Nombre TEXT not null,
        Apellido TEXT not null,
        Edad INTEGER CHECK (Edad>=18 AND Edad<100),
        Curso TEXT NOT NULL,
        Mail TEXT UNIQUE CHECK(Mail LIKE '%@%')
    )
    ''')
    conexion.commit()
    print(Fore.GREEN + "[OK] Bases de datos de alumnos creadas con éxito" + Style.RESET_ALL)

def Agregar_Alumno(conexion):
    cursor=conexion.cursor()
    try:
        print(Fore.CYAN + "\t\t---- REGISTRAR NUEVO ALUMNO ----\n" + Style.RESET_ALL)
        Nombre=input(Fore.WHITE+"INGRESE EL NOMBRE DEL ALUMNO: "+Style.RESET_ALL).strip().capitalize()
        Apellido=input(Fore.WHITE+"INGRESE EL APELLIDO DEL ALUMNO: "+Style.RESET_ALL).strip().capitalize()
        Edad=input(Fore.WHITE+"INGRESE LA EDAD DEL ALUMNO: "+Style.RESET_ALL).strip()
        Curso=input(Fore.WHITE+"INGRESE EL CURSO QUE ESTA REALIZANDO: "+Style.RESET_ALL).strip().upper()
        Mail=input(Fore.WHITE+"INGRESE EL CORREO ELECTRONICO: "+Style.RESET_ALL).strip().lower()

        if not Nombre or not Apellido or not Curso:
            print(Fore.WHITE + Back.RED + "[ERROR] El nombre, el apellido o el curso no lo puede dejar vacío." + Style.RESET_ALL)
            return

        if int(Edad)<18 or int(Edad)>100:
            print(Fore.RED + "[ERROR] Límite de edad: ingrese una edad entre 18 y 100 años." + Style.RESET_ALL)
            while True:
                Edad=input(Fore.WHITE+"INGRESE LA EDAD DEL ALUMNO(18 y 100 años): "+Style.RESET_ALL).strip()
                if int(Edad)>18 or int(Edad)<100:
                    break

        if '@' not in Mail or ' ' in Mail:
            print(Fore.WHITE + Back.RED + "[ERROR] El email debe contener un formato válido (ejemplo@correo.com)" + Style.RESET_ALL)
            while True:
                Mail=input(Fore.WHITE+"INGRESE EL CORREO ELECTRONICO: "+Style.RESET_ALL).strip().lower()
                if '@' in Mail or ' ' not in Mail:
                    break

        cursor.execute('''
            INSERT INTO alumnos (nombre,apellido,edad,curso, mail) VALUES (?,?,?,?,?)
        ''',(Nombre,Apellido,Edad,Curso,Mail))

        conexion.commit()
        os.system("cls")
        print(Fore.GREEN + f'[ÉXITO] Alumno: {Nombre} {Apellido}, registrado correctamente.' + Style.RESET_ALL)
        input(".....")

    except sqlite3.IntegrityError:
        print(Fore.RED + "[ERROR] El email cargado ya está registrado." + Style.RESET_ALL)

    except sqlite3.Error as e:
        print(Fore.RED + "[ERROR] En la base de datos." + Style.RESET_ALL)

    finally:
        cursor.close()

def opciones_Alumno(conexion):
    cursor=conexion.cursor()
    try:
        print(Fore.CYAN + "\t\t ---- CONSULTAR ALUMNO ----" + Style.RESET_ALL)
        print("1. Mostrar a todos los alumnos: " )
        print("2. Eliminar alumno: ")
        print("3. Buscar alumno: ")
        print("4. Importar Alumnos a csv")
        print("5. Atrás: ")

        while True:
            opcion=input(Fore.WHITE+"Ingrese opción: "+Style.RESET_ALL).strip()
            os.system("cls")
            while True:
                if opcion >= "1" or opcion< "4":
                    os.system("cls")
                    break
                print(Fore.RED + "[ERROR] Ingrese dato válido (1 a 3)" + Style.RESET_ALL)
                opcion=input(Fore.WHITE+"Ingrese opción: "+Style.RESET_ALL).strip()
                os.system("cls")
                break

            if opcion == "1":
                print(Fore.CYAN+"\t---- MOSTRAR TODOS LOS ALUMNOS ----"+Style.RESET_ALL)
                cursor.execute("SELECT * FROM alumnos")
                alumnos=cursor.fetchall()
                if not alumnos:
                    print(Fore.YELLOW+"NO HAY ALUMNOS EN LA BASE DE DATOS"+Style.RESET_ALL)
                    input("presione cualquier tecla...")
                    os.system("cls")
                    return

                print(Fore.GREEN+"--- ALUMNOS INSCRIPTOS ---"+Style.RESET_ALL)
                print(f"{Fore.CYAN}ID\t|\tNOMBRE\t|\tAPELLIDO\t|\tEDAD\t|\tCURSO\t\t|\tCORREO{Style.RESET_ALL}")
                for alumno in alumnos:
                    print(f"{alumno[0]:3}\t|{alumno[1]:}\t|{alumno[2]:20}\t|{alumno[3]:10}\t|{alumno[4]:}\t|{alumno[5]:}")

                input("presione cualquier tecla...")
                os.system("cls")

            elif opcion == "2":
                print(Fore.CYAN+"\t---- ELIMINAR ALUMNO ----"+Style.RESET_ALL)
                

                while True or opcion=="0":
                    while True:
                        cursor.execute("SELECT id, nombre, apellido from alumnos")
                        alumnos=cursor.fetchall()
                        if not alumnos:
                            print(Fore.YELLOW+"NO HAY ALUMNOS EN LA BASE DE DATOS"+Style.RESET_ALL)
                            input("presione cualquier tecla...")
                            os.system("cls")
                            return
                        print(Fore.GREEN+"--- ALUMNOS INSCRIPTOS ---"+Style.RESET_ALL)
                        for alumno in alumnos:
                            print(f"{Fore.WHITE}ID:{alumno[0]} | NOMBRE:{alumno[1]} | APELLIDO:{alumno[2]}{Style.RESET_ALL}")

                        print(Fore.CYAN+"0: Atrás"+Style.RESET_ALL)

                        id_Alumno=input(Fore.WHITE+"INGRESE EL ID DEL ALUMNO QUE SEA ELIMINAR: "+Style.RESET_ALL).strip()
                        if id_Alumno.isdigit():
                            break
                        print(Fore.RED+"[ERROR] Ingrese un ID correcto"+Style.RESET_ALL)

                    if id_Alumno=="0":
                        os.system("cls")
                        break

                    id_Alumno=int(id_Alumno)
                    cursor.execute("SELECT Nombre,Apellido FROM alumnos WHERE id = ? ",(id_Alumno,))
                    alumno=cursor.fetchone()

                    if not alumno:
                        print(Fore.RED+"NO SE ENCONTRO ALUMNO CON ESE ID"+Style.RESET_ALL)
                        input("presione cualquier tecla...")
                        os.system("cls")
                        break

                    elif not alumnos:
                        print(Fore.YELLOW+"NO HAY ALUMNOS EN LA BASE DE DATOS"+Style.RESET_ALL)
                        input("presione cualquier tecla...")
                        os.system("cls")
                        return

                    else:
                        confirmacion=input(Fore.WHITE+f"ESTA SEGURO QUE SEA BORRAR EL ALUMNO {alumno[0]}, {alumno[1]} (SI o NO): "+Style.RESET_ALL).strip().upper()
                        while True:
                            if confirmacion=="NO":
                                print(Fore.YELLOW+"Se canceló la eliminación"+Style.RESET_ALL)
                                input("presione cualquier tecla...")
                                os.system("cls")
                                break
                            elif confirmacion =="SI":
                                cursor.execute("DELETE FROM alumnos WHERE id = ? ",(id_Alumno,))
                                conexion.commit()
                                print(Fore.GREEN + f"[ÉXITO] Se ha eliminado el alumno {alumno[0]} {alumno[1]}" + Style.RESET_ALL)
                                input("presione cualquier tecla...")
                                os.system("cls")
                                break
                            else:
                                print(Fore.RED+"[ERROR] Ingrese SI o NO"+Style.RESET_ALL)
                            confirmacion=input(Fore.WHITE+f"DESEA ELIMINAR A {alumno[0]} {alumno[1]}: "+Style.RESET_ALL).strip().capitalize()
            
            elif opcion== "3":
                print(Fore.GREEN+"\t---- BUSCAR ALUMNO ----"+Style.RESET_ALL)
                cursor.execute("SELECT * FROM alumnos")
                alumnos=cursor.fetchall()
                if not alumnos:
                    print(Fore.YELLOW+"NO HAY ALUMNOS EN LA BASE DE DATOS"+Style.RESET_ALL)
                    input("presione cualquier tecla...")
                    os.system("cls")
                    return
                print(Fore.GREEN+"--- ALUMNOS INSCRIPTOS ---"+Style.RESET_ALL)
                for alumno in alumnos:
                    print(f"{Fore.WHITE}ID:{alumno[0]} | NOMBRE:{alumno[1]} | APELLIDO:{alumno[2]}{Style.RESET_ALL}")
                
                nombre=input("INGRESE NOMBRE: ").strip().capitalize()
                cursor.execute("SELECT * FROM alumnos WHERE Nombre = ? ",(nombre,))
                alumno=cursor.fetchone()
                print(f"{alumno[0]:3}\t|{alumno[1]:}\t|{alumno[2]:20}\t|{alumno[3]:10}\t|{alumno[4]:}\t|{alumno[5]:}")

                if not alumno:
                        print(Fore.RED+"NO SE ENCONTRO ALUMNO CON ESE NOMBRE"+Style.RESET_ALL)
                        input("presione cualquier tecla...")
                        os.system("cls")
                        break
            elif opcion == "4":
                cursor.execute("SELECT * FROM alumnos")
                alumnos=cursor.fetchall()
                if not alumnos:
                    print(Fore.YELLOW+"NO HAY ALUMNOS EN LA BASE DE DATOS"+Style.RESET_ALL)
                    input("presione cualquier tecla...")
                    os.system("cls")
                    return
                columnas_db=["ID","NOMBRE","APELLIDO","EDAD","CURSO","CORREO ELECTRONICO"]
                df=pd.DataFrame(alumnos,columns=columnas_db)
                df.to_csv('datos.csv',sep=";",index=False)
                print("Exportado con exito")
                input("...")
            elif opcion == "5":
                return

            print(Fore.CYAN + "\t\t ---- CONSULTAR ALUMNO ----" + Style.RESET_ALL)
            print("1. Mostrar a todos los alumnos: " )
            print("2. Eliminar alumno: ")
            print("3. Buscar alumno: ")
            print("4. Importar Alumnos a csv")
            print("5. Atrás: ")

    except sqlite3.IntegrityError:
        print(Fore.RED+"[ERROR] El email cargado ya está registrado."+Style.RESET_ALL)

    except sqlite3.Error as e:
        print(Fore.RED+"[ERROR] En la base de datos."+Style.RESET_ALL)

    finally:
        cursor.close()


    
