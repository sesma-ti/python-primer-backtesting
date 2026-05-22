import pandas as pd
import numpy as np
from core.app import App

class PrincipalStats():
    capital_inicial = 0 # HECHO
    capital_final = 0 # HECHO
    cant_trades = 0 # HECHO
    cant_trades_positivos = 0 # HECHO
    porc_trades_positivos = 0 # HECHO
    cant_trades_negativos = 0 # HECHO
    porc_trades_negativos = 0 # HECHO
    mayor_ganancia = 0 # HECHO
    mayor_perdida = 0 # HECHO
    ganancia_promedio = 0 # HECHO
    perdida_promedio = 0 # HECHO
    porc_mayor_ganancia = 0 # Porcentaje respecto de QUE?
    porc_mayor_perdida = 0 # Porcentaje respecto de QUE?
    variacion_anual_capital = 0 # Falta
    cant_senial_compra = 0 # HECHO
    cant_senial_venta = 0 # HECHO
    cant_veces_que_cotizo = 0 # HECHO
    cant_dias_en_espera = 0 # HECHO
    promedio_anual_ganancia = 0 # Falta

    def __init__(self, output):
        self.path = output
    
    def export(self):

      pd.Series({
        'capital_inicial:': self.capital_inicial,
        'capital_final:': self.capital_final,
        'cantidad_trades:': self.cant_trades,
        'cantidad_trades_positivos:': self.cant_trades_positivos,
        'porc_trades_positivos:': self.porc_trades_positivos,
        'cantidad_trades_negativos:': self.cant_trades_negativos,
        'porc_trades_negativos:': self.porc_trades_negativos,
        'mayor_ganancia:': self.mayor_ganancia,
        'mayor_perdida:': self.mayor_perdida,
        'ganancia_promedio:': self.ganancia_promedio,
        'perdida_promedio:': self.perdida_promedio,
        'porc_mayor_ganancia:': self.porc_mayor_ganancia,
        'porc_mayor_perdida:': self.porc_mayor_perdida,
        'cant_senial_compra:': self.cant_senial_compra,
        'cant_sential_venta:': self.cant_senial_venta,
        'cant_veces_que_cotizo:': self.cant_veces_que_cotizo,
        'cant_dias_en_espera:': self.cant_dias_en_espera,
        'promedio_anual_ganancia:': self.promedio_anual_ganancia,
        'variacion_anual_capital:': self.variacion_anual_capital
      }).to_csv(self.path, sep=' ')



class PrincipalApp(App):
  
  def __init__(self, stats_path='', log_path=False):
    App.__init__(self, 'principal')
    self.csv_ruta = ''
    self.csv_decimal = ''
    self.csv_indice = False
    self.stats = PrincipalStats(stats_path)

    self.show_trace_in_console = True

    self.aux_capital_final_previo = 0
    self.aux_ganancias = []
    self.aux_perdidas = []

    self.porc_para_considerarlo_ganancias = 0.01

  def __del__(self):
    pass

  """
  Configuración del Backtesting
  """
  def configs(self, external_source = {}):
    self.csv_ruta = external_source.get('ruta_csv')
    self.csv_decimal = external_source.get('decimal')

    return {
      'capital_inicial': external_source.get('capital_inicial'),
      'nombre_accion': external_source.get('nombre_accion'),
      'directorio_salida': external_source.get('directorio_salida'),
      'rango_media': external_source.get('rango_media'),
      'deltas_precio_compra': external_source.get('delta_precio_compra'),
      'deltas_precio_venta': external_source.get('delta_precio_venta'),
      'cant_decimales': 2,
      'columnas': {
        'apertura': 'apertura',
        'cierre': 'cierre',
        'maximo': 'maximo',
        'minimo': 'minimo'
      }
    }


  """
  Configurar el DataFrame de origen
  """
  def configurar_data_frame_entrada(self):
    if (not(self.csv_indice)):
      return pd.read_csv(self.csv_ruta, decimal=self.csv_decimal, index_col=self.csv_indice)
    else:
      return pd.read_csv(self.csv_ruta, decimal=self.csv_decimal)

  """
  Eventos Principales
  """

  # Hooks del proceso
  def inicio_backtesting(self, hook):
    self.stats.capital_inicial = hook.contexto.capital_inicial

  def inicio_proceso_cotizacion_actual(self, hook):
    pass

  def fin_proceso_cotizacion_actual(self, hook):
    pass

  def fin_backtesting(self, hook):

    self.stats.ganancia_promedio = sum(self.aux_ganancias) / len(self.aux_ganancias)
    self.stats.mayor_ganancia = max(self.aux_ganancias)
    self.stats.perdida_promedio = sum(self.aux_perdidas) / len(self.aux_perdidas)
    self.stats.mayor_perdida = min(self.aux_perdidas)

    self.stats.porc_trades_negativos =  (self.stats.cant_trades_negativos * 100 ) / self.stats.cant_trades
    self.stats.porc_trades_positivos =  (self.stats.cant_trades_positivos * 100 ) / self.stats.cant_trades

    self.stats.capital_final = hook.contexto.capital_final

    self.stats.export() # Exportamos a CSV las estadísticas

  def exportar(self, hook):
    hook.data_frame.to_csv(hook.base_path+'.backtesting.csv') # Exportamos el backtesting

  # Hooks de operaciones
  def calculo_media_movil(self, hook):
    pass

  def calculo_senial_compra_venta(self, hook):
    pass

  def emitir_orden_compra(self, hook):
    self.stats.cant_senial_compra = self.stats.cant_senial_compra + 1

  def ejecutar_orden_compra(self, hook):
    self.aux_capital_final_previo = hook.capital_final

  def emitir_orden_venta(self, hook):
    self.stats.cant_senial_venta = self.stats.cant_senial_venta + 1

  def ejecutar_orden_venta(self, hook):
    dif = hook.capital_final - self.aux_capital_final_previo

    self.stats.cant_trades = self.stats.cant_trades + 1
    
    porc =  hook.capital_final * (100 / self.aux_capital_final_previo)

    if(porc > (100 + self.porc_para_considerarlo_ganancias)):
      self.stats.cant_trades_positivos = self.stats.cant_trades_positivos + 1
      self.aux_ganancias.append(dif)
    else:
      self.stats.cant_trades_negativos = self.stats.cant_trades_negativos + 1
      self.aux_perdidas.append(dif)

    self.aux_capital_final_previo = 0

  def no_cotizo(self, hook):
    pass

  def en_espera(self, hook):
    self.stats.cant_dias_en_espera = self.stats.cant_dias_en_espera + 1

  def fin_trade(self, hook):
    if(hook.cotizo_precio_compra):
      self.stats.cant_veces_que_cotizo = self.stats.cant_veces_que_cotizo + 1
