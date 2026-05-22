def floatVal(obj, key):
  return float(obj[key].replace(',', '.'))

def buildSenialCompraVenta(cierre, senialcv_previa, senialcv_previaprevia, mediamovil, congruencia_compra): 
  #print(cierre, senialcv_previa, senialcv_previaprevia, mediamovil, congruencia_compra)
  #=IF(N23<>N22; N23; IF(E24>M24;IF(L24=1;"COMPRA";IF(N23="COMPRA";"COMPRA";"VENTA"));"VENTA"))
  if(senialcv_previa != senialcv_previaprevia):
    return senialcv_previa
  else:
    if(cierre > mediamovil):
      if(congruencia_compra == 1):
        return "COMPRA"
      else:
        if(senialcv_previa == "COMPRA"):
          return "COMPRA"
        else:
          return "VENTA"
    else:
      return "VENTA"