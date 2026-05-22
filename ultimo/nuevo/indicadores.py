"""
Módulo INDICADORES.

Este módulo contiene todos indicadores intercambiables.
En vez de hacer todo el proceso en un solo lado, definimos
índices o indicadores de rendimiento de forma separada.
Estos indicadores serán utilizados luego por una estrategia
"""

import pandas as pd

"""
Todos los indicadores deberán heredar la clase base IndicadorBase
"""
class IndicadorBase():
  def __init__(self, nombre) -> None:
    self.nombre  = nombre

  # El método createIndicator es el que necesita el Backtesting para registrar este indicador
  def createIndicator(self, bt):
    return bt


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
    col_precio = self.campo_precio
    col_media = self.campo_media

    seniales = pd.Series(data=0, index=df.index)

    for index, cot in df.iterrows():
      if(index[0] >= self.long_media):
        precio = cot[col_precio]
        media = cot[col_media]
        prev = seniales.loc[index[0] - 1][0]
        prev_prev = seniales.loc[index[0] - 2][0]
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

        seniales.loc[index[0]] = senial_final


    df[self.nombre] = seniales


# Indicador de Señal de Cambio de Tendencia
class SenialCambioIndicador(IndicadorBase):

  def __init__(self, nombre, senial_cv_campo, media = ('nombre', 10)):
    super().__init__(nombre)
    self.senial_cv_campo = senial_cv_campo
    self.media = media

  def createIndicator(self, bt):
    df = bt.df

    seniales = pd.Series(data=0, index=df.index)

    for index, cot in df.iterrows():
      if(index[0] >= self.media[1]):
        senial_actual = df.loc[index[0]][self.senial_cv_campo][0]
        senial_previa = df.loc[index[0] - 1][self.senial_cv_campo][0]
        seniales.loc[index[0]] = senial_actual != senial_previa

    df[self.nombre] = seniales
