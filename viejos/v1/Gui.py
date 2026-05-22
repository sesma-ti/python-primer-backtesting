#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sat May 22 11:29:46 2021

@author: sebas
"""

# Internas
from pathlib import Path
import tkinter as tk
import tkinter.filedialog as fd

class BacktestingGUI():
    
    def __init__(self, handler):
        self.click_handler = handler
        
        self.gui = tk.Tk()
        self.gui.title('Backtesting')
        self.gui.resizable(0,0)
        
        self.lblPrincipal = tk.Label(self.gui, text="Backtesting", font='Arial 18 bold', pady=20) 
        self.lblPrincipal.grid(column=0, row=0, columnspan=2)
        
        self.lbl1Buscar = tk.Label(self.gui, text="1) Buscar el CSV histórico", anchor="w")
        self.lbl1Buscar.grid(column=0, row=1, sticky="W", columnspan=2)
        
        self.btnBuscar = tk.Button(self.gui, text="Buscar archivo", command=self.Buscar_Click)
        self.btnBuscar.grid(column=0, row=2, columnspan=2)
        
        self.lblAuxArchivo = tk.Label(self.gui, text='Archivo seleccionado')
        self.lblAuxArchivo.grid(column=0, row=3, columnspan=2)
        self.lblNombreArchivo = tk.Label(self.gui, text="(No se ha seleccionado ningún archivo)")
        self.lblNombreArchivo.grid(column=0, row=4, columnspan=2)
        
        ### Configurar las opciones
        self.lbl2Opciones = tk.Label(self.gui, text="2) Configurar opciones", anchor="w", pady=20)
        self.lbl2Opciones.grid(column=0, row=5, sticky="W", columnspan=2)
        
        self.lblNombreAccion = tk.Label(self.gui, text="Nombre de la acción")
        self.lblNombreAccion.grid(column=0, row=6)
        self.txtNombreAccion = tk.Entry(self.gui)
        self.txtNombreAccion.grid(column=1, row=6)
        
        self.lblDecimal = tk.Label(self.gui, text="Caracter decimal")
        self.lblDecimal.grid(column=0, row=7)
        self.txtDecimal = tk.Entry(self.gui)
        self.txtDecimal.insert(-1, ',')
        self.txtDecimal.grid(column=1, row=7)
        
        self.lblCapitalInicial = tk.Label(self.gui, text="Capital inicial")
        self.lblCapitalInicial.grid(column=0, row=8)
        self.txtCapitalInicial = tk.Entry(self.gui)
        self.txtCapitalInicial.insert(-1, '10000')
        self.txtCapitalInicial.grid(column=1, row=8)
        
        self.lblRangoMedia = tk.Label(self.gui, text="Rango de la media")
        self.lblRangoMedia.grid(column=0, row=9)
        self.txtRangoMedia = tk.Entry(self.gui)
        self.txtRangoMedia.insert(-1, '3')
        self.txtRangoMedia.grid(column=1, row=9)
        
        self.lblDeltaCompra = tk.Label(self.gui, text="Delta precio compra")
        self.lblDeltaCompra.grid(column=0, row=10)
        self.txtDeltaCompra = tk.Entry(self.gui)
        self.txtDeltaCompra.insert(-1, '0.015')
        self.txtDeltaCompra.grid(column=1, row=10)
        
        self.lblDeltaVenta = tk.Label(self.gui, text="Delta precio venta")
        self.lblDeltaVenta.grid(column=0, row=11)
        self.txtDeltaVenta = tk.Entry(self.gui)
        self.txtDeltaVenta.insert(-1, '0.015')
        self.txtDeltaVenta.grid(column=1, row=11)
        
        ### Procesar archivo
        self.lbl3Procesar = tk.Label(self.gui, text="3) Ejecutar el backtesting", anchor="w")
        self.lbl3Procesar.grid(column=0, row=12, sticky="W", columnspan=2)
        
        self.btnProcesar = tk.Button(self.gui, text="Procesar archivo", command=self.Procesar_Click)
        self.btnProcesar.grid(column=0, row=13, columnspan=2)
        
    def Buscar_Click(self):
        ruta_csv = fd.askopenfilename(
            initialdir=Path.home(), 
            title="Seleccionar el .CSV", 
            filetypes=(
                ("Archivos CSV", "*.csv"),
                ("Todos los archivos", "*.*")
            )
        )
        
        self.lblNombreArchivo.configure(text=ruta_csv)
    
    def Procesar_Click(self):
        self.click_handler({
            'capital_inicial': int(self.txtCapitalInicial.get()),
            'nombre_accion': self.txtNombreAccion.get(),
            'ruta_csv': self.lblNombreArchivo.cget('text'),
            'decimal': self.txtDecimal.get(),
            'rango_media': int(self.txtRangoMedia.get()),
            'delta_precio_compra': [ float(self.txtDeltaCompra.get()) ],
            'delta_precio_venta': [ float(self.txtDeltaVenta.get()) ]
        })
       
    def mainLoop(self):
        self.gui.mainloop()