# Prueba unitaria del sensor capacitivo de humedad (MicroPython, ESP32)
# Objetivo: medir la lectura cruda en seco, en tierra húmeda y en agua,
# para calibrar VALOR_SECO y VALOR_HUMEDO de src/main.py.
# Uso: copiar a la placa (Thonny) y ejecutar con la bomba DESCONECTADA.
# Estado: [FALTA: ejecutar y anotar resultados en evidencias/pruebas.md]
from machine import Pin, ADC
import time

PIN_SENSOR = 34              # D34 en la PCB (net SOIL_AO)
sensor = ADC(Pin(PIN_SENSOR))
sensor.atten(ADC.ATTN_11DB)  # rango aprox. 0-3.3 V

N = 20
while True:
    lecturas = []
    for _ in range(N):
        lecturas.append(sensor.read())
        time.sleep_ms(50)
    prom = sum(lecturas) // N
    print("prom={} min={} max={} ~{:.2f} V".format(
        prom, min(lecturas), max(lecturas), prom * 3.3 / 4095))
    time.sleep(1)
