#!/usr/bin/env python
# coding: utf-8

# # Backtesting (v.0605)

# In[1]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


# ## Configurables

# In[2]:


opt_rango_media = 3
opt_csv_entrada = {
    'ruta': '../recursos/APPLE.csv',
    'decimal': ',',
    'indice': ''
}
opt_ruta_csv_salida = "APPLE.reporte.csv"
cantidad_ordenes_compra = 1
cantidad_ordenes_venta = 1
deltas_precio_compra = [0.5]
deltas_precio_venta = [0.5]
pd.set_option('display.max_rows', 50)

cant_acciones = 20
capital_inicial = 100000


# ## Constantes del código

# In[3]:


COL_CIERRE = 'cierre'

SENIAL_CV_VENTA = "VENTA"
SENIAL_CV_COMPRA = "COMPRA"

ETAPA_TRADE_COMPRA = { 'no': 1, 'nombre': 'COMPRAR' }
ETAPA_TRADE_MANTENER = { 'no': 2, 'nombre': 'MANTENER POSICION' }
ETAPA_TRADE_VENDER = {'no': 3, 'nombre': 'VENDER' }
ETAPA_TRADE_ESPERAR = { 'no': 4, 'nombre': 'ESPERAR POSICION' }


# ## Inspección

# ### Carga del CSV de entrada

# In[4]:


source = pd.read_csv(opt_csv_entrada.get('ruta'), decimal=opt_csv_entrada.get('decimal'))


# ### Análisis básico de la entrada

# In[5]:


# Primeras filas
source.head()


# In[6]:


# Últimas filas
source.tail()


# In[7]:


# Forma (filas x columnas)
source.shape


# In[8]:


# Índices
source.index


# In[9]:


# Ejes
source.axes


# In[10]:


# Estrucutra de tipos de datos
source.info()


# ### Estadísiticas básicas

# In[11]:


# Estadísticas generales
source.describe()


# In[12]:


# Tabla de correlaciones
source.corr()


# ## Procesamiento

# ### Cambio de estructura

# In[13]:


# Agregar las columnas del reporte
source['media_movil'] = 0
source['senial_compra_venta'] = 0
source['senial_cambio'] = 0
source['etapa_trade'] = "-"
source['siguiente_etapa'] = False # Sobreescribir explicitamente la siguiente etapa
source['ORDEN'] = ""


# ### Operaciones

# In[14]:


# Media Movil Simple en un rango de datos
def operacion_media_movil(rango):
    return rango.mean()


# In[15]:


# Señal de Compra Venta
def operacion_senial_cv(cierre, media_movil):
    if(cierre <= media_movil):
        return SENIAL_CV_VENTA
    else:
        return SENIAL_CV_COMPRA


# In[16]:


# Señal de Cambio
def operacion_senial_cambio(senial_cv, senial_cv_previa):
    return senial_cv != senial_cv_previa


# In[17]:


# Etapa del Trade actual (Procura mantener la etapa actual un día si se dan cambios de día en día -falsas señales-)
"""
Hay que trabajar acá fundamentalemente
¿Qué pasa cuando no cumple con ninguna condición? ¿Hay una "etapa por defecto"?
¿CUANDO se compra, vende, espera, etc. etc.?
"""
def operacion_obtener_etapa_trade(senial_cv, senial_cambio, etapa_previa, etapa_previa_previa, previo_siguiente_etapa = False):
    etapa_actual = ETAPA_TRADE_ESPERAR # ETAPA POR DEFECTO
    if(senial_cv == SENIAL_CV_COMPRA and senial_cambio):
        etapa_actual = ETAPA_TRADE_COMPRA
    elif(etapa_previa == ETAPA_TRADE_COMPRA and senial_cv == SENIAL_CV_COMPRA and not(senial_cambio)):
        etapa_actual = ETAPA_TRADE_ESPERAR
    elif(senial_cv == SENIAL_CV_VENTA and senial_cambio):
        etapa_actual = ETAPA_TRADE_VENDER
    elif(etapa_previa == ETAPA_TRADE_VENDER and senial_cv == SENIAL_CV_VENTA and not(senial_cambio)):
        etapa_actual = ETAPA_TRADE_ESPERAR
    
    if(etapa_actual != etapa_previa and etapa_previa != etapa_previa_previa):
        etapa_actual = etapa_previa
    
    if(previo_siguiente_etapa != False):
        etapa_actual = previo_siguiente_etapa
    
    return etapa_actual


# In[18]:


"""
Esta parte del código está optimizada y desglosada.
Primero se declaran cuatro "handlers" o manejadores de
cada etapa del trade.
Luego, en la operación central, se utilizan los handlers
para procesar el trade actual
"""
def compraHandler(cot):
    cot['siguiente_etapa'] = ETAPA_TRADE_COMPRA
    return "COMPRAME UNA BIRRA"

def mantenerHandler(cot):
    return "TENES ACCIONES Y NO PLATA"

def ventaHandler(cot):
    return "VENDE LA FAFA"

def esperarHandler(cot):
    return "TENES PLATA Y NO ACCIONES"

def operacion_definir_orden(etapa_trade, cot_actual):
    etapasHandlers = {
        'COMPRAR': compraHandler,
        'MANTENER POSICION': mantenerHandler,
        'VENDER': ventaHandler,
        'ESPERAR POSICION': esperarHandler,
    }
    
    handlerActual = etapasHandlers.get(etapa_trade.get('nombre'))
    
    if(handlerActual == False):
        return False
    else:
        return handlerActual(cot_actual)
    


# ### Rellenar las columnas del reporte por cotización

# In[19]:


def procesar_cotizacion(cot_actual):
       
    pos_actual = cot_actual.name
    
    # Saltar los primeros registros
    if(pos_actual <= opt_rango_media):
        return cot_actual
    
    """
    Calcular la media movil
    Parámetros: previos (opcional) - Permite dar saltos para atras
    """
    calc_media_movil = lambda previos=0 : operacion_media_movil(source.iloc[ pos_actual - 3 - previos: pos_actual - previos ][COL_CIERRE])
    media_movil_actual = calc_media_movil()
    
    """
    Obtener la Señal de Compra/Venta
    Parámetros: previos (opcional) - Permite dar saltos para atrás
    """
    calc_senial_cv = lambda previos=0 : operacion_senial_cv(source.iloc[pos_actual - previos][COL_CIERRE], calc_media_movil(previos))
    senial_cv_actual = calc_senial_cv()
    
    """
    Obtener la Señal de Cambio
    """
    senial_cv_previa = calc_senial_cv(1)
    senial_cambio = operacion_senial_cambio(senial_cv_actual, senial_cv_previa)
    
    """
    Obtener la etapa del trade actual
    """
    siguiente_etapa = source.iloc[pos_actual - 1].siguiente_etapa
    etapa_trade_previa_previa = source.iloc[pos_actual - 2].etapa_trade
    etapa_trade_previa = source.iloc[pos_actual - 1].etapa_trade
    etapa_trade_actual = operacion_obtener_etapa_trade(senial_cv_actual, senial_cambio, etapa_trade_previa, etapa_trade_previa_previa, siguiente_etapa)
    
    """
    Obtener la orden actual
    """
    orden_actual = operacion_definir_orden(etapa_trade_actual, cot_actual)
    
    """
    Generar los datos del reporte
    """
    cot_actual['media_movil'] = media_movil_actual
    cot_actual['senial_compra_venta'] = senial_cv_actual
    cot_actual['senial_cambio'] = senial_cambio
    cot_actual['etapa_trade'] = etapa_trade_actual.get('nombre')
    cot_actual['ORDEN'] = orden_actual
    
    return cot_actual
    
source = source.apply(procesar_cotizacion, axis=1)


# In[20]:


source.head(50)


# In[ ]:





# ## Salida

# ### Gráficos

# In[23]:


source.loc[:, ['cierre', 'media_movil']].plot(figsize=(15, 8))
plt.show()


# ### Exportar a CSV

# In[22]:


source.to_csv(opt_ruta_csv_salida)


# In[ ]:




