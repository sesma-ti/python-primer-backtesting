class Context():
      # Económicas
    capital_inicial = 0
    nombre_accion = ''

    capital_final = 0
    cant_acciones = 0
    
    capital_final_ideal = 0
    cant_acciones_ideal = 0
    

    # Entradas / Salidas
    csv_entrada_ruta = ''
    csv_entrada_decimal = ''
    csv_entrada_indice = ''
    csv_salida_directorio = ''
    
    # Técnicas
    rango_media = 3
    deltas_precio_compra = []
    deltas_precio_venta = []
    cant_decimales = 2
    
    # Nombres de columnas
    COL_CIERRE = 'cierre'
    COL_APERTURA = 'apertura'
    COL_MAXIMO = 'maximo'
    COL_MINIMO = 'minimo'
    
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

    def __str__(self):
      out = ""
      for prop in self.__dict__:
        out = out + "[ "+self.__class__.__name__+" ] " + prop + ": " + self.__dict__.get(prop).__str__() + "\n"
      return out
