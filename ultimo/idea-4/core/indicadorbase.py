class IndicadorBase():
  def __init__(self, nombre) -> None:
    self.nombre  = nombre

  # El método createIndicator es el que necesita el Backtesting para registrar este indicador
  def createIndicator(self, bt):
    return bt