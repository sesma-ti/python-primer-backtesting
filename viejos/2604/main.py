#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Apr 25 17:54:44 2021

@author: sebas
"""

import pandas as pd

archivo_fuente = "test_csv/APPLE.csv"
nombre_accion = "APPLE"
media_range = 3
deltasPrecioCompra = [1.5]
deltasPrecioVenta = [1.5]

print("Archivo fuente: "+archivo_fuente)
print("Rango de la media: "+str(media_range))

cotizaciones = pd.read_csv(archivo_fuente)
resultados = pd.DataFrame([{ 
        'fecha_cotizacion': '', 
        'media': 0,
        'media_campos': 0,
        'senial_compra_venta': "VENDER",
        'senial_cambio': "",
        'etapa_ciclo': "",
        'ordenes': []
    }])

for actual in cotizaciones.index:
    # Obtener la cotización actual
    cot_actual = cotizaciones.loc[actual]
    cierre = float(cot_actual.cierre.replace(',', '.'))
    apertura = float(cot_actual.apertura.replace(',', '.'))
    
    # Calcular la media
    media_end = actual - 1
    media_start = media_end - (media_range - 1)
    
    media_items = cotizaciones.loc[media_start:media_end]
    media_sum = 0
    media_campos = ''
    
    for m in media_items.index:
        media_campos += str(m) + ' '
        media_sum += float(media_items.loc[m].cierre.replace(',', '.'))
    
    media = media_sum / media_range
    
    # Generar la Señal Compra / Venta
    senial_cv = "VENDER"
    if(cierre > media):
        senial_cv = "COMPRAR"
    elif(cierre < media):
        senial_cv = "VENDER"
        
    # Generar señal de cambio
    senial_cambio = ""
    resultado_previo = resultados.iloc[-1]
    if actual > 0:
        if(resultado_previo.senial_compra_venta == senial_cv):
            senial_cambio = "-"
        else:
            senial_cambio = "CAMBIO"
    else:
        senial_cambio = "-"
    
    # Obtener la etapa del ciclo COMPRAR / MANTENER / VENDER / ESPERAR
    # Generar órdenes correspondientes a cada etapa
    etapa_ciclo = "" 
    ordenes = []
    if(resultado_previo.senial_cambio == "CAMBIO" and senial_cv == "COMPRAR"):
        etapa_ciclo = "COMPRE HOY"
        
        for i in range(len(deltasPrecioCompra)):
            precio_compra = apertura - apertura * deltasPrecioCompra[i]
            numero_orden = i + 1
            ordenes.append({
                'tipo': "COMPRA",
                'precio': precio_compra,
                'numero_orden': numero_orden
            })
    elif(resultado_previo.senial_cambio == "-" and senial_cv == "COMPRAR"):
        etapa_ciclo = "MANTENGA POSICION"
    elif(resultado_previo.senial_cambio == "CAMBIO" and senial_cv == "VENDER"):
        etapa_ciclo = "VENDA HOY"
        
        for i in range(len(deltasPrecioVenta)):
            precio_compra = apertura + apertura * deltasPrecioVenta[i]
            numero_orden = i + 1
            ordenes.append({
                'tipo': "VENTA",
                'precio': precio_compra,
                'numero_orden': numero_orden
            })
    elif(resultado_previo.senial_cambio == "-" and senial_cv == "VENDER"):
        etapa_ciclo = "ESPERE OPORTUNIDADES"
    
    # Generar el reporte correspondiente
    aux_df = pd.DataFrame([{ 
        'fecha_cotizacion': cot_actual.fecha, 
        'media': media,
        'media_campos': media_campos,
        'senial_compra_venta': senial_cv,
        'senial_cambio': senial_cambio,
        'etapa_ciclo': etapa_ciclo,
        'ordenes': ordenes
    }])
    
    resultados = pd.concat([ resultados, aux_df ], ignore_index=True, sort=False)
    
csv_out_name = nombre_accion+"_backtesting.csv"
resultados.to_csv(csv_out_name)

    
    