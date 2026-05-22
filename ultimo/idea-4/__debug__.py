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
from estrategias.investing import InvestingEstrategiaTrade

# Configuramos las opciones globales
bt = Backtesting(
  caracter_decimal='.',
  directorio_salida='test/',
  nombre_accion='GGAL',
  ruta_csv='test/GGAL.csv'
)

# Mediante el método "indicadores", definimos todos los indicadores a utilizar.
# La particularidad de este método es que los indicadores son completamente extensibles
# e intercambiables. Los indicadores estarán disponibles en el orden en el que se ingresen
bt.indicadores([
  MediaMovilSimpleIndicador('media_10', 10).createIndicator,
  SenialCompraVentaIndicador('senial_cv', 'cierre', ('media_10', 10)).createIndicator,
  SenialCambioIndicador('senial_cambio', 'senial_cv', ('media_10', 10)).createIndicator
])

# Un Backtesting tiene muchos indicadores y una sola estrategia. Sin embargo,
# al poder separar la estrategia del backtesting, logramos mayor independencia.
# Esto facilitaría, por ejemplo, aplicar diferentes estrategias para diferentes
# periodos de una sola cotización
bt.estrategia_trade(InvestingEstrategiaTrade(
  delta_compra=0.01,
  delta_venta=0.02,
  capital_inicial=10000,
  long_media=10,
  ruta_reporte='test/GGAL.estadisticas.txt'
))

# La función a iniciar ejecuta la estrategia dada suministrando los indicadores necesarios
bt.iniciar()

# La función exportar crea el .csv con el resultado del backtesting
bt.exportar()