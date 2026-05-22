import numpy as np
import pandas as pd
from utils import floatVal, buildSenialCompraVenta

# Constantes
SENIAL_CV_VENTA = 'VENTA'
SENIAL_CV_COMPRA = 'COMPRA'

# Opciones
options = {
  'csvPath': 'csv/GGAL.csv',
  'porcCongruenciaCompra': 0.02,
  'porcCongruenciaVenta': 0.01,
  'primerSenialCompraVenta': SENIAL_CV_VENTA
}

# Proceso principal
df = pd.read_csv(options.get('csvPath'))
out_list = []

for i in df.index:
  actual = df.loc[i]

  reporte_auxcompra = floatVal(actual, 'apertura') + floatVal(actual, 'apertura') * options.get('porcCongruenciaCompra')
  reporte_auxventa = floatVal(actual, 'apertura') - floatVal(actual, 'apertura') * options.get('porcCongruenciaVenta')
  reporte_senialventa = 1 if floatVal(actual, 'minimo') < reporte_auxventa else 0
  reporte_senialcompra = 1 if floatVal(actual, 'maximo') < reporte_auxcompra else 0

  ip1 = (int)(i - 1 if (i - 1) >= 0 else 0)
  ip2 = (int)(i - 2 if (i - 2) >= 0 else 0)
  ip3 = (int)(i - 3 if (i - 3) >= 0 else 0)

  p1, p2, p3 = df.loc[ip1], df.loc[ip2], df.loc[ip3]

  reporte_mediamovil = (
    floatVal(p1, 'cierre') +
    floatVal(p2, 'cierre') +
    floatVal(p3, 'cierre')
  ) / 3

  reporte_senialcompraventa = ''
  
  # Sin Señal Compra Venta Previa
  if(i == 0):
    reporte_senialcompraventa = options.get('primerSenialCompraVenta')
  # Con Señal Compra Venta Previa
  else:
    scv_previa = out_list[i - 1].get('senialcompraventa') if i - 1 >= 0 else options.get('primerSenialCompraVenta')
    scv_previaprevia = out_list[i - 2].get('senialcompraventa') if i - 2 >= 0 else options.get('primerSenialCompraVenta')

    reporte_senialcompraventa = buildSenialCompraVenta(
      cierre=floatVal(actual, 'cierre'),
      senialcv_previa=scv_previa,
      senialcv_previaprevia=scv_previaprevia,
      mediamovil=reporte_mediamovil,
      congruencia_compra=reporte_senialcompra
    )

  out_list.append({
    'fechacotizacion': actual.fecha,
    'auxcompra': reporte_auxcompra,
    'auxventa': reporte_auxventa,
    'senialcompra': reporte_senialcompra,
    'senialventa': reporte_senialventa,
    'mediamovil': reporte_mediamovil,
    'senialcompraventa': reporte_senialcompraventa
  })

out_df = pd.DataFrame(out_list)
print(out_df)