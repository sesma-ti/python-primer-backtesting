import numpy as np

from .hooks import CalculoMediaMovilHook, CalculoSenialCompraVentaHook, EmitirOrdenCompraHook, EjecutarOrdenCompraHook, EmitirOrdenVentaHook, EjecutarOrdenVentaHook, NoCotizoPrecioCompraHook, EnEsperaHook, FinTradeHook

class Operations():
    def __init__(self, df, globales, hookHandler):
        self.dataFrame = df
        self.globales = globales
        self.hooks = hookHandler

    def __str__(self):
        return "Operaciones disponibles: media_movil, senial_compra_venta, etapa_trade"
    
    def media_movil(self, actual_index):
        rango = self.dataFrame.iloc[actual_index - self.globales.rango_media: actual_index][self.globales.COL_CIERRE]
        
        self.hooks.dispatch(CalculoMediaMovilHook(rango=rango, media=rango.mean()))
        
        return rango.mean()
    
    def senial_compra_venta(self, actual_index, media_movil):
        cierre = self.dataFrame .iloc[actual_index][self.globales.COL_CIERRE]
        prev = self.dataFrame.iloc[actual_index - 1]['senial_compra_venta']
        prev_prev = self.dataFrame.iloc[actual_index - 2]['senial_compra_venta']
        actual = ''

        senial_final = False

        if(cierre <= media_movil):
            actual = self.globales.SENIAL_CV_VENTA
        else:
            actual = self.globales.SENIAL_CV_COMPRA
        
        if(prev != actual and prev != prev_prev):
            senial_final = prev
        else:   
            senial_final = actual
    
        self.hooks.dispatch(CalculoSenialCompraVentaHook(media_movil, cierre, senial_final, prev, prev_prev))

        return senial_final
    
    def etapa_trade_actual(self, actual_index, senial_cv, senial_cambio):

        cotizo_compra = False

        cot_actual = self.dataFrame.iloc[actual_index]

        precio_compra = np.round(cot_actual[self.globales.COL_APERTURA] - (cot_actual[self.globales.COL_APERTURA] * self.globales.deltas_precio_compra[0]), decimals=self.globales.cant_decimales)

        if(actual_index + 1  < len(self.dataFrame.index)):
            cot_siguiente = self.dataFrame.iloc[actual_index + 1]
            precio_compra_siguiente = np.round(cot_siguiente[self.globales.COL_APERTURA] - (cot_siguiente[self.globales.COL_APERTURA] * self.globales.deltas_precio_compra[0]), decimals=self.globales.cant_decimales)
            cotizo_compra = (precio_compra_siguiente <= cot_siguiente[self.globales.COL_MAXIMO]) and (precio_compra_siguiente >= cot_siguiente[self.globales.COL_MINIMO])
            
        else:
            cotizo_compra = (precio_compra <= cot_actual[self.globales.COL_MAXIMO]) and (precio_compra >= cot_actual[self.globales.COL_MINIMO])

        precio_venta = np.round(cot_actual[self.globales.COL_CIERRE], decimals=self.globales.cant_decimales)


        etapa_trade_actual = False


        if(
            senial_cv == self.globales.SENIAL_CV_COMPRA and 
            senial_cambio == self.globales.SENIAL_CAMBIO_CAMBIO and 
            cotizo_compra
        ):
            etapa_trade_actual = self.globales.ETAPA_TRADE_COMPRAR    
            precio_compra = ''
            precio_venta = ''

            self.hooks.dispatch(EmitirOrdenCompraHook(precio_compra, cot_actual[self.globales.COL_MAXIMO], cot_actual[self.globales.COL_MINIMO], cotizo_compra))
            
        elif(
            senial_cv == self.globales.SENIAL_CV_COMPRA and 
            senial_cambio == self.globales.SENIAL_CAMBIO_NOCAMBIO 
        ):
            prev_etapa = self.dataFrame.iloc[actual_index - 1]['etapa_trade']

            if(prev_etapa == self.globales.ETAPA_TRADE_COMPRAR):
                self.globales.cant_acciones = np.round(self.globales.capital_final / precio_compra)
                self.globales.capital_final = 0
                self.globales.cant_acciones_ideal = np.round(self.globales.capital_final_ideal / cot_actual[self.globales.COL_MINIMO])
                self.globales.capital_final_ideal = 0
                
                self.hooks.dispatch(EjecutarOrdenCompraHook(
                    cant_acciones=self.globales.cant_acciones,
                    capital_final=self.globales.capital_final,
                    cotizo=cotizo_compra,
                    precio_compra=precio_compra,
                    etapa_actual=self.globales.ETAPA_TRADE_MANTENER,
                    etapa_previa=prev_etapa
                ))
            else:
                precio_compra = ''
                precio_venta = ''

            etapa_trade_actual = self.globales.ETAPA_TRADE_MANTENER
            
            
        elif(
            self.globales.cant_acciones > 0 and
            senial_cv == self.globales.SENIAL_CV_VENTA and 
            senial_cambio == self.globales.SENIAL_CAMBIO_CAMBIO
        ):            
            etapa_trade_actual = self.globales.ETAPA_TRADE_VENDER
            
            precio_compra = ''
            precio_venta = ''

            self.hooks.dispatch(EmitirOrdenVentaHook())

        elif(
            (self.globales.cant_acciones == 0 and
            self.globales.capital_final > 0) or
            (senial_cv == self.globales.SENIAL_CV_VENTA and 
            senial_cambio == self.globales.SENIAL_CAMBIO_NOCAMBIO) or
            not(cotizo_compra)
        ):
            prev_etapa = self.dataFrame.iloc[actual_index - 1]['etapa_trade']
            if(prev_etapa == self.globales.ETAPA_TRADE_VENDER):
                aux_precio_venta = np.round(cot_actual[self.globales.COL_APERTURA] + (cot_actual[self.globales.COL_APERTURA] * self.globales.deltas_precio_venta[0]), decimals=self.globales.cant_decimales)

                if(cot_actual[self.globales.COL_MAXIMO] >= aux_precio_venta and cot_actual[self.globales.COL_MINIMO] <= aux_precio_venta):
                    precio_venta = np.round(aux_precio_venta, decimals=self.globales.cant_decimales)

                self.globales.capital_final = np.round(self.globales.cant_acciones * precio_venta)
                self.globales.cant_acciones = 0
                self.globales.capital_final_ideal = np.round(self.globales.cant_acciones_ideal * cot_actual[self.globales.COL_MAXIMO])
                self.globales.cant_acciones_ideal = 0

                self.hooks.dispatch(EjecutarOrdenVentaHook(
                    apertura=cot_actual[self.globales.COL_APERTURA],
                    capital_final=self.globales.capital_final,
                    cierre=np.round(cot_actual[self.globales.COL_CIERRE], decimals=self.globales.cant_decimales),
                    delta_venta=self.globales.deltas_precio_venta[0],
                    maximo=cot_actual[self.globales.COL_MAXIMO],
                    minimo=cot_actual[self.globales.COL_MINIMO],
                    precio_venta=precio_venta
                ))
            else:
                precio_compra = ''
                precio_venta = ''    
            
            if(not(cotizo_compra)):
                self.hooks.dispatch(NoCotizoPrecioCompraHook(precio_compra, cot_actual[self.globales.COL_MAXIMO], cot_actual[self.globales.COL_MINIMO]))
                
            etapa_trade_actual = self.globales.ETAPA_TRADE_ESPERAR
            self.hooks.dispatch(EnEsperaHook())
    
    
        etapa_trade_previa = self.dataFrame.iloc[actual_index - 1]['etapa_trade']
        
        if(etapa_trade_previa == self.globales.ETAPA_TRADE_COMPRAR):
            etapa_trade_actual = self.globales.ETAPA_TRADE_MANTENER
        elif(etapa_trade_previa == self.globales.ETAPA_TRADE_VENDER):
            etapa_trade_actual = self.globales.ETAPA_TRADE_ESPERAR


        self.hooks.dispatch(FinTradeHook(etapa_trade_actual, precio_compra, precio_venta))

        return [
            etapa_trade_actual,
            precio_compra,
            precio_venta
        ]
