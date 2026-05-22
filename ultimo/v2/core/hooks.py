"""
La clase Hooks simplemente contiene todos los hooks disponibles
"""
class Hooks():
  # Hooks del proceso
  inicio_backtesting = 'inicio_backtesting'
  inicio_proceso_cotizacion_actual = 'inicio_proceso_cotizacion_actual'
  fin_proceso_cotizacion_actual = 'fin_proceso_cotizacion_actual'
  fin_backtesting = 'fin_backtesting'
  exportar = 'exportar'
  # Hooks de operaciones
  calculo_media_movil = 'calculo_media_movil'
  calculo_senial_compra_venta = 'obtener_senial_compra_venta'
  emitir_orden_compra = 'emitir_orden_compra'
  ejecutar_orden_compra = 'ejecutar_orden_compra'
  emitir_orden_venta = 'emitir_orden_venta'
  ejecutar_orden_venta = 'ejecutar_orden_venta'
  no_cotizo = 'no_cotizo'
  en_espera = 'en_espera'
  fin_trade = 'fin_trade'



"""
La clase HookHandler será la parte "extensible" del Backtesting.
Proveera al backtesting de "Hooks" o Ganchos para proveer mayor extensibilidad.
Estos ganchos del ciclo de vida y del bucle principal serán los puntos centrales para ampliarlo
"""
class HookHandler():
  
  def __init__(self):
    self.__dict__ = {
      Hooks.calculo_media_movil: set(),
      Hooks.calculo_senial_compra_venta: set(),
      Hooks.ejecutar_orden_compra: set(),
      Hooks.emitir_orden_compra: set(),
      Hooks.emitir_orden_venta: set(),
      Hooks.ejecutar_orden_venta: set(),
      Hooks.no_cotizo: set(),
      Hooks.en_espera: set(),
      Hooks.fin_trade: set(),
      Hooks.inicio_backtesting: set(),
      Hooks.inicio_proceso_cotizacion_actual: set(),
      Hooks.fin_proceso_cotizacion_actual: set(),
      Hooks.fin_backtesting: set(),
      Hooks.exportar: set()
    }

  def dispatch(self, hook):
    calls = self.__dict__.get(hook.tipo)
    for call in calls:
      call(hook)

  def addHookCallback(self, hook_type, callback):
    self.__dict__.get(hook_type).add(callback)
    return self


"""
La clase BaseHook es la clase base de todos los hooks
"""
class BaseHook():
  def __init__(self, tipo):
    self.tipo = tipo

  def __str__(self):
    out = ""
    for prop in self.__dict__:
      out = out + "[ "+self.__class__.__name__+" ] " + prop + ": " + self.__dict__.get(prop).__str__() + "\n"
    return out

"""
Hooks de Proceso
"""
class InicioBacktestingHook(BaseHook):
  def __init__(self, contexto, dataframe, operaciones):
    super().__init__(Hooks.inicio_backtesting)
    self.contexto = contexto
    self.dataFrame = dataframe
    self.operaciones = operaciones

class InicioProcesoCotizacionActualHook(BaseHook):
  def __init__(self, indice, cotizacion):
    super().__init__(Hooks.inicio_proceso_cotizacion_actual)
    self.indice = indice
    self.cotizacion = cotizacion

class FinProcesoCotizacionActualHook(BaseHook):
  def __init__(self, cotizacion):
    super().__init__(Hooks.fin_proceso_cotizacion_actual)
    self.cotizacion = cotizacion

class FinBacktestingHook(BaseHook):
  def __init__(self, data_frame, contexto):
    super().__init__(Hooks.fin_backtesting)
    self.data_frame = data_frame
    self.contexto = contexto

class ExportarHook(BaseHook):
  def __init__(self, base_path, data_frame):
    super().__init__(Hooks.exportar)
    self.data_frame = data_frame
    self.base_path = base_path

"""
Hooks de Operaciones
"""
class CalculoMediaMovilHook(BaseHook):
  def __init__(self, media, rango):
    super().__init__(Hooks.calculo_media_movil)
    self.media = media
    self.rango = rango

class CalculoSenialCompraVentaHook(BaseHook):
  def __init__(self, media, cierre, senial_actual, senial_previa, senial_previa_previa):
    super().__init__(Hooks.calculo_senial_compra_venta)
    self.media = media
    self.cierre = cierre
    self.senial_actual = senial_actual
    self.senial_previa = senial_previa
    self.senial_previa_previa = senial_previa_previa

class EmitirOrdenCompraHook(BaseHook):
  def __init__(self, precio_compra, maximo, minimo, cotizo):
    super().__init__(Hooks.emitir_orden_compra)
    self.precio_compra = precio_compra
    self.maximo = maximo
    self.minimo = minimo
    self.cotizo = cotizo

class EjecutarOrdenCompraHook(BaseHook):
  def __init__(self, cant_acciones, capital_final, cotizo ,etapa_actual, etapa_previa, precio_compra):
    super().__init__(Hooks.ejecutar_orden_compra)
    self.cant_acciones = cant_acciones
    self.capital_final = capital_final
    self.etapa_actual = etapa_actual
    self.cotizo = cotizo
    self.etapa_previa = etapa_previa
    self.precio_compra = precio_compra

class EmitirOrdenVentaHook(BaseHook):
  def __init__(self):
    super().__init__(Hooks.emitir_orden_venta)

class EjecutarOrdenVentaHook(BaseHook):
  def __init__(self, apertura, cierre, maximo, minimo, delta_venta, precio_venta, capital_final):
    super().__init__(Hooks.ejecutar_orden_venta)
    self.apertura = apertura
    self.cierre = cierre
    self.maximo = maximo
    self.minimo = minimo
    self.delta_venta = delta_venta
    self.precio_venta = precio_venta
    self.capital_final = capital_final

class NoCotizoPrecioCompraHook(BaseHook):
  def __init__(self, precio_compra, maximo, minimo):
    super().__init__(Hooks.no_cotizo)
    self.precio_compra = precio_compra
    self.maximo = maximo
    self.minimo = minimo

class EnEsperaHook(BaseHook):
  def __init__(self):
    super().__init__(Hooks.en_espera)

class FinTradeHook(BaseHook):
  def __init__(self, etapa_trade, precio_compra, precio_venta, cotizo_precio_compra):
    super().__init__(Hooks.fin_trade)
    self.etapa_trade = etapa_trade
    self.precio_compra = precio_compra
    self.precio_venta = precio_venta
    self.cotizo_precio_compra = cotizo_precio_compra