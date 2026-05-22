"""
MODULO ESTRATEGIAS DE TRADES

Una estrategia de trade tiene un ciclo de vida definido:
  1) Antes del testeo (before_test): Se ejecuta una vez antes de iterar sobre cada registro
  2) Durante el testeo (on_test): Se ejecuta con cada cotización
  3) Luego del testeo (after_test): Se ejecuta una vez luego de terminar la iteración

"""
import numpy as np
import pandas as pd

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


"""
Estrategia de Trade de Evolution Investing (R)

Esta estrategia define los indicadores y parámetros necesarios para
definir la orden a ejecutar y las consecuencias de dicha orden.

Esta estrategia soporta estadísticas de rendimiento por trade.


"""
class InvestingEstrategiaTrade(EstrategiaTradeBase):
  def __init__(self, delta_compra, delta_venta, capital_inicial, long_media, ruta_reporte):
    super().__init__()
    self.long_media = long_media
    self.delta_compra = delta_compra
    self.delta_venta = delta_venta
    self.capital_inicial = capital_inicial
    self.capital_final = capital_inicial
    self.capital_final_ideal = capital_inicial
    self.cant_acciones = 0
    self.cant_acciones_ideal = 0
    self.stats = InvestingEstrategiaTradeStats(ruta_reporte)

    self.aux_capital_final_previo = 0
    self.aux_ganancias = []
    self.aux_perdidas = []

    self.porc_para_considerarlo_ganancias = 0.01

  def before_test(self):
    df = self.bt.df
    df['etapa_trade'] = 0
    df['precio_compra'] = 0
    df['precio_venta'] = 0
    df['cant_acciones'] = 0
    df['capital_final'] = 0
    df['cant_acciones_ideal'] = 0
    df['capital_final_ideal'] = 0
    df['notas'] = 0

    # Estadisticas :: Inicio del backtesting
    self.stats.capital_inicial = self.capital_inicial


  def on_test(self, cot_actual):

    if(cot_actual.name[0] >= self.long_media):

      df = self.bt.df

      notas = ''

      senial_cv = cot_actual['senial_cv']
      senial_cambio = cot_actual['senial_cambio']
      indice = cot_actual.name
      
      apertura = cot_actual[self.bt.cols.get('apertura')]
      
      maximo = cot_actual[self.bt.cols.get('maximo')]
      minimo = cot_actual[self.bt.cols.get('minimo')]
      cierre = cot_actual[self.bt.cols.get('cierre')]

      precio_compra = np.round(apertura - (apertura * self.delta_compra), decimals=2)

      cotizo_compra = False

      if(indice[0] + 1  < len(df.index)):
          cot_siguiente = df.loc[indice[0] + 1]
          precio_compra_siguiente = np.round(cot_siguiente[self.bt.cols.get('apertura')][0] - (cot_siguiente[self.bt.cols.get('apertura')][0] * self.delta_compra), decimals=2)

          cotizo_compra = (precio_compra_siguiente <= cot_siguiente[self.bt.cols.get('maximo')][0]) and (precio_compra_siguiente >= cot_siguiente[self.bt.cols.get('minimo')][0])
          
      else:
          cotizo_compra = (precio_compra <= maximo) and (precio_compra >= minimo)

      precio_venta = np.round(cierre, decimals=2)

      if (
        senial_cambio ==  True and
        senial_cv == "COMPRA" and
        cotizo_compra
      ):
        # Etapa de Compra
        etapa_actual = "COMPRAR"
        precio_compra = ''
        precio_venta = ''

        # Estadisticas :: Cuando se emite orden de compra
        self.stats.cant_senial_compra = self.stats.cant_senial_compra + 1

      elif (
        senial_cambio ==  False and
        senial_cv == "COMPRA"
      ):
        # Etapa de Mantener
        etapa_actual = "MANTENER"

        prev_etapa = df.loc[indice[0] - 1]['etapa_trade'][0]

        if(prev_etapa == "COMPRAR"):
            # Estadisticas :: Cuando se ejecuta orden de compra
            self.aux_capital_final_previo = self.capital_final


            self.cant_acciones = np.round(self.capital_final / precio_compra)
            self.cant_acciones_ideal = np.round(self.capital_final_ideal / minimo)
            self.capital_final_ideal = 0
            self.capital_final = 0

        else:
            precio_compra = ''
            precio_venta = ''

      elif (
        self.cant_acciones > 0 and
        senial_cambio ==  True and
        senial_cv == "VENTA"
      ):
        # Etapa de Vender
        etapa_actual = "VENDER"
        precio_compra = ''
        precio_venta = ''

        # Estadisticas :: Cuando se emite orden de venta
        self.stats.cant_senial_venta = self.stats.cant_senial_venta + 1

      elif (
        (self.cant_acciones == 0 and
        self.capital_final > 0) or
        (senial_cv == "VENTA" and 
        senial_cambio == False) or
        not(cotizo_compra)
      ):
        # Etapa de Esperar
        etapa_actual = "MANTENER"

        prev_etapa = df.loc[indice[0] - 1]['etapa_trade'][0]

        if(prev_etapa == "VENDER"):

            aux_precio_venta = np.round(apertura + (apertura * self.delta_venta), decimals=2)

            if(maximo >= aux_precio_venta and minimo <= aux_precio_venta):
                precio_venta = np.round(aux_precio_venta, decimals=2)

            self.capital_final = np.round(self.cant_acciones * precio_venta)
            self.cant_acciones = 0
            self.capital_final_ideal = np.round(self.cant_acciones_ideal * maximo)
            self.cant_acciones_ideal = 0

            # Estadisticas :: Cuando se ejecuta orden de venta
            dif = self.capital_final - self.aux_capital_final_previo

            self.stats.cant_trades = self.stats.cant_trades + 1
            
            porc =  self.capital_final * (100 / self.aux_capital_final_previo)
            if(porc > (100 + self.porc_para_considerarlo_ganancias)):
              
              self.stats.cant_trades_positivos = self.stats.cant_trades_positivos + 1
              self.aux_ganancias.append(dif)
            else:
              self.stats.cant_trades_negativos = self.stats.cant_trades_negativos + 1
              self.aux_perdidas.append(dif)

            self.aux_capital_final_previo = 0


        else:
            precio_compra = ''
            precio_venta = ''    
        
        if(not(cotizo_compra)):
          notas += "No cotizó el precio de compra | "
          # Estadisticas :: Cuando no cotizó

        # Estadisticas :: Cuando estuvo en espera
        self.stats.cant_dias_en_espera = self.stats.cant_dias_en_espera + 1

      etapa_trade_previa = df.loc[indice[0] - 1]['etapa_trade'][0]
          
      if(etapa_trade_previa == "COMPRAR"):
          etapa_actual = "MANTENER"
          notas += "Se sobreescribió la etapa | "
      elif(etapa_trade_previa == "VENDER"):
          etapa_actual = "ESPERAR"
          notas += "Se sobreescribió la etapa | "

      # Estadisticas :: Cuando terminó un ciclo de Trade
      if(cotizo_compra):
        self.stats.cant_veces_que_cotizo = self.stats.cant_veces_que_cotizo + 1

      df.loc[indice[0], 'etapa_trade'] = etapa_actual
      df.loc[indice[0], 'precio_compra'] = precio_compra
      df.loc[indice[0], 'precio_venta'] = precio_venta
      df.loc[indice[0], 'cant_acciones'] = self.cant_acciones
      df.loc[indice[0], 'capital_final'] = self.capital_final
      df.loc[indice[0], 'cant_acciones_ideal'] = self.cant_acciones_ideal
      df.loc[indice[0], 'capital_final_ideal'] = self.capital_final_ideal
      df.loc[indice[0], 'notas'] = notas



  def after_test(self):
    df = self.bt.df
    df['variacion_precio_compra'] = str(self.delta_compra)
    df['variacion_precio_venta'] = str(self.delta_compra)
    df['accion'] = self.bt.nombre_accion

    # Estadisticas :: Fin del backtesting
    

    self.stats.ganancia_promedio = sum(self.aux_ganancias) / len(self.aux_ganancias)
    self.stats.mayor_ganancia = max(self.aux_ganancias)
    self.stats.perdida_promedio = sum(self.aux_perdidas) / len(self.aux_perdidas)
    self.stats.mayor_perdida = min(self.aux_perdidas)

    self.stats.porc_trades_negativos =  (self.stats.cant_trades_negativos * 100 ) / self.stats.cant_trades
    self.stats.porc_trades_positivos =  (self.stats.cant_trades_positivos * 100 ) / self.stats.cant_trades

    self.stats.capital_final = self.capital_final

    self.stats.export() # Exportamos a CSV las estadísticas


class InvestingEstrategiaTradeStats():
    capital_inicial = 0 # HECHO
    capital_final = 0 # HECHO
    cant_trades = 0 # HECHO
    cant_trades_positivos = 0 # HECHO
    porc_trades_positivos = 0 # HECHO
    cant_trades_negativos = 0 # HECHO
    porc_trades_negativos = 0 # HECHO
    mayor_ganancia = 0 # HECHO
    mayor_perdida = 0 # HECHO
    ganancia_promedio = 0 # HECHO
    perdida_promedio = 0 # HECHO
    porc_mayor_ganancia = 0 # Porcentaje respecto de QUE?
    porc_mayor_perdida = 0 # Porcentaje respecto de QUE?
    variacion_anual_capital = 0 # Falta
    cant_senial_compra = 0 # HECHO
    cant_senial_venta = 0 # HECHO
    cant_veces_que_cotizo = 0 # HECHO
    cant_dias_en_espera = 0 # HECHO
    promedio_anual_ganancia = 0 # Falta 

    def __init__(self, output):
      self.path = output
    
    def export(self):
      pd.Series({
        'capital_inicial:': self.capital_inicial,
        'capital_final:': self.capital_final,
        'cantidad_trades:': self.cant_trades,
        'cantidad_trades_positivos:': self.cant_trades_positivos,
        'porc_trades_positivos:': self.porc_trades_positivos,
        'cantidad_trades_negativos:': self.cant_trades_negativos,
        'porc_trades_negativos:': self.porc_trades_negativos,
        'mayor_ganancia:': self.mayor_ganancia,
        'mayor_perdida:': self.mayor_perdida,
        'ganancia_promedio:': self.ganancia_promedio,
        'perdida_promedio:': self.perdida_promedio,
        'porc_mayor_ganancia:': self.porc_mayor_ganancia,
        'porc_mayor_perdida:': self.porc_mayor_perdida,
        'cant_senial_compra:': self.cant_senial_compra,
        'cant_sential_venta:': self.cant_senial_venta,
        'cant_veces_que_cotizo:': self.cant_veces_que_cotizo,
        'cant_dias_en_espera:': self.cant_dias_en_espera,
        'promedio_anual_ganancia:': self.promedio_anual_ganancia,
        'variacion_anual_capital:': self.variacion_anual_capital
      }).to_csv(self.path, sep=' ')
