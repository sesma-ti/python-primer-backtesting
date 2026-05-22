#!/usr/bin/env python
# coding: utf-8

# Horas
#  - 1.5
#  - 1
# 

# In[1]:


import pandas as pd
import numpy as np


# ## Opciones configurables

# In[2]:


class Cartera():
    capital_inicial = 10000
    capital_final = 10000
    cant_acciones = 0
    accion_nombre = 'APPLE'
    
    def __str__(self):
        return "Capital Actual: "+self.capital_final+" | Cantidad Acciones: "+self.cant_acciones


# In[3]:


class Configs():
    # Entradas / Salidas
    csv_entrada_ruta = 'test_csv/APPLE.csv'
    csv_entrada_decimal = ','
    csv_entrada_indice = ''
    
    # Técnicas
    rango_media = 3
    deltas_precio_compra = [0.015]
    deltas_precio_venta = [0.015]


# ## Constantes

# In[4]:


class Constantes():
    # Ayudas
    COL_CIERRE = 'cierre'
    COL_APERTURA = 'apertura'
    COL_MAXIMO = 'maximo'
    COL_MINIMO = 'minimo'
    
    # Señales 
    SENIAL_CV_VENTA = 'VENTA'
    SENIAL_CV_COMPRA = 'COMPRA'
    SENIAL_CAMBIO_CAMBIO = True
    SENIAL_CAMBIO_NOCAMBIO = False
    
    # Etapas del Trade
    ETAPA_TRADE_COMPRAR = 'COMPRAR'
    ETAPA_TRADE_MANTENER = 'MANTENER'
    ETAPA_TRADE_VENDER = 'VENDER'
    ETAPA_TRADE_ESPERAR = 'ESPERAR'


# ## Configurar el juego de datos

# In[5]:


dataFrame = pd.read_csv(Configs.csv_entrada_ruta, decimal=Configs.csv_entrada_decimal)

dataFrame['media_movil'] = 0
dataFrame['senial_compra_venta'] = 0
dataFrame['senial_cambio'] = 0
dataFrame['etapa_trade'] = 0
dataFrame['cant_acciones'] = 0
dataFrame['capital_final'] = 0


# ## Proceso principal

# In[6]:


class Operaciones():
    
    def __init__(self, df):
        self.dataFrame = df
    
    def media_movil(self, actual_index):
        rango = self.dataFrame.iloc[actual_index - Configs.rango_media: actual_index][Constantes.COL_CIERRE]
        return rango.mean()
    
    def senial_compra_venta(self, actual_index, media_movil):
        cierre = self.dataFrame .iloc[actual_index][Constantes.COL_CIERRE]
        prev = self.dataFrame.iloc[actual_index - 1]['senial_compra_venta']
        prev_prev = self.dataFrame.iloc[actual_index - 2]['senial_compra_venta']
        actual = ''
        if(cierre <= media_movil):
            actual = Constantes.SENIAL_CV_VENTA
        else:
            actual = Constantes.SENIAL_CV_COMPRA
        
        if(prev != actual and prev != prev_prev):
            return prev
        else:
            return actual
    
    
    #### SEGUIR ACA - Cargar 1h y 30 mins de trabajo ####
    def etapa_trade_actual(self, actual_index, senial_cv, senial_cambio):
        cot_actual = self.dataFrame.iloc[actual_index]
        precio_compra = cot_actual[Constantes.COL_APERTURA] - (cot_actual[Constantes.COL_APERTURA] * Configs.deltas_precio_compra[0])
        precio_venta = cot_actual[Constantes.COL_CIERRE]
        
        cotizo_precio_compra = (precio_compra < cot_actual[Constantes.COL_MAXIMO]) and (precio_compra > cot_actual[Constantes.COL_MINIMO])
        
        etapa_trade_actual = False
        
        if(
            senial_cv == Constantes.SENIAL_CV_COMPRA and 
            senial_cambio == Constantes.SENIAL_CAMBIO_CAMBIO and 
            cotizo_precio_compra
        ):
            etapa_trade_actual = Constantes.ETAPA_TRADE_COMPRAR
            
        elif(
            senial_cv == Constantes.SENIAL_CV_COMPRA and 
            senial_cambio == Constantes.SENIAL_CAMBIO_NOCAMBIO
        ):
            prev_etapa = self.dataFrame.iloc[actual_index - 1]['etapa_trade']
            
            if(prev_etapa == Constantes.ETAPA_TRADE_COMPRAR):
                Cartera.cant_acciones = np.round(Cartera.capital_final / precio_compra)
                Cartera.capital_final = 0
                
            etapa_trade_actual = Constantes.ETAPA_TRADE_MANTENER
            
        elif(
            Cartera.cant_acciones > 0 and
            senial_cv == Constantes.SENIAL_CV_VENTA and 
            senial_cambio == Constantes.SENIAL_CAMBIO_CAMBIO
        ):            
            etapa_trade_actual = Constantes.ETAPA_TRADE_VENDER
            
        elif(
            (Cartera.cant_acciones == 0 and
            Cartera.capital_final > 0) or
            (senial_cv == Constantes.SENIAL_CV_VENTA and 
            senial_cambio == Constantes.SENIAL_CAMBIO_NOCAMBIO) or
            not(cotizo_precio_compra)
        ):
            prev_etapa = self.dataFrame.iloc[actual_index - 1]['etapa_trade']
            if(prev_etapa == Constantes.ETAPA_TRADE_VENDER):
                aux_precio_venta = cot_actual[Constantes.COL_APERTURA] + (cot_actual[Constantes.COL_APERTURA] * Configs.deltas_precio_venta[0])
                
                if(cot_actual[Constantes.COL_MAXIMO] > aux_precio_venta or cot_actual[Constantes.COL_MINIMO] < aux_precio_venta):
                    precio_venta = aux_precio_venta
                
                Cartera.capital_final = np.round(Cartera.cant_acciones * precio_venta)
                Cartera.cant_acciones = 0
                
            etapa_trade_actual = Constantes.ETAPA_TRADE_ESPERAR
    
    
        etapa_trade_previa = self.dataFrame.iloc[actual_index - 1]['etapa_trade']

        if(etapa_trade_previa == Constantes.ETAPA_TRADE_COMPRAR):
            etapa_trade_actual = Constantes.ETAPA_TRADE_MANTENER
        elif(etapa_trade_previa == Constantes.ETAPA_TRADE_VENDER):
            etapa_trade_actual = Constantes.ETAPA_TRADE_ESPERAR
            
        
        return etapa_trade_actual
    
 
    
ops = Operaciones(dataFrame)


# In[7]:


for index, cot_actual in dataFrame.iterrows():
    
    actual_media_movil = ops.media_movil(index)
    
    actual_senial_compra_venta = ops.senial_compra_venta(index, actual_media_movil)
    
    prev_media_movil = ops.media_movil(index - 1)
    prev_senial_compra_venta = ops.senial_compra_venta(index - 1, prev_media_movil)
    
    actual_senial_cambio = Constantes.SENIAL_CAMBIO_NOCAMBIO
    
    if (actual_senial_compra_venta != prev_senial_compra_venta):
        actual_senial_cambio = Constantes.SENIAL_CAMBIO_CAMBIO
    
    actual_etapa_trade = ops.etapa_trade_actual(index, actual_senial_compra_venta, actual_senial_cambio)
    
    cot_actual['media_movil'] = actual_media_movil
    cot_actual['senial_compra_venta'] = actual_senial_compra_venta
    cot_actual['senial_cambio'] = actual_senial_cambio
    cot_actual['etapa_trade'] = actual_etapa_trade
    cot_actual['cant_acciones'] = Cartera.cant_acciones
    cot_actual['capital_final'] = Cartera.capital_final
    
    dataFrame.iloc[index] = cot_actual
    
    
dataFrame['variacion_precio_compra'] = Configs.delta_precio_compra[0]
dataFrame['variacion_precio_venta'] = Configs.delta_precio_venta[0]
dataFrame['accion'] = Cartera.accion_nombre
    
dataFrame.to_csv(Cartera.accion_nombre + '.backtesting.csv')
    

"""
# In[ ]:


dataFrame.iloc[15:45]


# ## Inspección

# In[ ]:


dataFrame.head()


# In[ ]:


dataFrame.tail()


# In[ ]:


dataFrame.describe()


# In[ ]:


dataFrame.corr()


# In[ ]:


dataFrame.axes


# In[ ]:


dataFrame.shape


# In[ ]:
"""