"""
Este modulo crea cuatro tipos de graficas reportando:
MGW_Health
MGW_CPU use
"""
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

def omgw_graficas_health( Report_mgw_health, mgw_report, oMGW ):
    """
    Esta funcion guarda en file el reporte  para el MSS especifico del dataset Report_MSS entregado
    """
    Report_mgw = Report_mgw_health
    # Transformando a tiempo Unix
    Report_mgw['PERIOD_START_TIME'] = pd.to_datetime(Report_mgw['PERIOD_START_TIME'], origin='unix')
    # Seleccionando la informacion del MSS especificado
    print("Dataset Ingresado   : ",Report_mgw.shape)
    Report_mgw = Report_mgw.loc[Report_mgw['OMGW name']==oMGW]
    print("Dataset Seleccionado: ",Report_mgw.shape) #    print(Report_MSS)


    Report_mgw= Report_mgw.groupby(['PERIOD_START_TIME']).sum()

    #Ploteo
    plt.figure(figsize=(14,6))
    sns.lineplot(x='PERIOD_START_TIME', y=mgw_report,  data=Report_mgw ) #, palette="ocean")#, hue="CC Id")
    plt.grid()
    actividad = oMGW + "__" + mgw_report.replace(" ","_")
    plt.title(actividad)
    print(f"Grabando reporte    :  {actividad}")
    plt.savefig(actividad)

def Reporte_oMGW_Health(Report_MGW_Health, MGW):
    mss_reports=['avg_dsp_load',
                 'Avg conn cap lic usage ratio',
                 'Avg IP WCDMA conn cap lic usag',
                 'Avg Nb-IP conn cap lic usage',
                 'Avg Mb-IP conn cap lic usage',
                 'Avg Ater conn cap lic usage',
                 'Avg EC cap lic usage ratio',
                 'Avg AoIP port cap lic usage ratio',
                 'Simult contexts',
                 'sign_msg_s_direction',
                 'Avg OMGW port cap lic usg rt'
                 ]
    for report in mss_reports:
        omgw_graficas_health( Report_MGW_Health, report, MGW )

def omgw_graficas_cpu( Report_oMGW_CPU, mgw_report, oMGW ):
    """
    Esta funcion guarda en file el reporte  para el MSS especifico del dataset Report_MSS entregado
    """
    Report_mgw = Report_oMGW_CPU
    # Transformando a tiempo Unix
    Report_mgw['PERIOD_START_TIME'] = pd.to_datetime(Report_mgw['PERIOD_START_TIME'], origin='unix')
    # Seleccionando la informacion del MSS especificado
    print("Dataset Ingresado   : ",Report_mgw.shape)
    Report_mgw = Report_mgw.loc[Report_mgw['OMGW name']==oMGW]

    Report_mgw= Report_mgw.groupby(['PERIOD_START_TIME']).sum()

    #Ploteo
    plt.figure(figsize=(14,6))
    sns.lineplot(x='PERIOD_START_TIME', y=mgw_report,  data=Report_mgw ) #, palette="ocean")#, hue="CC Id")
    plt.grid()
    actividad = oMGW + "__" + mgw_report.replace(" ","_")
    plt.title(actividad)
    print(f"Grabando reporte    :  {actividad}")
    plt.savefig(actividad)

def Reporte_oMGW_CPU(Report_MGW_CPU, oMGW):
    mss_reports=['AVG_CPU_LOAD (m2007c0005)'
                 ]
    for report in mss_reports:
        omgw_graficas_cpu( Report_MGW_CPU, report, oMGW )
