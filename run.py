from app.signal.analyzer import Analyzer
from app.analizador.analizador import Analizador
from app.puertos import Puertos
from app.graficador.graficador import GraficadorFFT

puertos = Puertos()
raspberry = Analyzer()

# Mostrar puertos disponibles
puertos_disponibles = puertos.puertos_disponibles()
for puerto in puertos_disponibles:
    print(puerto)

muestras = raspberry.leer_valores()
print(f"Recibiendo {len(muestras)} muestras")

if len(muestras) > 1:
    ff = Analizador(muestras)
    graficos = GraficadorFFT(muestras)
    graficos.graficar()
    complejos = ff.fft()
else:
    print("No hay muestras que analizar")