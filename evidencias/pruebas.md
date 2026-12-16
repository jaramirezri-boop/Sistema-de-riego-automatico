# Registro de pruebas

Llenar con datos reales. Si una prueba falla, se anota igual: también es evidencia.

## Sensor de humedad (`src/pruebas/prueba_sensor_humedad.py`)

| Condición | Lectura cruda promedio | Voltaje aprox. | Observaciones |
|---|---|---|---|
| Al aire (seco) | [FALTA] | | |
| Tierra seca | [FALTA] | | |
| Tierra recién regada | [FALTA] | | |
| En agua (hasta la línea) | [FALTA] | | |

El código actual usa `VALOR_SECO = 3475` (~2,8 V) y `VALOR_HUMEDO = 1960` (~1,58 V). [FALTA: confirmar en qué condiciones se midieron.]

## Relé y bomba (`src/pruebas/prueba_rele_bomba.py`)

| Pregunta | Resultado |
|---|---|
| Pin usado (D2 o GPIO22) | [FALTA] |
| ¿El relé se activa con 3,3 V? | [FALTA] |
| ¿El relé se apaga del todo en OFF? | [FALTA] |
| ¿La bomba arranca con la pila 9 V? | [FALTA] |
| ¿Cuántos ciclos de riego aguanta la pila? | [FALTA] |

## Sistema completo (`src/main.py`)

| Prueba | Resultado |
|---|---|
| Tierra seca → ¿riega 5 s y para? | [FALTA] |
| Tierra húmeda → ¿no riega? | [FALTA] |
| ¿El ESP32 se reinicia cuando arranca la bomba? | [FALTA] |
