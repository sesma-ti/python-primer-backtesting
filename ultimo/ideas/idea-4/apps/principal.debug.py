import pandas as pd
from core.app import App

class PrincipalStats():
    capital_inicial = 0
    capital_final = 0
    cant_trades = 0
    cant_trades_positivos = 0
    porc_trades_positivos = 0
    cant_trades_negativos = 0
    porc_trades_negativos = 0
    mayor_ganancia = 0
    mayor_perdida = 0
    ganancia_promedio = 0
    perdida_promedio = 0
    porc_mayor_ganancia = 0
    porc_mayor_perdida = 0
    variacion_anual_capital = 0
    cant_senial_compra = 0
    cant_senial_compra = 0
    cant_veces_que_cotizo = 0
    cant_dias_en_espera = 0
    promedio_anual_ganancia = 0

    def __init__(self, output):
        self.path = output
    
    def export(self):

      pd.Series({
        'cantidad_trades': self.cant_trades,
        'cantidad_trades_positivos': self.cant_trades_positivos,
        'cantidad_trades_negativos': self.cant_trades_negativos,
        'mayor_ganancia': self.mayor_ganancia,
        'mayor_perdida': self.mayor_perdida,
        'ganancia_promedio': self.ganancia_promedio,
        'perdida_promedio': self.perdida_promedio
      }).to_csv(self.path, sep=' ')



class PrincipalApp(App):
  
  def __init__(self, stats_path='', log_path=False):
    App.__init__(self, 'principal')
    self.csv_ruta = ''
    self.csv_decimal = ''
    self.csv_indice = False
    self.stats = PrincipalStats(stats_path)

    self.log_path = log_path
    self.log = open(log_path, 'a') if self.log_path != False else False

    self.show_trace_in_console = True

    self.aux_capital_final_previo = 0

    self.ganancias = []
    self.perdidas = []
    self.cant_trades = 0
    self.cant_trades_positivos = 0
    self.cant_trades_negativos = 0

    self.porc_para_considerarlo_ganancias = 0.01

  def __del__(self):
    self.log.close() if self.log_path != False else False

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
    print(hook) if self.show_trace_in_console != False else False
    self.log.write(hook.__str__()) if self.log_path != False else False

  def inicio_proceso_cotizacion_actual(self, hook):
    print(hook) if self.show_trace_in_console != False else False
    self.log.write(hook.__str__()) if self.log_path != False else False

  def fin_proceso_cotizacion_actual(self, hook):
    print(hook) if self.show_trace_in_console != False else False
    self.log.write(hook.__str__()) if self.log_path != False else False

  def fin_backtesting(self, hook):
    print(hook) if self.show_trace_in_console != False else False
    self.log.write(hook.__str__()) if self.log_path != False else False

    self.stats.export() # Exportamos a CSV las estadísticas

  def exportar(self, hook):
    print(hook) if self.show_trace_in_console != False else False
    self.log.write(hook.__str__()) if self.log_path != False else False
    hook.data_frame.to_csv(hook.base_path+'.backtesting.csv') # Exportamos el backtesting

  # Hooks de operaciones
  def calculo_media_movil(self, hook):
    print(hook) if self.show_trace_in_console != False else False
    self.log.write(hook.__str__()) if self.log_path != False else False

  def calculo_senial_compra_venta(self, hook):
    print(hook) if self.show_trace_in_console != False else False
    self.log.write(hook.__str__()) if self.log_path != False else False

  def emitir_orden_compra(self, hook):
    print(hook) if self.show_trace_in_console != False else False
    self.log.write(hook.__str__()) if self.log_path != False else False

  def ejecutar_orden_compra(self, hook):
    print(hook) if self.show_trace_in_console != False else False
    self.log.write(hook.__str__()) if self.log_path != False else False

    self.aux_capital_final_previo = hook.capital_final

  def emitir_orden_venta(self, hook):
    print(hook) if self.show_trace_in_console != False else False
    self.log.write(hook.__str__()) if self.log_path != False else False

  def ejecutar_orden_venta(self, hook):
    print(hook) if self.show_trace_in_console != False else False
    self.log.write(hook.__str__()) if self.log_path != False else False

    dif = hook.capital_final - self.aux_capital_final_previo
    self.cant_trades = self.cant_trades + 1
    porc =  hook.capital_final * (100 / self.aux_capital_final_previo)
    if(porc > (100 + self.porc_para_considerarlo_ganancias)):
      self.cant_trades_positivos = self.cant_trades_positivos + 1
      self.ganancias.append(dif)
    else:
      self.cant_trades_negativos = self.cant_trades_negativos + 1
      self.perdidas.append(dif)
    self.aux_capital_final_previo = 0

  def no_cotizo(self, hook):
    print(hook) if self.show_trace_in_console != False else False
    self.log.write(hook.__str__()) if self.log_path != False else False

  def en_espera(self, hook):
    print(hook) if self.show_trace_in_console != False else False
    self.log.write(hook.__str__()) if self.log_path != False else False

  def fin_trade(self, hook):
    print(hook) if self.show_trace_in_console != False else False
    self.log.write(hook.__str__()) if self.log_path != False else False
