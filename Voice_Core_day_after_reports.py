import numpy as np
import pandas as pd
import os
import seaborn as sns
from code.reportes_MSS import Reporte_MSS_Health, Reporte_MSS_CC_Health, Reporte_MSS_CPU_Health,Reporte_MSS_CGR_Health
from code.reportes_MGW import Reporte_oMGW_Health, Reporte_oMGW_CPU

def listado_files(data)-> list:
    """Se genera una lista de archivos CSV para MSS/oMGW"""
    print("CSV ubicados en directorio: ",data)
    files = [ files for files in os.listdir(data) if files.endswith(".csv") ]
    files.sort()
    print("\nListado de archivos CSV Completado...")
    print(" * Los archivos CSV a usar son:\n",files)
    return files

def crear_objetos(files:list) -> object:
    """Se crea un arreglo Numpy de objetos"""
    objetos_ = np.array( files, dtype="object" )
    print("\nSe crean los objetos NumPy desde posicion 0 an adelante:\n",objetos_ )
    return objetos_

def cargar_files_n_objetos(arreglo_objetos,data):
    """
    Se proceden a cargar los DataFrames pandas en las posiciones Objeto NumPy
    """

    x=0
    for file in arreglo_objetos:
        file = data +  "/" +file
        arreglo_objetos[x] = pd.read_csv(file,delimiter=";")
        #print(f"Posicion {x} con DataFrame: {file}  ")
        x+=1
    print("\nSe han cargado los files...")
    return arreglo_objetos

def seleccion_reporte(files, opcion_):
    print("\nReportes disponibles: Pos 0 en adelante\n",files)
    for file in files:
        if file == opcion_:
            return files.index(opcion_)

def reportes_MSS(MSS):
    files = listado_files("data")
    arreglo_objetos = crear_objetos(files)
    base_consultas =  cargar_files_n_objetos(arreglo_objetos,"data")
    dir_antes =os.getcwd()
    if os.path.isdir(MSS):
        print(f"\n# Directorio {MSS} existente")
        os.chdir(MSS)
    else:
        print(f"\n# Creando directorio: {MSS}")
        os.mkdir(MSS)
        os.chdir(MSS)

    # Reportes MSS Health
    num = seleccion_reporte(files, 'Report_MSS_Health.csv')
    print("\nEl reporte se cargara desde el Objeto: ",num)
    Report_MSS = base_consultas[num]
    Reporte_MSS_Health(Report_MSS, MSS)

    # Reportes MSS CC Health
    num = seleccion_reporte(files, 'Report_MSS_CC_Health.csv')
    print("\nEl reporte se cargara desde el Objeto: ",num)
    Report_MSS_CC = base_consultas[num]
    Reporte_MSS_CC_Health(Report_MSS_CC, MSS)

    # Reportes MSS CPU Health
    num = seleccion_reporte(files, 'Report_MSS_CPU_Health.csv')
    print("\nEl reporte se cargara desde el Objeto: ",num)
    Report_MSS_CPU = base_consultas[num]
    Reporte_MSS_CPU_Health(Report_MSS_CPU, MSS)

    # Reportes MSS CGR Health
    num = seleccion_reporte(files, 'Report_MSS_Health_CGR.csv')
    print("\nEl reporte se cargara desde el Objeto: ",num)
    Report_MSS_CGR = base_consultas[num]
    Reporte_MSS_CGR_Health(Report_MSS_CGR, MSS)

    os.chdir(dir_antes)

def reportes_MGW(MGW):
    files = listado_files("data")
    arreglo_objetos = crear_objetos(files)
    base_consultas =  cargar_files_n_objetos(arreglo_objetos,"data")
    # Directorios
    dir_antes =os.getcwd()
    if os.path.isdir(MGW):
        print(f"Directorio {MSS} existente")
        os.chdir(MSS)
    else:
        print(f"Creando directorio: {MGW}")
        os.mkdir(MGW)
        os.chdir(MGW)
    # Reportes oMGW Health
    num = seleccion_reporte(files, 'Report_Health_OMGW.csv')
    print("\nEl reporte se cargara desde el Objeto: ",num)
    Report_MGW_Health = base_consultas[num]
    Reporte_oMGW_Health(Report_MGW_Health, MGW)

    # Reportes oMGW CPU
    num = seleccion_reporte(files, 'Report_OMGW_CPU_Health.csv')
    print("\nEl reporte se cargara desde el Objeto: ",num)
    Report_MGW_CPU = base_consultas[num]
    Reporte_oMGW_CPU(Report_MGW_CPU, MGW)

    os.chdir(dir_antes)

if __name__ == "__main__":
    os.system("clear")
    MSS = input("Ingrese MSS: ")
    MGW = input("Ingrese oMGW: ")
    MSS = "MSSTRI02"
    MGW = "MGWARA03"
    reportes_MSS(MSS)
    reportes_MGW(MGW)
    print("\n\nFinal exitoso!!")
