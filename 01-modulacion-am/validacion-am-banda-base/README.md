# Validación Estática y Simulación en Banda Base AM DSB-LC

## Descripción y Objetivo

Validar matemáticamente y en banda base la cadena completa transmisor-receptor AM DSB-LC (sin necesidad de conectar hardware físico), comprobando tipos de datos, tasas de muestreo, correlación del audio recuperado y relación señal a ruido (SNR).

## Archivos Incluidos

- `validacion_banda_base.py` — Script auxiliar Python.
- `validacion_estatica.py` — Script auxiliar Python.
- `PRUEBA_1KHZ_NORMALIZADA.wav` — Archivo de audio de prueba.
- `PRUEBA_CHIRP_FULLSCALE.wav` — Archivo de audio de prueba.
- `validacion_banda_base_rx.png` — Captura de pantalla / resultado gráfico.
- `validacion_banda_base_tx.png` — Captura de pantalla / resultado gráfico.
- `validacion_chirp_fullscale_rx.png` — Captura de pantalla / resultado gráfico.
- `validacion_chirp_fullscale_tx.png` — Captura de pantalla / resultado gráfico.

## Requisitos de Software y Hardware

- **Software:** GNU Radio 3.10.12.0, Python 3, `numpy`, `scipy`, `matplotlib`, `pyyaml`.
- **Hardware:** No requiere hardware SDR (validación pura en banda base Python/GNU Radio).
- **Compatibilidad:** GNU Radio 3.10+ (`grcc 3.10.12.0`). Scripts ejecutados y verificados.

## Procedimiento de Instalación y Ejecución

1. Instala **GNU Radio 3.10+** (en Windows se recomienda `radioconda`; en Linux `apt install gnuradio` junto con `soapysdr-tools` / `gr-osmosdr` / `gr-iio` según corresponda).
2. Ejecuta `python validacion_estatica.py` y `python validacion_banda_base.py` desde el entorno Python de GNU Radio.

## Resultados Esperados y Estado de Validación

Ejecución verificada de `validacion_banda_base.py`: correlación de `0.999781` y SNR estimada de `33.58 dB` para el tono normalizado de prueba (`PRUEBA_1KHZ_NORMALIZADA.wav`). `validacion_estatica.py` verifica las 17 reglas de compatibilidad TX/RX (`all_ok: true`).

## Capturas de Pantalla

### `validacion_banda_base_rx.png`

![validacion_banda_base_rx.png](./validacion_banda_base_rx.png)

### `validacion_banda_base_tx.png`

![validacion_banda_base_tx.png](./validacion_banda_base_tx.png)

### `validacion_chirp_fullscale_rx.png`

![validacion_chirp_fullscale_rx.png](./validacion_chirp_fullscale_rx.png)

### `validacion_chirp_fullscale_tx.png`

![validacion_chirp_fullscale_tx.png](./validacion_chirp_fullscale_tx.png)

## Solución de Problemas Frecuentes

- **Falta de librerías Python:** Instala `numpy`, `scipy`, `matplotlib` y `pyyaml` dentro del entorno Python de GNU Radio (`radioconda`).
- **Probar con otro WAV:** Define la variable de entorno `VALIDACION_WAV` apuntando a un WAV mono a 48 kHz.
