# Prueba unitaria del módulo relé + bomba (MicroPython, ESP32)
# Objetivo: comprobar que el relé conmuta con la señal de 3,3 V del ESP32
# y que la bomba arranca con la pila de 9 V.
# IMPORTANTE: la PCB v1.0 conecta la entrada del relé a D2 (GPIO2),
# pero src/main.py usa GPIO22. Pon aquí el pin que realmente esté cableado.
# Estado: [FALTA: ejecutar y anotar resultados en evidencias/pruebas.md]
from machine import Pin
import time

PIN_RELE = 22        # cambiar a 2 si se usa la PCB v1.0 sin modificar
RELE_ON = 0          # módulos de relé típicos se activan en LOW
RELE_OFF = 1

rele = Pin(PIN_RELE, Pin.OUT)
rele.value(RELE_OFF)

for i in range(3):
    print("Ciclo", i + 1, ": rele ON 2 s")
    rele.value(RELE_ON)
    time.sleep(2)
    print("rele OFF 3 s (¿se apaga del todo? ¿se escucha el clic?)")
    rele.value(RELE_OFF)
    time.sleep(3)
print("Fin de la prueba")
