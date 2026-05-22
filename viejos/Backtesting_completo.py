#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sat May 15 11:52:58 2021

@author: sebas
"""

import pandas as pd
import numpy as np

### Librerias de GUI
import tkinter as tk
import tkinter.filedialog as fd
from pathlib import Path
### Librerias de GUI


"""
BACKTESTING
"""
class BacktestingGlobals():
    # Económicas
    capital_inicial = 0
    capital_final = 0
    cant_acciones = 0
    nombre_accion = ''

    # Entradas / Salidas
    csv_entrada_ruta = ''
    csv_entrada_decimal = ''
    csv_entrada_indice = ''
    csv_salida_directorio = ''
    
    # Técnicas
    rango_media = 3
    deltas_precio_compra = []
    deltas_precio_venta = []
    
    # Nombres de columnas
    COL_CIERRE = ''
    COL_APERTURA = ''
    COL_MAXIMO = ''
    COL_MINIMO = ''
    
    # Constantes de Señales 
    SENIAL_CV_VENTA = 'VENTA'
    SENIAL_CV_COMPRA = 'COMPRA'
    SENIAL_CAMBIO_CAMBIO = True
    SENIAL_CAMBIO_NOCAMBIO = False
    
    # Constantes de Etapas del Trade
    ETAPA_TRADE_COMPRAR = 'COMPRAR'
    ETAPA_TRADE_MANTENER = 'MANTENER'
    ETAPA_TRADE_VENDER = 'VENDER'
    ETAPA_TRADE_ESPERAR = 'ESPERAR'
    
    # Auxiliares
    capital_final_previo = 0

class BacktestingOperations():
   def __init__(self, df, globales, stats):
        self.dataFrame = df
        self.globales = globales
        self.stats = stats
    
   def media_movil(self, actual_index):
        rango = self.dataFrame.iloc[actual_index - self.globales.rango_media: actual_index][self.globales.COL_CIERRE]
        return rango.mean()
    
   def senial_compra_venta(self, actual_index, media_movil):
        cierre = self.dataFrame .iloc[actual_index][self.globales.COL_CIERRE]
        prev = self.dataFrame.iloc[actual_index - 1]['senial_compra_venta']
        prev_prev = self.dataFrame.iloc[actual_index - 2]['senial_compra_venta']
        actual = ''
        if(cierre <= media_movil):
            actual = self.globales.SENIAL_CV_VENTA
        else:
            actual = self.globales.SENIAL_CV_COMPRA
        
        if(prev != actual and prev != prev_prev):
            return prev
        else:
            if(actual == self.globales.SENIAL_CV_COMPRA):
                self.stats.cant_senial_compra += 1
                
            return actual
    
    
   def etapa_trade_actual(self, actual_index, senial_cv, senial_cambio):
        cot_actual = self.dataFrame.iloc[actual_index]
        precio_compra = cot_actual[self.globales.COL_APERTURA] - (cot_actual[self.globales.COL_APERTURA] * self.globales.deltas_precio_compra[0])
        precio_venta = cot_actual[self.globales.COL_CIERRE]
        
        cotizo_precio_compra = (precio_compra < cot_actual[self.globales.COL_MAXIMO]) and (precio_compra > cot_actual[self.globales.COL_MINIMO])
        
        etapa_trade_actual = False
        
        
        if(cotizo_precio_compra):
            self.stats.cant_veces_que_cotizo += 1
        
        if(
            senial_cv == self.globales.SENIAL_CV_COMPRA and 
            senial_cambio == self.globales.SENIAL_CAMBIO_CAMBIO and 
            cotizo_precio_compra
        ):
            etapa_trade_actual = self.globales.ETAPA_TRADE_COMPRAR    
                                
        elif(
            senial_cv == self.globales.SENIAL_CV_COMPRA and 
            senial_cambio == self.globales.SENIAL_CAMBIO_NOCAMBIO
        ):
            prev_etapa = self.dataFrame.iloc[actual_index - 1]['etapa_trade']
            
            if(prev_etapa == self.globales.ETAPA_TRADE_COMPRAR):
                self.globales.cant_acciones = np.round(self.globales.capital_final / precio_compra)
                self.globales.capital_final = 0
                
            etapa_trade_actual = self.globales.ETAPA_TRADE_MANTENER
            
        elif(
            self.globales.cant_acciones > 0 and
            senial_cv == self.globales.SENIAL_CV_VENTA and 
            senial_cambio == self.globales.SENIAL_CAMBIO_CAMBIO
        ):            
            etapa_trade_actual = self.globales.ETAPA_TRADE_VENDER
            
            
        elif(
            (self.globales.cant_acciones == 0 and
            self.globales.capital_final > 0) or
            (senial_cv == self.globales.SENIAL_CV_VENTA and 
            senial_cambio == self.globales.SENIAL_CAMBIO_NOCAMBIO) or
            not(cotizo_precio_compra)
        ):
            prev_etapa = self.dataFrame.iloc[actual_index - 1]['etapa_trade']
            if(prev_etapa == self.globales.ETAPA_TRADE_VENDER):
                aux_precio_venta = cot_actual[self.globales.COL_APERTURA] + (cot_actual[self.globales.COL_APERTURA] * self.globales.deltas_precio_venta[0])
                
                if(cot_actual[self.globales.COL_MAXIMO] > aux_precio_venta or cot_actual[self.globales.COL_MINIMO] < aux_precio_venta):
                    precio_venta = aux_precio_venta
            
                self.globales.capital_final = np.round(self.globales.cant_acciones * precio_venta)
                self.globales.cant_acciones = 0
                
                
                
            etapa_trade_actual = self.globales.ETAPA_TRADE_ESPERAR
            self.stats.cant_dias_en_espera += 1
    
    
        etapa_trade_previa = self.dataFrame.iloc[actual_index - 1]['etapa_trade']
        
        if(etapa_trade_previa == self.globales.ETAPA_TRADE_COMPRAR):
            etapa_trade_actual = self.globales.ETAPA_TRADE_MANTENER
        elif(etapa_trade_previa == self.globales.ETAPA_TRADE_VENDER):
            etapa_trade_actual = self.globales.ETAPA_TRADE_ESPERAR
        
        return [
            etapa_trade_actual,
            precio_compra,
            precio_venta
        ]

class BacktestingStats():
    
    capital_inicial = 0
    capital_final = 0
    cant_trades_positivos = 0
    porc_trades_positivos = 0
    cant_trades_negativos = 0
    porc_trades_negativos = 0
    mayor_ganancia = 0
    mayor_perdida = 0
    porc_mayor_ganancia = 0
    porc_mayor_perdida = 0
    variacion_anual_capital = 0
    cant_senial_compra = 0
    cant_senial_compra = 0
    cant_veces_que_cotizo = 0
    cant_dias_en_espera = 0
    promedio_anual_ganancia = 0
    
    def toDataFrame(self):
        stats_df = pd.DataFrame()
        
        stats_df['capital_inicial'] = [self.capital_inicial]
        stats_df['capital_final'] = [self.capital_final]
        stats_df['cant_trades_positivos'] = [self.cant_trades_positivos]
        stats_df['porc_trades_positivos'] = [self.porc_trades_positivos]
        stats_df['cant_trades_negativos'] = [self.cant_trades_negativos]
        stats_df['porc_trades_negativos'] = [self.porc_trades_negativos]
        stats_df['mayor_ganancia'] = [self.mayor_ganancia]
        stats_df['mayor_perdida'] = [self.mayor_perdida]
        stats_df['porc_mayor_ganancia'] = [self.porc_mayor_ganancia]
        stats_df['porc_mayor_perdida'] = [self.porc_mayor_perdida]
        stats_df['variacion_anual_capital'] = [self.variacion_anual_capital]
        stats_df['cant_senial_compra'] = [self.cant_senial_compra]
        stats_df['cant_veces_que_cotizo'] = [self.cant_veces_que_cotizo]
        stats_df['cant_dias_en_espera'] = [self.cant_dias_en_espera]
        stats_df['promedio_anual_ganancia'] = [self.promedio_anual_ganancia]
        
        return stats_df

class Backtesting():
    
    def __init__(self):
        self.__globales__ = BacktestingGlobals()
        self.__dataFrame__ = pd.DataFrame()
        self.__stats__ = BacktestingStats()
        self.__operations__ = False
        pass
    
    def configCartera(self, capital_inicial, nombre_accion):
        self.__globales__.capital_inicial = capital_inicial
        self.__globales__.capital_final = capital_inicial
        self.__globales__.cant_acciones = 0
        self.__globales__.nombre_accion = nombre_accion
        return self
    
    def configCsvEntrada(self, ruta, decimal=',', indice=False, col_cierre='cierre', col_apertura='apertura', col_maximo='maximo', col_minimo='minimo'):
        self.__globales__.csv_entrada_ruta = ruta
        self.__globales__.csv_entrada_decimal = decimal
        self.__globales__.csv_entrada_indice = indice
        self.__globales__.COL_APERTURA = col_apertura
        self.__globales__.COL_CIERRE = col_cierre
        self.__globales__.COL_MAXIMO = col_maximo
        self.__globales__.COL_MINIMO = col_minimo
        return self
    
    def configCsvSalida(self, directorio):
        self.__globales__.csv_salida_directorio = directorio
        return self
    
    def configBacktestingParams(self, rango_media, deltas_precio_compra, deltas_precio_venta):
        self.__globales__.rango_media = rango_media
        self.__globales__.deltas_precio_compra = deltas_precio_compra
        self.__globales__.deltas_precio_venta = deltas_precio_venta
        return self
    
    def execute(self):
        
        if (not(self.__globales__.csv_entrada_indice)):
            self.__dataFrame__ = pd.read_csv(
                self.__globales__.csv_entrada_ruta, 
                decimal=self.__globales__.csv_entrada_decimal, 
                index_col=self.__globales__.csv_entrada_indice)
        else:
            self.__dataFrame__ = pd.read_csv(
                self.__globales__.csv_entrada_ruta, 
                decimal=self.__globales__.csv_entrada_decimal)
            
        self.__operations__ = BacktestingOperations(self.__dataFrame__, self.__globales__, self.__stats__)
        
        self.__dataFrame__['media_movil'] = 0
        self.__dataFrame__['senial_compra_venta'] = 0
        self.__dataFrame__['senial_cambio'] = 0
        self.__dataFrame__['etapa_trade'] = 0
        self.__dataFrame__['precio_compra'] = 0
        self.__dataFrame__['precio_venta'] = 0
        self.__dataFrame__['cant_acciones'] = 0
        self.__dataFrame__['capital_final'] = 0
        self.__dataFrame__['variacion_capital'] = 0
        
        recorridos = 0
        for index, cot_actual in self.__dataFrame__.iterrows():
    
            if(recorridos <= self.__globales__.rango_media):
                recorridos = recorridos + 1
            else:
                actual_media_movil = self.__operations__.media_movil(index)
                
                actual_senial_compra_venta = self.__operations__.senial_compra_venta(index, actual_media_movil)
                
                prev_media_movil = self.__operations__.media_movil(index - 1)
                prev_senial_compra_venta = self.__operations__.senial_compra_venta(index - 1, prev_media_movil)
                
                actual_senial_cambio = self.__globales__.SENIAL_CAMBIO_NOCAMBIO
                
                if (actual_senial_compra_venta != prev_senial_compra_venta):
                    actual_senial_cambio = self.__globales__.SENIAL_CAMBIO_CAMBIO
                
                actual_etapa_trade = self.__operations__.etapa_trade_actual(index, actual_senial_compra_venta, actual_senial_cambio)
                
                cot_actual['media_movil'] = actual_media_movil
                cot_actual['senial_compra_venta'] = actual_senial_compra_venta
                cot_actual['senial_cambio'] = actual_senial_cambio
                cot_actual['etapa_trade'] = actual_etapa_trade[0]
                cot_actual['precio_compra'] = actual_etapa_trade[1] if actual_etapa_trade[0] == self.__globales__.ETAPA_TRADE_COMPRAR else ''
                cot_actual['precio_venta'] = actual_etapa_trade[2] if actual_etapa_trade[0] == self.__globales__.ETAPA_TRADE_VENDER else ''
                cot_actual['cant_acciones'] = self.__globales__.cant_acciones
                cot_actual['capital_final'] = self.__globales__.capital_final
                cot_actual['variacion_capital'] = 0#actual_etapa_trade[3]
                
                self.__dataFrame__.iloc[index] = cot_actual
            
        self.__dataFrame__['variacion_precio_compra'] = str(self.__globales__.deltas_precio_compra[0])
        self.__dataFrame__['variacion_precio_venta'] = str(self.__globales__.deltas_precio_venta[0])
        self.__dataFrame__['accion'] = self.__globales__.nombre_accion
        
        return self
    
    def exportar(self):
        # Exportar los reportes
        base_path = self.__globales__.csv_salida_directorio+self.__globales__.nombre_accion
        self.__dataFrame__.to_csv(base_path+'.backtesting.csv') # Backtesting
        self.__dataFrame__.corr().to_csv(base_path+'.correlaciones.csv') # Correlaciones
        return self
    
    def generarEstadisticas(self):
        
        self.__stats__.capital_inicial = self.__globales__.capital_inicial
        self.__stats__.capital_final = self.__globales__.capital_final
        
        print(self.__stats__.toDataFrame().iloc[0])
    


bt = Backtesting()
bt.configCartera(capital_inicial=10000, nombre_accion='APPLE')
bt.configCsvEntrada(ruta='test_csv/APPLE.csv', decimal=',')
bt.configCsvSalida(directorio='/home/sebas/Escritorio/')
bt.configBacktestingParams(rango_media=3, deltas_precio_compra=[0.015], deltas_precio_venta=[0.015])
bt.execute()
#bt.generarEstadisticas()
bt.exportar()
