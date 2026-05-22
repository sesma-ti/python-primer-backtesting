import pandas as pd
import numpy as np

class BacktestingContext():
  def __init__(self) -> None:
    self.data = []

  def get(self, key):
    for d in self.data:
      if(d.get('key') == key):
        return d.get('val')
    return None

  def set(self, key, val):
    if(self.get(key) == None):
      # Crear
      self.data.append({
        'key': key,
        'val': val
      })
    else:
      # Leer
      for d in self.data:
        if(d.get('key') == key):
          d.get('val') == val

    return self

class Backtesting():
  
  def __init__(self, nombre_accion = '', ruta_csv = '', caracter_decimal = '', directorio_salida = '', cols = { 'fecha': 'fecha', 'cierre': 'cierre', 'apertura': 'apertura', 'maximo': 'maximo', 'minimo': 'minimo' }):
    self.contexto = BacktestingContext()

    self.cols = cols
    self.directorio_salida = directorio_salida
    self.nombre_accion = nombre_accion

    self.df = pd.read_csv(ruta_csv, decimal=caracter_decimal)

    self.df.index = pd.MultiIndex.from_frame(pd.DataFrame({ 'nro': self.df.index, 'fecha': pd.to_datetime(self.df[self.cols.get('fecha')]) }))

    self.estrategia = False

  def indicadores(self, indicatorFuncArray):
    for indFunc in indicatorFuncArray:
      indFunc(self)
    return self

  def estrategia_trade(self, EstrategiaTrade):
    self.estrategia = EstrategiaTrade
    self.estrategia.set_bt(self)
    return self

  def iniciar(self):
    self.estrategia.before_test()
    
    for index, cot_actual in self.df.iterrows():
      self.estrategia.on_test(cot_actual)

    self.estrategia.after_test()

  def exportar(self):
    base_path = self.directorio_salida + self.nombre_accion
    self.df.round(2).to_csv(base_path + '.backtesting.csv')