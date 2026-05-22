"""
Módulo INDICADORES.

Este módulo contiene todos indicadores intercambiables.
En vez de hacer todo el proceso en un solo lado, definimos
índices o indicadores de rendimiento de forma separada.
Estos indicadores serán utilizados luego por una estrategia
"""

from core.indicadorbase import IndicadorBase

"""
Todos los indicadores deberán heredar la clase base IndicadorBase
"""

# Indicador de Media Movil Simple (con rango variable)
class MediaMovilSimpleIndicador(IndicadorBase):

  def __init__(self, nombre, long_media):
    super().__init__(nombre)
    self.long_media = long_media

  def createIndicator(self, bt):
    bt.df[self.nombre] = bt.df[bt.cols.get('cierre')].rolling(window = self.long_media).mean()


# Indicador de Señal de Compra/Venta
class SenialCompraVentaIndicador(IndicadorBase):

  def __init__(self, nombre, campo_precio, media = ('nombre', 10)):
    super().__init__(nombre)
    self.campo_media = media[0]
    self.long_media = media[1]
    self.campo_precio = campo_precio

  def createIndicator(self, bt):
    df = bt.df
    col_precio = bt.cols.get(self.campo_precio)
    col_media = self.campo_media

    df[self.nombre] = 0

    def generar_senial_cv(cot_actual):
      if(cot_actual.name[0] >= self.long_media):
        precio = cot_actual[col_precio]
        media = cot_actual[col_media]
        prev = df.loc[cot_actual.name[0] - 1][self.nombre][0]
        prev_prev = df.loc[cot_actual.name[0] - 2][self.nombre][0]
        actual = ''

        senial_final = False

        if(precio <= media):
            actual = "VENTA"
        else:
            actual = "COMPRA"
            
        if(prev != actual and prev != prev_prev):
            senial_final = prev
        else:   
            senial_final = actual

        df.loc[cot_actual.name[0], self.nombre] = senial_final

    bt.df.apply(generar_senial_cv, axis=1)



# Indicador de Señal de Cambio de Tendencia
class SenialCambioIndicador(IndicadorBase):

  def __init__(self, nombre, senial_cv_campo, media = ('nombre', 10)):
    super().__init__(nombre)
    self.senial_cv_campo = senial_cv_campo
    self.media = media

  def createIndicator(self, bt):
    df = bt.df

    def generar_senial_cambio(cot_actual):
      indice = cot_actual.name[0]
      if(indice >= self.media[1]):
        senial_actual = df.loc[indice][self.senial_cv_campo][0]
        senial_previa = df.loc[indice - 1][self.senial_cv_campo][0]
        df.loc[indice, self.nombre] = senial_actual != senial_previa

    bt.df.apply(generar_senial_cambio, axis=1)

