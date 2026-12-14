# Receptores FM con Sintonía Desplazada (+400 kHz) para HackRF One y RTL-SDR

## Descripción y Objetivo

Demodular FM de banda ancha (`103.8 MHz`) utilizando `osmocom Source` y un `Frequency Xlating FIR Filter` desplazado `+400 kHz` respecto al oscilador local, eliminando el pico DC central típico de los receptores cuadráticos SDR.

## Archivos Incluidos

- `rx_fm_hackrf.grc` — Diagrama de bloques GNU Radio Companion.
- `rx_fm_rtlsdr.grc` — Diagrama de bloques GNU Radio Companion.
- `rx_fm_hackrf.png` — Captura de pantalla / resultado gráfico.
- `rx_fm_rtlsdr.png` — Captura de pantalla / resultado gráfico.

## Diagrama y Estructura de Bloques (`rx_fm_hackrf.grc`)

```text
sdr (osmosdr_source) [:0] ---> [:0] filtro_canal (freq_xlating_fir_filter_xxx)
filtro_canal (freq_xlating_fir_filter_xxx) [:0] ---> [:0] wfm_rx (analog_wfm_rcv)
filtro_canal (freq_xlating_fir_filter_xxx) [:0] ---> [:0] espectro (qtgui_freq_sink_x)
wfm_rx (analog_wfm_rcv) [:0] ---> [:0] vol (blocks_multiply_const_vxx)
vol (blocks_multiply_const_vxx) [:0] ---> [:0] parlante (audio_sink)
vol (blocks_multiply_const_vxx) [:0] ---> [:0] audio_scope (qtgui_time_sink_x)
```

### Parámetros y Variables (`rx_fm_hackrf.grc`)

| Variable / Control | Tipo | Valor / Rango | Descripción |
|---|---|---|---|
| `samp_rate` | `variable` | `2400000` | Variable de configuración |
| `offset` | `variable` | `400000` | Variable de configuración |
| `hackrf_rx` | `variable` | `"hackrf=1"` | Variable de configuración |
| `freq_mhz` | `variable_qtgui_range` | 103.8 (rango 88..108, paso 0.1) | Frecuencia (MHz) |
| `volumen` | `variable_qtgui_range` | 0.7 (rango 0..2, paso 0.05) | Volumen |
| `rf_amp` | `variable_qtgui_range` | 0 (rango 0..14, paso 14) | Amplificador RF (dB) |
| `lna_gain` | `variable_qtgui_range` | 16 (rango 0..40, paso 8) | Ganancia LNA (dB) |
| `vga_gain` | `variable_qtgui_range` | 20 (rango 0..62, paso 2) | Ganancia VGA (dB) |

### Explicación de Bloques Utilizados (`rx_fm_hackrf.grc`)

| Bloque (`id`) | Función en la Topología |
|---|---|
| `variable_low_pass_filter_taps` | Generador de coeficientes FIR paso bajo almacenados en variable. |
| `osmosdr_source` | Controlador clásico de recepción Osmocom (gr-osmosdr) compatible con RTL-SDR y HackRF One. |
| `freq_xlating_fir_filter_xxx` | Filtro FIR con traslación de frecuencia y diezmado para sintonizar canales desplazados y evitar el pico DC. |
| `analog_wfm_rcv` | Demodulador FM de banda ancha mono con detector en cuadratura, diezmado a audio y desénfasis de 75 µs. |
| `blocks_multiply_const_vxx` | Amplificador o atenuador lineal que multiplica la señal por una constante escalar. |
| `audio_sink` | Salida hacia la tarjeta de sonido del sistema operativo a la frecuencia de muestreo configurada. |
| `qtgui_freq_sink_x` | Analizador de espectro en tiempo real (FFT) basado en Qt GUI. |
| `qtgui_time_sink_x` | Osciloscopio temporal basado en Qt GUI. |

## Diagrama y Estructura de Bloques (`rx_fm_rtlsdr.grc`)

```text
sdr (osmosdr_source) [:0] ---> [:0] filtro_canal (freq_xlating_fir_filter_xxx)
filtro_canal (freq_xlating_fir_filter_xxx) [:0] ---> [:0] wfm_rx (analog_wfm_rcv)
filtro_canal (freq_xlating_fir_filter_xxx) [:0] ---> [:0] espectro (qtgui_freq_sink_x)
wfm_rx (analog_wfm_rcv) [:0] ---> [:0] vol (blocks_multiply_const_vxx)
vol (blocks_multiply_const_vxx) [:0] ---> [:0] parlante (audio_sink)
vol (blocks_multiply_const_vxx) [:0] ---> [:0] audio_scope (qtgui_time_sink_x)
```

### Parámetros y Variables (`rx_fm_rtlsdr.grc`)

| Variable / Control | Tipo | Valor / Rango | Descripción |
|---|---|---|---|
| `samp_rate` | `variable` | `2400000` | Variable de configuración |
| `offset` | `variable` | `400000` | Variable de configuración |
| `rtl_dev` | `variable` | `"rtl=0"` | Variable de configuración |
| `freq_mhz` | `variable_qtgui_range` | 103.8 (rango 88..108, paso 0.1) | Frecuencia (MHz) |
| `volumen` | `variable_qtgui_range` | 0.7 (rango 0..2, paso 0.05) | Volumen |
| `rf_gain` | `variable_qtgui_range` | 30 (rango 0..49.6, paso 0.1) | Ganancia RF (dB) |

### Explicación de Bloques Utilizados (`rx_fm_rtlsdr.grc`)

| Bloque (`id`) | Función en la Topología |
|---|---|
| `variable_low_pass_filter_taps` | Generador de coeficientes FIR paso bajo almacenados en variable. |
| `osmosdr_source` | Controlador clásico de recepción Osmocom (gr-osmosdr) compatible con RTL-SDR y HackRF One. |
| `freq_xlating_fir_filter_xxx` | Filtro FIR con traslación de frecuencia y diezmado para sintonizar canales desplazados y evitar el pico DC. |
| `analog_wfm_rcv` | Demodulador FM de banda ancha mono con detector en cuadratura, diezmado a audio y desénfasis de 75 µs. |
| `blocks_multiply_const_vxx` | Amplificador o atenuador lineal que multiplica la señal por una constante escalar. |
| `audio_sink` | Salida hacia la tarjeta de sonido del sistema operativo a la frecuencia de muestreo configurada. |
| `qtgui_freq_sink_x` | Analizador de espectro en tiempo real (FFT) basado en Qt GUI. |
| `qtgui_time_sink_x` | Osciloscopio temporal basado en Qt GUI. |

## Requisitos de Software y Hardware

- **Software:** GNU Radio 3.10+ con `gr-osmosdr`.
- **Hardware:** HackRF One (`rx_fm_hackrf.grc`) o RTL-SDR (`rx_fm_rtlsdr.grc`).
- **Compatibilidad:** GNU Radio 3.8 / 3.10+ con `gr-osmosdr`. Compilado en 3.10.12.0.

## Procedimiento de Instalación y Ejecución

1. Instala **GNU Radio 3.10+** (en Windows se recomienda `radioconda`; en Linux `apt install gnuradio` junto con `soapysdr-tools` / `gr-osmosdr` / `gr-iio` según corresponda).
2. Descarga o clona este repositorio y abre `rx_fm_hackrf.grc` en **GNU Radio Companion** (`gnuradio-companion`).
3. Verifica la ruta de archivos `.wav` si aplica (por defecto apuntan de forma relativa a esta misma carpeta).
4. Presiona **F5** (Generar) y **F6** (Ejecutar / Play) para iniciar la ejecución.

## Resultados Esperados y Estado de Validación

Ambos `.grc` compilaron sin errores en `grcc 3.10.12.0`. Incluye capturas de los diagramas (`rx_fm_hackrf.png`, `rx_fm_rtlsdr.png`). Prueba RF física pendiente sin hardware conectado.

## Capturas de Pantalla

### `rx_fm_hackrf.png`

![rx_fm_hackrf.png](./rx_fm_hackrf.png)

### `rx_fm_rtlsdr.png`

![rx_fm_rtlsdr.png](./rx_fm_rtlsdr.png)

## Solución de Problemas Frecuentes

- **Ganancias de HackRF RX:** `rf_amp` (0 o 14 dB), `lna_gain` (0–40 dB en pasos de 8 dB) y `vga_gain` (0–62 dB en pasos de 2 dB).
