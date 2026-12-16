from machine import Pin, ADC
import time

# Pines de conexión
PIN_SENSOR = 34  # Pin analógico ADC1 para el sensor de humedad
PIN_RELE = 22    # Pin digital para el relé

# Calibración (ajustada a tus valores: seco = ~2.8V, húmedo = ~1.58V)
# En ESP32 (ADC de 12 bits: 0 a 4095 para 0V a 3.3V):
VALOR_SECO = 3475
VALOR_HUMEDO = 1960

# Configuración de riego
UMBRAL_RIEGO = 50    # Riega si la humedad baja del 50%
TIEMPO_RIEGO = 5     # Tiempo de riego en segundos
INTERVALO = 10       # Lectura cada 10 segundos

# Lógica del relé (muchos relés azules se activan en LOW / 0)
RELE_ON = 0
RELE_OFF = 1

# Inicialización de pines
rele = Pin(PIN_RELE, Pin.OUT)
rele.value(RELE_OFF)  # Asegurar bomba apagada al iniciar

sensor = ADC(Pin(PIN_SENSOR))
sensor.atten(ADC.ATTN_11DB)  # Permite leer el rango completo de 0V a ~3.3V

def mapear_valor(x, in_min, in_max, out_min, out_max):
    return int((x - in_min) * (out_max - out_min) / (in_max - in_min) + out_min)

while True:
    # Tomar 7 lecturas para promediar y evitar ruido
    suma = 0
    for _ in range(7):
        suma += sensor.read()
        time.sleep_ms(50)
    lectura_cruda = suma // 7

    # Convertir lectura a porcentaje y limitar entre 0 y 100%
    humedad = mapear_valor(lectura_cruda, VALOR_SECO, VALOR_HUMEDO, 0, 100)
    humedad = max(0, min(100, humedad))

    print(f"Lectura cruda: {lectura_cruda} | Humedad: {humedad}%")

    # Activar bomba si la humedad está por debajo del umbral
    if humedad < UMBRAL_RIEGO:
        print(f"Humedad baja. Encendiendo bomba por {TIEMPO_RIEGO} segundos...")
        rele.value(RELE_ON)
        time.sleep(TIEMPO_RIEGO)
        rele.value(RELE_OFF)
        print("Bomba apagada.")

    time.sleep(INTERVALO)
