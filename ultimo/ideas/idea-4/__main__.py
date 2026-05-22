#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sat May 22 11:28:58 2021

@author: sebas

Backtesting :: IDEA 4
"""

from core.process import Process
from core.hooks import Hooks
from apps.principal import PrincipalApp
from ui.ui import Ui

def click_handler(options):

    csv_ruta = options.get('csv_ruta')
    csv_decimal = options.get('csv_decimal')
    directorio_salida = options.get('directorio_salida')
    pruebas = options.get('pruebas')
    generar_trace = options.get('generar_trace')

    print('[csv_ruta] ', csv_ruta)
    print('[csv_decimal] ', csv_ruta)
    print('[directorio_salida] ', csv_ruta)

    for i in range(len(pruebas)):
        prueba = pruebas[i]
        if(prueba.get('capital_inicial') == 0):
            continue

        opciones = {
            'capital_inicial': prueba.get('capital_inicial'),
            'nombre_accion': prueba.get('nombre'),
            'ruta_csv': csv_ruta,
            'decimal': csv_decimal,
            'rango_media': prueba.get('rango_media'),
            'delta_precio_compra': prueba.get('deltas_precio_compra'),
            'delta_precio_venta': prueba.get('deltas_precio_venta'),
            'directorio_salida': directorio_salida
        }

        app = False
        if(generar_trace):
            app = PrincipalApp(
                stats_path=str(directorio_salida+prueba.get('nombre')+".stats.txt"),
                log_path=str(directorio_salida+prueba.get('nombre')+".trace.txt"))
        else:
            app = PrincipalApp(
                stats_path=str(directorio_salida+prueba.get('nombre')+".stats.txt")
            )
            
        bt = Process(app.configs(opciones))

        bt.on(Hooks.inicio_backtesting, app.inicio_backtesting)
        bt.on(Hooks.inicio_proceso_cotizacion_actual, app.inicio_proceso_cotizacion_actual)
        bt.on(Hooks.fin_proceso_cotizacion_actual, app.fin_proceso_cotizacion_actual)
        bt.on(Hooks.fin_backtesting, app.fin_backtesting)
        bt.on(Hooks.exportar, app.exportar)
        bt.on(Hooks.calculo_media_movil, app.calculo_media_movil)
        bt.on(Hooks.calculo_senial_compra_venta, app.calculo_senial_compra_venta)
        bt.on(Hooks.emitir_orden_compra, app.emitir_orden_compra)
        bt.on(Hooks.ejecutar_orden_compra, app.ejecutar_orden_compra)
        bt.on(Hooks.emitir_orden_venta, app.emitir_orden_venta)
        bt.on(Hooks.ejecutar_orden_venta, app.ejecutar_orden_venta)
        bt.on(Hooks.no_cotizo, app.no_cotizo)
        bt.on(Hooks.en_espera, app.en_espera)
        bt.on(Hooks.fin_trade, app.fin_trade)

        bt.config_input(app.configurar_data_frame_entrada())
        bt.start()
        bt.export()

if (__name__ == '__main__'):
    Ui(click_handler).start()
