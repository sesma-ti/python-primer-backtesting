import pandas as pd
from core.app import App

class PrincipalApp(App):
  
  def __init__(self, log_path=False):
    App.__init__(self, 'principal')
    self.csv_ruta = ''
    self.csv_decimal = ''
    self.csv_indice = False

    self.log_path = log_path
    self.log = open(log_path, 'a') if self.log_path != False else False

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
    print(hook)
    self.log.write(hook.__str__()) if self.log_path != False else False

  def inicio_proceso_cotizacion_actual(self, hook):
    print(hook)
    self.log.write(hook.__str__()) if self.log_path != False else False

  def fin_proceso_cotizacion_actual(self, hook):
    print(hook)
    self.log.write(hook.__str__()) if self.log_path != False else False

  def fin_backtesting(self, hook):
    print(hook)
    self.log.write(hook.__str__()) if self.log_path != False else False

  def exportar(self, hook):
    print(hook)
    self.log.write(hook.__str__()) if self.log_path != False else False
    hook.data_frame.to_csv(hook.base_path+'.backtesting.csv') # Backtesting

  # Hooks de operaciones
  def calculo_media_movil(self, hook):
    print(hook)
    self.log.write(hook.__str__()) if self.log_path != False else False

  def calculo_senial_compra_venta(self, hook):
    print(hook)
    self.log.write(hook.__str__()) if self.log_path != False else False

  def emitir_orden_compra(self, hook):
    print(hook)
    self.log.write(hook.__str__()) if self.log_path != False else False

  def ejecutar_orden_compra(self, hook):
    print(hook)
    self.log.write(hook.__str__()) if self.log_path != False else False

  def emitir_orden_venta(self, hook):
    print(hook)
    self.log.write(hook.__str__()) if self.log_path != False else False

  def ejecutar_orden_venta(self, hook):
    print(hook)
    self.log.write(hook.__str__()) if self.log_path != False else False

  def no_cotizo(self, hook):
    print(hook)
    self.log.write(hook.__str__()) if self.log_path != False else False

  def en_espera(self, hook):
    print(hook)
    self.log.write(hook.__str__()) if self.log_path != False else False

  def fin_trade(self, hook):
    print(hook)
    self.log.write(hook.__str__()) if self.log_path != False else False
