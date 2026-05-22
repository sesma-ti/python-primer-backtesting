#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sat May 22 11:28:58 2021

@author: sebas
"""

from pathlib import Path
import Backtesting
import Gui

def handler(options):
    bt = Backtesting.Backtesting()
    bt.configCartera(capital_inicial=options.get('capital_inicial'), nombre_accion=options.get('nombre_accion'))
    bt.configCsvEntrada(ruta=options.get('ruta_csv'), decimal=options.get('decimal'))
    bt.configCsvSalida(directorio=str(Path.home())+'/')
    bt.configBacktestingParams(rango_media=options.get('rango_media'), deltas_precio_compra=options.get('delta_precio_compra'), deltas_precio_venta=options.get('delta_precio_venta'))
    bt.execute()
    bt.generarEstadisticas()
    bt.exportar()
    
    
if (__name__ == '__main__'):    
    ui = Gui.BacktestingGUI(handler)
    ui.mainLoop()


