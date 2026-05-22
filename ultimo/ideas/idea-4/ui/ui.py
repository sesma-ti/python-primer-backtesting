import tkinter as tk
from tkinter.constants import S
import tkinter.font as tkFont
import tkinter.filedialog as tkFd
import os

class Ui:
    def __init__(self, handler):
        self.root = tk.Tk()
        self.window = UiWindow(self.root, handler)
    
    def start(self):
        self.root.mainloop()

class UiWindow:
    def __init__(self, root, handle_data_callback):
        self.handler = handle_data_callback
        #setting title
        root.title("Backtesting :: Idea 4")
        #setting window size
        width=799
        height=600
        screenwidth = root.winfo_screenwidth()
        screenheight = root.winfo_screenheight()
        alignstr = '%dx%d+%d+%d' % (width, height, (screenwidth - width) / 2, (screenheight - height) / 2)
        root.geometry(alignstr)
        root.resizable(width=False, height=False)

        GLabel_12=tk.Label(root)
        ft = tkFont.Font(family='Arial',size=22)
        GLabel_12["font"] = ft
        GLabel_12["fg"] = "#333333"
        GLabel_12["justify"] = "center"
        GLabel_12["text"] = "BACKTESTING :: IDEA 4"
        GLabel_12.place(x=180,y=0,width=457,height=70)

        GLabel_900=tk.Label(root)
        ft = tkFont.Font(family='Arial',size=10)
        GLabel_900["font"] = ft
        GLabel_900["fg"] = "#333333"
        GLabel_900["justify"] = "center"
        GLabel_900["text"] = "1) Configurar la entrada de datos"
        GLabel_900.place(x=0,y=70,width=219,height=30)

        GLabel_189=tk.Label(root)
        ft = tkFont.Font(family='Arial',size=10)
        GLabel_189["font"] = ft
        GLabel_189["fg"] = "#333333"
        GLabel_189["justify"] = "center"
        GLabel_189["text"] = "2) Configurar las pruebas"
        GLabel_189.place(x=0,y=200,width=154,height=30)

        GLabel_919=tk.Label(root)
        ft = tkFont.Font(family='Arial',size=10)
        GLabel_919["font"] = ft
        GLabel_919["fg"] = "#333333"
        GLabel_919["justify"] = "center"
        GLabel_919["text"] = "3) Configurar la salida de datos"
        GLabel_919.place(x=0,y=430,width=199,height=30)

        btnBuscarArchivo=tk.Button(root)
        btnBuscarArchivo["bg"] = "#efefef"
        ft = tkFont.Font(family='Arial',size=10)
        btnBuscarArchivo["font"] = ft
        btnBuscarArchivo["fg"] = "#000000"
        btnBuscarArchivo["justify"] = "center"
        btnBuscarArchivo["text"] = "Buscar archivo"
        btnBuscarArchivo.place(x=90,y=110,width=113,height=30)
        btnBuscarArchivo["command"] = self.btnBuscarArchivo_command

        self.lblNombreArchivo=tk.Label(root)
        ft = tkFont.Font(family='Arial',size=10)
        self.lblNombreArchivo["font"] = ft
        self.lblNombreArchivo["fg"] = "#333333"
        self.lblNombreArchivo["justify"] = "center"
        self.lblNombreArchivo["text"] = "(No se ha seleccionado ningún archivo)"
        self.lblNombreArchivo.place(x=330,y=110,width=365,height=30)

        GLabel_601=tk.Label(root)
        ft = tkFont.Font(family='Arial',size=10)
        GLabel_601["font"] = ft
        GLabel_601["fg"] = "#333333"
        GLabel_601["justify"] = "center"
        GLabel_601["text"] = "Caracter decimal"
        GLabel_601.place(x=90,y=150,width=130,height=30)

        self.txtCaracterDecimal=tk.Entry(root)
        self.txtCaracterDecimal["borderwidth"] = "1px"
        ft = tkFont.Font(family='Arial',size=10)
        self.txtCaracterDecimal["font"] = ft
        self.txtCaracterDecimal["fg"] = "#333333"
        self.txtCaracterDecimal["justify"] = "center"
        self.txtCaracterDecimal.insert(0, '.')
        self.txtCaracterDecimal.place(x=450,y=150,width=229,height=30)

        GLabel_351=tk.Label(root)
        ft = tkFont.Font(family='Arial',size=10)
        GLabel_351["font"] = ft
        GLabel_351["fg"] = "#333333"
        GLabel_351["justify"] = "center"
        GLabel_351["text"] = "Nombre de la prueba"
        GLabel_351.place(x=30,y=230,width=142,height=30)

        GLabel_711=tk.Label(root)
        ft = tkFont.Font(family='Arial bold',size=10)
        GLabel_711["font"] = ft
        GLabel_711["fg"] = "#333333"
        GLabel_711["justify"] = "center"
        GLabel_711["text"] = "Capital Inicial"
        GLabel_711.place(x=190,y=230,width=124,height=30)

        GLabel_143=tk.Label(root)
        ft = tkFont.Font(family='Arial',size=10)
        GLabel_143["font"] = ft
        GLabel_143["fg"] = "#333333"
        GLabel_143["justify"] = "center"
        GLabel_143["text"] = "Rango media"
        GLabel_143.place(x=350,y=230,width=96,height=30)

        GLabel_343=tk.Label(root)
        ft = tkFont.Font(family='Arial',size=10)
        GLabel_343["font"] = ft
        GLabel_343["fg"] = "#333333"
        GLabel_343["justify"] = "center"
        GLabel_343["text"] = "Delta Precio Compra"
        GLabel_343.place(x=490,y=230,width=123,height=30)

        GLabel_855=tk.Label(root)
        ft = tkFont.Font(family='Arial',size=10)
        GLabel_855["font"] = ft
        GLabel_855["fg"] = "#333333"
        GLabel_855["justify"] = "center"
        GLabel_855["text"] = "Delta Precio Venta"
        GLabel_855.place(x=640,y=230,width=121,height=30)

        self.txtNombre_1=tk.Entry(root)
        self.txtNombre_1["borderwidth"] = "1px"
        ft = tkFont.Font(family='Arial',size=10)
        self.txtNombre_1["font"] = ft
        self.txtNombre_1["fg"] = "#333333"
        self.txtNombre_1["justify"] = "center"
        self.txtNombre_1.insert(0, '-')
        self.txtNombre_1.place(x=40,y=270,width=122,height=30)

        self.txtCapital_1=tk.Entry(root)
        self.txtCapital_1["borderwidth"] = "1px"
        ft = tkFont.Font(family='Arial',size=10)
        self.txtCapital_1["font"] = ft
        self.txtCapital_1["fg"] = "#333333"
        self.txtCapital_1["justify"] = "center"
        self.txtCapital_1.insert(0, '0')
        self.txtCapital_1.place(x=190,y=270,width=129,height=30)

        self.txtRango_1=tk.Entry(root)
        self.txtRango_1["borderwidth"] = "1px"
        ft = tkFont.Font(family='Arial',size=10)
        self.txtRango_1["font"] = ft
        self.txtRango_1["fg"] = "#333333"
        self.txtRango_1["justify"] = "center"
        self.txtRango_1.insert(0, '0')
        self.txtRango_1.place(x=340,y=270,width=103,height=30)

        self.txtDeltaCompra_1=tk.Entry(root)
        self.txtDeltaCompra_1["borderwidth"] = "1px"
        ft = tkFont.Font(family='Arial',size=10)
        self.txtDeltaCompra_1["font"] = ft
        self.txtDeltaCompra_1["fg"] = "#333333"
        self.txtDeltaCompra_1["justify"] = "center"
        self.txtDeltaCompra_1.insert(0, '0')
        self.txtDeltaCompra_1.place(x=490,y=270,width=121,height=30)

        self.txtDeltaVenta_1=tk.Entry(root)
        self.txtDeltaVenta_1["borderwidth"] = "1px"
        ft = tkFont.Font(family='Arial',size=10)
        self.txtDeltaVenta_1["font"] = ft
        self.txtDeltaVenta_1["fg"] = "#333333"
        self.txtDeltaVenta_1["justify"] = "center"
        self.txtDeltaVenta_1.insert(0, '0')
        self.txtDeltaVenta_1.place(x=650,y=270,width=101,height=30)

        self.txtNombre_2=tk.Entry(root)
        self.txtNombre_2["borderwidth"] = "1px"
        ft = tkFont.Font(family='Arial',size=10)
        self.txtNombre_2["font"] = ft
        self.txtNombre_2["fg"] = "#333333"
        self.txtNombre_2["justify"] = "center"
        self.txtNombre_2.insert(0, '-')
        self.txtNombre_2.place(x=40,y=320,width=126,height=30)

        self.txtCapital_2=tk.Entry(root)
        self.txtCapital_2["borderwidth"] = "1px"
        ft = tkFont.Font(family='Arial',size=10)
        self.txtCapital_2["font"] = ft
        self.txtCapital_2["fg"] = "#333333"
        self.txtCapital_2["justify"] = "center"
        self.txtCapital_2.insert(0, '0')
        self.txtCapital_2.place(x=190,y=320,width=131,height=30)

        self.txtRango_2=tk.Entry(root)
        self.txtRango_2["borderwidth"] = "1px"
        ft = tkFont.Font(family='Arial',size=10)
        self.txtRango_2["font"] = ft
        self.txtRango_2["fg"] = "#333333"
        self.txtRango_2["justify"] = "center"
        self.txtRango_2.insert(0, '0')
        self.txtRango_2.place(x=340,y=320,width=106,height=30)

        self.txtDeltaCompra_2=tk.Entry(root)
        self.txtDeltaCompra_2["borderwidth"] = "1px"
        ft = tkFont.Font(family='Arial',size=10)
        self.txtDeltaCompra_2["font"] = ft
        self.txtDeltaCompra_2["fg"] = "#333333"
        self.txtDeltaCompra_2["justify"] = "center"
        self.txtDeltaCompra_2.insert(0, '0')
        self.txtDeltaCompra_2.place(x=490,y=320,width=124,height=30)

        self.txtDeltaVenta_2=tk.Entry(root)
        self.txtDeltaVenta_2["borderwidth"] = "1px"
        ft = tkFont.Font(family='Arial',size=10)
        self.txtDeltaVenta_2["font"] = ft
        self.txtDeltaVenta_2["fg"] = "#333333"
        self.txtDeltaVenta_2["justify"] = "center"
        self.txtDeltaVenta_2.insert(0, '0')
        self.txtDeltaVenta_2.place(x=650,y=320,width=101,height=30)

        self.txtNombre_3=tk.Entry(root)
        self.txtNombre_3["borderwidth"] = "1px"
        ft = tkFont.Font(family='Arial',size=10)
        self.txtNombre_3["font"] = ft
        self.txtNombre_3["fg"] = "#333333"
        self.txtNombre_3["justify"] = "center"
        self.txtNombre_3.insert(0, '-')
        self.txtNombre_3.place(x=40,y=370,width=121,height=30)

        self.txtCapital_3=tk.Entry(root)
        self.txtCapital_3["borderwidth"] = "1px"
        ft = tkFont.Font(family='Arial',size=10)
        self.txtCapital_3["font"] = ft
        self.txtCapital_3["fg"] = "#333333"
        self.txtCapital_3["justify"] = "center"
        self.txtCapital_3.insert(0, '0')
        self.txtCapital_3.place(x=190,y=370,width=122,height=30)

        self.txtRango_3=tk.Entry(root)
        self.txtRango_3["borderwidth"] = "1px"
        ft = tkFont.Font(family='Arial',size=10)
        self.txtRango_3["font"] = ft
        self.txtRango_3["fg"] = "#333333"
        self.txtRango_3["justify"] = "center"
        self.txtRango_3.insert(0, '0')
        self.txtRango_3.place(x=340,y=370,width=105,height=30)

        self.txtDeltaCompra_3=tk.Entry(root)
        self.txtDeltaCompra_3["borderwidth"] = "1px"
        ft = tkFont.Font(family='Arial',size=10)
        self.txtDeltaCompra_3["font"] = ft
        self.txtDeltaCompra_3["fg"] = "#333333"
        self.txtDeltaCompra_3["justify"] = "center"
        self.txtDeltaCompra_3.insert(0, '0')
        self.txtDeltaCompra_3.place(x=490,y=370,width=121,height=30)

        self.txtDeltaVenta_3=tk.Entry(root)
        self.txtDeltaVenta_3["borderwidth"] = "1px"
        ft = tkFont.Font(family='Arial',size=10)
        self.txtDeltaVenta_3["font"] = ft
        self.txtDeltaVenta_3["fg"] = "#333333"
        self.txtDeltaVenta_3["justify"] = "center"
        self.txtDeltaVenta_3.insert(0, '0')
        self.txtDeltaVenta_3.place(x=650,y=370,width=99,height=30)

        btnBuscarDir=tk.Button(root)
        btnBuscarDir["bg"] = "#efefef"
        ft = tkFont.Font(family='Arial',size=10)
        btnBuscarDir["font"] = ft
        btnBuscarDir["fg"] = "#000000"
        btnBuscarDir["justify"] = "center"
        btnBuscarDir["text"] = "Seleccionar ubicación de los resultados"
        btnBuscarDir.place(x=80,y=470,width=288,height=30)
        btnBuscarDir["command"] = self.btnBuscarDir_command

        self.lblDirSalida=tk.Label(root)
        ft = tkFont.Font(family='Arial',size=10)
        self.lblDirSalida["font"] = ft
        self.lblDirSalida["fg"] = "#333333"
        self.lblDirSalida["justify"] = "center"
        self.lblDirSalida["text"] = "(No se ha seleccionado ningun directorio)"
        self.lblDirSalida.place(x=390,y=470,width=279,height=30)

        self.chkTrace_Value = tk.BooleanVar(root)
        chkTrace=tk.Checkbutton(root, variable=self.chkTrace_Value)
        ft = tkFont.Font(family='Arial',size=10)
        chkTrace["font"] = ft
        chkTrace["fg"] = "#333333"
        chkTrace["justify"] = "center"
        chkTrace["text"] = "Exportar Trace a un archivo de texto"
        chkTrace.place(x=90,y=510,width=300,height=30)
        chkTrace["offvalue"] = "0"
        chkTrace["onvalue"] = "1"

        btnEjecutar=tk.Button(root)
        btnEjecutar["bg"] = "#efefef"
        ft = tkFont.Font(family='Arial',size=10)
        btnEjecutar["font"] = ft
        btnEjecutar["fg"] = "#000000"
        btnEjecutar["justify"] = "center"
        btnEjecutar["text"] = "EJECUTAR BACKTESTING SIMPLE"
        btnEjecutar.place(x=250,y=550,width=239,height=34)
        btnEjecutar["command"] = self.btnEjecutar_command

    def btnBuscarArchivo_command(self):
        ruta_csv = tkFd.askopenfilename(
            initialdir=os.path.expanduser('~'), 
            title="Seleccionar el .CSV", 
            filetypes=(
                ("Archivos CSV", "*.csv"),
                ("Todos los archivos", "*.*")
            )
        )

        self.lblNombreArchivo.configure(text=ruta_csv)


    def btnBuscarDir_command(self):
        out_dir = tkFd.askdirectory(title="¿Donde quieres guardar los resultados?")
        out_dir = out_dir + "/"
        
        self.lblDirSalida.configure(text=out_dir)

    """
{
  "csv_ruta": "",
  "csv_decimal": "",
  "pruebas": [
    {
      "nombre": "",
      "capital_inicial": "",
      "rango_media": "",
      "deltas_precio_compra": [],
      "deltas_precio_venta": []
    },
    {
      "nombre": "",
      "capital_inicial": "",
      "rango_media": "",
      "deltas_precio_compra": [],
      "deltas_precio_venta": []
    },
    {
      "nombre": "",
      "capital_inicial": "",
      "rango_media": "",
      "deltas_precio_compra": [],
      "deltas_precio_venta": []
    }
  ],
  "directorio_salida": "",
  "generar_trace": true
}

"""
    def btnEjecutar_command(self):
        data = {
            "csv_ruta": self.lblNombreArchivo.cget('text'),
            "csv_decimal": self.txtCaracterDecimal.get(),
            "pruebas": [
                {
                    "nombre": self.txtNombre_1.get(),
                    "capital_inicial": int(self.txtCapital_1.get()),
                    "rango_media": int(self.txtRango_1.get()),
                    "deltas_precio_compra": [float(self.txtDeltaCompra_1.get())],
                    "deltas_precio_venta": [float(self.txtDeltaVenta_1.get())]
                },
                {
                    "nombre": self.txtNombre_2.get(),
                    "capital_inicial": int(self.txtCapital_2.get()),
                    "rango_media": int(self.txtRango_2.get()),
                    "deltas_precio_compra": [float(self.txtDeltaCompra_2.get())],
                    "deltas_precio_venta": [float(self.txtDeltaVenta_2.get())]
                },
                {
                    "nombre": self.txtNombre_3.get(),
                    "capital_inicial": int(self.txtCapital_3.get()),
                    "rango_media": int(self.txtRango_3.get()),
                    "deltas_precio_compra": [float(self.txtDeltaCompra_3.get())],
                    "deltas_precio_venta": [float(self.txtDeltaVenta_3.get())]
                }
            ],
            "directorio_salida": self.lblDirSalida.cget('text'),
            "generar_trace": self.chkTrace_Value.get()
        }

        self.handler(data)
