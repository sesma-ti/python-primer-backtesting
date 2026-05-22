"""
Evolution Investing :: Backtesting Simple

By: Sebastian Ledesma
"""

"""
El programa consta de tres partes bien definidas:
  * Backtesting: Es el proceso principal
  * Indicadores: Permite agregar columnas calculadas para facilitar el análisis
  * Estrategias: Son procesos reutilizables para definir la decisión financiera a tomar
"""
from core.backtesting import Backtesting
from indicadores.generales import MediaMovilSimpleIndicador, SenialCompraVentaIndicador, SenialCambioIndicador
from estrategias.idea4 import Idea4EstrategiaTrade
from ui.ui import Ui


def createBacktesting(media, capital_inicial, decimal, ruta_csv, nombre_accion, delta_compra, delta_venta, directorio_salida):
  # Configuramos las opciones globales
  bt = Backtesting(
    caracter_decimal=decimal,
    directorio_salida=directorio_salida,
    nombre_accion=nombre_accion,
    ruta_csv=ruta_csv
  )

  # Mediante el método "indicadores", definimos todos los indicadores a utilizar.
  # La particularidad de este método es que los indicadores son completamente extensibles
  # e intercambiables. Los indicadores estarán disponibles en el orden en el que se ingresen
  bt.indicadores([
    MediaMovilSimpleIndicador('media_movil', media).createIndicator,
    SenialCompraVentaIndicador('senial_cv', 'apertura', ('media_movil', media)).createIndicator,
    SenialCambioIndicador('senial_cambio', 'senial_cv', ('media_movil', media)).createIndicator
  ])

  # Un Backtesting tiene muchos indicadores y una sola estrategia. Sin embargo,
  # al poder separar la estrategia del backtesting, logramos mayor independencia.
  # Esto facilitaría, por ejemplo, aplicar diferentes estrategias para diferentes
  # periodos de una sola cotización
  bt.estrategia_trade(Idea4EstrategiaTrade(
    delta_compra=delta_compra,
    delta_venta=delta_venta,
    capital_inicial=capital_inicial,
    long_media=media,
    ruta_reporte=directorio_salida+nombre_accion+'.estadisticas.txt'
  ))

  # La función a iniciar ejecuta la estrategia dada suministrando los indicadores necesarios
  bt.iniciar()

  # La función exportar crea el .csv con el resultado del backtesting
  bt.exportar()


def click_handler(options):

    csv_ruta = options.get('csv_ruta')
    csv_decimal = options.get('csv_decimal')
    directorio_salida = options.get('directorio_salida')
    pruebas = options.get('pruebas')

    for i in range(len(pruebas)):
      prueba = pruebas[i]

      if(prueba.get('capital_inicial') == 0):
          continue

      createBacktesting(
        media=prueba.get('rango_media'),
        capital_inicial=prueba.get('capital_inicial'),
        decimal=csv_decimal,
        ruta_csv=csv_ruta,
        nombre_accion=prueba.get('nombre'),
        delta_compra=prueba.get('deltas_precio_compra')[0],
        delta_venta=prueba.get('deltas_precio_venta')[0],
        directorio_salida=directorio_salida
      )


if (__name__ == '__main__'):
    Ui(click_handler).start()
