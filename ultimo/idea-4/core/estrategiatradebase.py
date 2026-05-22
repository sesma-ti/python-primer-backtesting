"""
ESTRATEGIA DE TRADE

Una estrategia de trade tiene un ciclo de vida definido:
  1) Antes del testeo (before_test): Se ejecuta una vez antes de iterar sobre cada registro
  2) Durante el testeo (on_test): Se ejecuta con cada cotización
  3) Luego del testeo (after_test): Se ejecuta una vez luego de terminar la iteración

"""

class EstrategiaTradeBase():
  def __init__(self):
    self.bt = False

  def set_bt(self, bt):
    self.bt = bt

  def before_test(self):
    pass

  def on_test(self, cot_actual):
    pass

  def after_test(self):
    pass
