#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sat May 22 11:28:58 2021

@author: sebas
"""

from core.process import Process
from core.hooks import Hooks
from apps.principal import PrincipalApp

app = PrincipalApp(stats_path=str("/home/sebas/INV_TEST.stats.txt"))

bt = Process(app.configs({
    'capital_inicial': 10000,
    'nombre_accion': "INV_TEST",
    'ruta_csv': "/home/sebas/APPLE.csv",
    'decimal': ",",
    'rango_media': 10,
    'delta_precio_compra': [0.015],
    'delta_precio_venta': [0.015],
    'directorio_salida': "/home/sebas/"
}))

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

