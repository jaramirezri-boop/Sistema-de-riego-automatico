# Sistema de riego automático con ESP32

Proyecto del curso **Taller de Ingeniería Electrónica (UNAL)**. Un ESP32 lee la humedad del suelo con un sensor capacitivo y, si baja del 50 %, activa una bomba de agua mediante un módulo relé durante 5 segundos.

La documentación completa está en la [Wiki](https://github.com/jaramirezri-boop/Sistema-de-riego-automatico/wiki).

## Estructura del repositorio

| Carpeta | Contenido |
|---|---|
| `src/` | `main.py`: programa principal (MicroPython). |
| `src/pruebas/` | Pruebas unitarias del sensor y del relé/bomba. |
| `hardware/pcb/` | Diseño de la PCB en KiCad (`.kicad_pcb`) e imagen del ruteo. |
| `hardware/esquematico/` | Esquemático en PDF, PNG y SVG. |
| `docs/diagramas/` | Diagramas de bloques (versión ESP32 y versión inicial con Arduino Uno). |
| `docs/wiki/` | Copia de las páginas de la Wiki. |
| `case/` | Archivos del case. |
| `evidencias/` | Fotos y registro de pruebas. |

## Hardware

ESP32 DevKit V1 (30 pines), sensor capacitivo de humedad, módulo relé de 5 V, minibomba de agua alimentada con una pila de 9 V.

> **Aviso:** la PCB v1.0 conecta la entrada del relé al pin **D2**, pero `src/main.py` usa **GPIO22**. Hay que unificarlos antes de montar la placa.

## Cómo cargar el programa

1. Instalar el firmware de MicroPython en el ESP32.
2. Con Thonny, copiar `src/main.py` a la placa con el nombre `main.py` (se ejecuta solo al encender).
3. Ver las lecturas en el monitor serie.
