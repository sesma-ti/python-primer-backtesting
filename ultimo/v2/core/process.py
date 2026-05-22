import numpy as np
import pandas as pd

from .context import Context
from .operations import Operations
from .hooks import HookHandler, InicioBacktestingHook, InicioProcesoCotizacionActualHook, FinBacktestingHook, FinProcesoCotizacionActualHook, ExportarHook

class Process():
    
    def __init__(self, opciones = {}):
        # Objetos necesarios
        self.__globales__ = Context()
        self.__dataFrame__ = pd.DataFrame()
        self.__operations__ = False
        self.__hooks__ = HookHandler()

        # Opciones de Cartera
        self.__globales__.capital_inicial = opciones.get('capital_inicial')
        self.__globales__.capital_final = opciones.get('capital_inicial')
        self.__globales__.capital_final_ideal = opciones.get('capital_inicial')
        self.__globales__.cant_acciones = 0
        self.__globales__.nombre_accion = opciones.get('nombre_accion')

        # Opciones de salida
        self.__globales__.csv_salida_directorio = opciones.get('directorio_salida')

        # Opciones del proceso
        self.__globales__.rango_media = opciones.get('rango_media')
        self.__globales__.deltas_precio_compra = opciones.get('deltas_precio_compra')
        self.__globales__.deltas_precio_venta = opciones.get('deltas_precio_venta')
        self.__globales__.cant_decimales = opciones.get('cant_decimales')

        # Nombres de las columnas
        self.__globales__.COL_APERTURA = opciones.get('columnas').get('apertura')
        self.__globales__.COL_CIERRE = opciones.get('columnas').get('cierre')
        self.__globales__.COL_MAXIMO = opciones.get('columnas').get('maximo')
        self.__globales__.COL_MINIMO = opciones.get('columnas').get('minimo')


    def on(self, hook_type, callback):
        self.__hooks__.addHookCallback(hook_type, callback)
        return self


    def config_input(self, source):
        self.__dataFrame__ = source
        return self


    def start(self):
            
        self.__operations__ = Operations(self.__dataFrame__, self.__globales__, self.__hooks__)
        
        
        self.__dataFrame__[self.__globales__.COL_APERTURA] = self.__dataFrame__[self.__globales__.COL_APERTURA].round(decimals=self.__globales__.cant_decimales)
        self.__dataFrame__[self.__globales__.COL_CIERRE] = self.__dataFrame__[self.__globales__.COL_CIERRE].round(decimals=self.__globales__.cant_decimales)
        self.__dataFrame__[self.__globales__.COL_MAXIMO] = self.__dataFrame__[self.__globales__.COL_MAXIMO].round(decimals=self.__globales__.cant_decimales)
        self.__dataFrame__[self.__globales__.COL_MINIMO] = self.__dataFrame__[self.__globales__.COL_MINIMO].round(decimals=self.__globales__.cant_decimales)
        
        self.__dataFrame__['media_movil'] = 0
        self.__dataFrame__['senial_compra_venta'] = 0
        self.__dataFrame__['senial_cambio'] = 0
        self.__dataFrame__['etapa_trade'] = 0
        self.__dataFrame__['precio_compra'] = 0
        self.__dataFrame__['precio_venta'] = 0
        self.__dataFrame__['cant_acciones'] = 0
        self.__dataFrame__['capital_final'] = 0
        self.__dataFrame__['cant_acciones_ideal'] = 0
        self.__dataFrame__['capital_final_ideal'] = 0

        self.__hooks__.dispatch(InicioBacktestingHook(
            contexto=self.__globales__,
            dataframe=self.__dataFrame__,
            operaciones=self.__operations__
        ))
        
        recorridos = 0
        for index, cot_actual in self.__dataFrame__.iterrows():
            
            if(recorridos <= self.__globales__.rango_media):
                recorridos = recorridos + 1
            else:
                self.__hooks__.dispatch(InicioProcesoCotizacionActualHook(index, cot_actual))

                actual_media_movil = self.__operations__.media_movil(index)
                
                actual_senial_compra_venta = self.__operations__.senial_compra_venta(index, actual_media_movil)
                
                prev_media_movil = self.__operations__.media_movil(index - 1)
                prev_senial_compra_venta = self.__operations__.senial_compra_venta(index - 1, prev_media_movil)
                
                actual_senial_cambio = self.__globales__.SENIAL_CAMBIO_NOCAMBIO
                
                if (actual_senial_compra_venta != prev_senial_compra_venta):
                    actual_senial_cambio = self.__globales__.SENIAL_CAMBIO_CAMBIO
                
                actual_etapa_trade = self.__operations__.etapa_trade_actual(index, actual_senial_compra_venta, actual_senial_cambio)
                
                cot_actual['media_movil'] = np.round(actual_media_movil, decimals=self.__globales__.cant_decimales)
                cot_actual['senial_compra_venta'] = actual_senial_compra_venta
                cot_actual['senial_cambio'] = actual_senial_cambio
                cot_actual['etapa_trade'] = actual_etapa_trade[0]
                cot_actual['precio_compra'] = actual_etapa_trade[1] 
                cot_actual['precio_venta'] = actual_etapa_trade[2]
                cot_actual['cant_acciones'] = self.__globales__.cant_acciones
                cot_actual['capital_final'] = self.__globales__.capital_final
                cot_actual['cant_acciones_ideal'] = self.__globales__.cant_acciones_ideal
                cot_actual['capital_final_ideal'] = self.__globales__.capital_final_ideal
                
                self.__dataFrame__.iloc[index] = cot_actual

                self.__hooks__.dispatch(FinProcesoCotizacionActualHook(cot_actual))
            
        self.__dataFrame__['variacion_precio_compra'] = str(self.__globales__.deltas_precio_compra[0])
        self.__dataFrame__['variacion_precio_venta'] = str(self.__globales__.deltas_precio_venta[0])
        self.__dataFrame__['accion'] = self.__globales__.nombre_accion
        
        self.__hooks__.dispatch(FinBacktestingHook(self.__dataFrame__, self.__globales__))

        return self
    
    
    def export(self):
        base_path = self.__globales__.csv_salida_directorio+self.__globales__.nombre_accion
        self.__hooks__.dispatch(ExportarHook(base_path, self.__dataFrame__))

        return self
