from sql3 import *
from funciones_Del_Menu import *

database='instituto.db'
conexion = crear_Conexion(database)
crear_Tabla(conexion)
menu(conexion)

