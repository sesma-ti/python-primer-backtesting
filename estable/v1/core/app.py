class App():
  
  def __init__(self, nombre):
    self.nombre = nombre

  """
  Configuración del Backtesting
  """
  def configs(self):
    return {
      'capital_inicial': 0,
      'nombre_accion': '',
      'directorio_salida': '',
      'rango_media': 3,
      'deltas_precio_compra': [],
      'deltas_precio_venta': [],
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
    return False

  """
  Eventos Principales
  """

  # Hooks del proceso
  def inicio_backtesting(self, hook):
    return hook

  def inicio_proceso_cotizacion_actual(self, hook):
    return hook

  def fin_proceso_cotizacion_actual(self, hook):
    return hook

  def fin_backtesting(self, hook):
    return hook

  def exportar(self, hook):
    return hook

  # Hooks de operaciones
  def calculo_media_movil(self, hook):
    return hook

  def calculo_senial_compra_venta(self, hook):
    return hook

  def emitir_orden_compra(self, hook):
    return hook

  def ejecutar_orden_compra(self, hook):
    return hook

  def emitir_orden_venta(self, hook):
    return hook

  def ejecutar_orden_venta(self, hook):
    return hook

  def no_cotizo(self, hook):
    return hook

  def en_espera(self, hook):
    return hook

  def fin_trade(self, hook):
    return hook
