
"""
Este modulo crea cuatro tipos de graficas reportando:
MSS_Health
MSS_Clear Codes
MSS_CPU use
MSS CGR
"""
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

def mss_health_graficas( Report_MSS, mss_report, MSS )-> None:
    print("Reporte a trabajar: ",mss_report)
    # Transformando a tiempo Unix
    Report_MSS['PERIOD_START_TIME'] = pd.to_datetime(Report_MSS['PERIOD_START_TIME'], origin='unix') #print(Report_MSS.info())
    # Seleccionando la informacion del MSS especificado
    print("Dataset Ingresado   : ",Report_MSS.shape)
    Report_MSS = Report_MSS.loc[Report_MSS['MSC name']==MSS]
    print("Dataset Seleccionado: ",Report_MSS.shape) #    print(Report_MSS)
    # Agrupando por horas
    Report_MSS= Report_MSS.groupby(['PERIOD_START_TIME']).sum()
    #Ploteo
    plt.figure(figsize=(14,6))
    if mss_report == 'SMS MO success ratio':
        sns.lineplot( x='PERIOD_START_TIME', y= mss_report, data=Report_MSS, color="b", marker="o",label='SMS MO success ratio')
        sns.lineplot( x='PERIOD_START_TIME', y='SMS MT success ratio', data=Report_MSS, color="r", marker="o",label='SMS MO success ratio')
        plt.legend()
    elif mss_report == 'Successful outgoing inter-MSC HO (2G + 3G + I-HSPA)':
        sns.lineplot( x='PERIOD_START_TIME', y= mss_report, data=Report_MSS, color="b", marker="o", label='Successful outgoing inter-MSC HO')
        sns.lineplot( x='PERIOD_START_TIME', y= 'Unsuccessful outgoing inter-MSC HO (2G + 3G + I-HSPA)', data=Report_MSS, color="r", marker="o", label='Unsuccessful outgoing inter-MSC HO')
        plt.legend()
    else:
        sns.lineplot(x='PERIOD_START_TIME', y=mss_report,  data=Report_MSS )
    plt.grid()
    actividad = MSS + "__" + mss_report.replace(" ","_")
    plt.title(actividad)
    print(f"Grabando reporte    :  {actividad}")
    plt.savefig(actividad)
    plt.close()

def Reporte_MSS_Health(Report_MSS, MSS):
    mss_reports=['Average number of simultaneous calls in MSC',
                 'Tech succ calls rto','SMS MO success ratio',
                 'Megaco trans SR in req',
                 'BHCA wSIP calls HO cases',
                 'HO SR',
                 'MT CSFB Att',
                 'MT CSFB succ time',
                 'MT CSFB SR',
                 'Inter-MSC HO success ratio (GSM + UMTS)',
                 'Setup success ratio',
                 'Successful incoming inter-MSC HO (2G + 3G + I-HSPA)',
                 'Successful outgoing inter-MSC HO (2G + 3G + I-HSPA)',
                 'Drop calls ratio','Paging success ratio (CS + PS + Alter + MS search)',
                 'EPS Paging SR',
                 'EPS Voice Paging SR', 'LU SR'
                 ]
    for report in mss_reports:
        mss_health_graficas( Report_MSS, report, MSS )

def mss_graficas_cc( Report_MSS_CC, mss_report, MSS ):
    """
    Esta funcion guarda en file el reporte  para el MSS especifico del dataset Report_MSS entregado
    """
    Report_MSS = Report_MSS_CC
    # Transformando a tiempo Unix
    Report_MSS['PERIOD_START_TIME'] = pd.to_datetime(Report_MSS['PERIOD_START_TIME'], origin='unix')
    # Seleccionando la informacion del MSS especificado
    print("Dataset Ingresado   : ",Report_MSS.shape)
    Report_MSS = Report_MSS.loc[Report_MSS['MSC name']==MSS]
    print("Dataset Seleccionado: ",Report_MSS.shape) #    print(Report_MSS)

    # Agrupando por horas
    Report_MSS= Report_MSS.groupby(['PERIOD_START_TIME']).sum()

    #Ploteo
    plt.figure(figsize=(12,6))
    sns.lineplot(x='PERIOD_START_TIME', y=mss_report, data=Report_MSS)#, palette="ocean")#, hue="CC Id")
    plt.grid()
    actividad = MSS + "__" + mss_report.replace(" ","_")
    plt.title(actividad)
    print(f"Grabando reporte    :  {actividad}")
    plt.savefig(actividad)
    plt.close()

def Reporte_MSS_CC_Health(Report_MSS_CC, MSS):
    mss_reports=['Calls ending with clear code in speech phase',
              'Calls ending with clear code in ring phase',
              'Calls ending with clear code in signalling phase'
                 ]
    for report in mss_reports:
        mss_graficas_cc( Report_MSS_CC, report, MSS )

def mss_graficas_cpu( Report_MSS_cpu, mss_report, MSS ):
    """
    Esta funcion guarda en file el reporte  para el MSS especifico del dataset Report_MSS entregado
    """
    Report_MSS = Report_MSS_cpu
    # Transformando a tiempo Unix
    Report_MSS['PERIOD_START_TIME'] = pd.to_datetime(Report_MSS['PERIOD_START_TIME'], origin='unix')
    # Seleccionando la informacion del MSS especificado
    print("Dataset Ingresado   : ",Report_MSS.shape)
    Report_MSS = Report_MSS.loc[Report_MSS['MSC name']==MSS]
    print("Dataset Seleccionado: ",Report_MSS.shape) #    print(Report_MSS)

    # Agrupando por horas
    Report_MSS= Report_MSS.groupby(['PERIOD_START_TIME']).sum()

    #Ploteo
    plt.figure(figsize=(14,6))
    sns.lineplot(x='PERIOD_START_TIME', y=mss_report,  data=Report_MSS ) #, palette="ocean")#, hue="CC Id")
    plt.grid()
    actividad = MSS + "__" + mss_report.replace(" ","_")
    plt.title(actividad)
    print(f"Grabando reporte    :  {actividad}")
    plt.savefig(actividad)

def Reporte_MSS_CPU_Health(Report_MSS_CPU, MSS):
    mss_reports=['Computer unit average load ratio',
                 'CPU peak load'
                 ]
    for report in mss_reports:
        mss_graficas_cpu( Report_MSS_CPU, report, MSS )

def mss_graficas_cgr( Report_MSS_CGR, mss_report, MSS ):
    """
    Esta funcion guarda en file el reporte  para el MSS especifico del dataset Report_MSS entregado
    """
    Report_MSS = Report_MSS_CGR
    # Transformando a tiempo Unix
    Report_MSS['PERIOD_START_TIME'] = pd.to_datetime(Report_MSS['PERIOD_START_TIME'], origin='unix')
    # Seleccionando la informacion del MSS especificado
    print("Dataset Ingresado   : ",Report_MSS.shape)
    Report_MSS = Report_MSS.loc[Report_MSS['MSC name']==MSS]
    print("Dataset Seleccionado: ",Report_MSS.shape) #    print(Report_MSS)

    # Agrupando por horas
    Report_MSS= Report_MSS.groupby(['PERIOD_START_TIME']).sum()

    #Ploteo
    plt.figure(figsize=(14,6))
    sns.lineplot(x='PERIOD_START_TIME', y=mss_report,  data=Report_MSS ) #, palette="ocean")#, hue="CC Id")
    plt.grid()
    actividad = MSS + "__" + mss_report.replace(" ","_")
    plt.title(actividad)
    print(f"Grabando reporte    :  {actividad}")
    plt.savefig(actividad)

def Reporte_MSS_CGR_Health(Report_MSS_CGR, MSS):
    mss_reports=['CGRCGROUP_ERLANGS_OUT_x_100 (M16B2C25)',
                 'CGRCGROUP_ERLANGS_IN_x_100 (M16B2C24)',
                 'CGRCGROUP_NOF_CIRCUITS (M16B2C3)'
                 ]
    for report in mss_reports:
        mss_graficas_cpu( Report_MSS_CGR, report, MSS )
