# Receptor FM (WBFM Mono) con RTL-SDR vía SoapySDR

## Descripción y Objetivo

Recibir y demodular señales WBFM mono a `103.8 MHz` (`2.4 MS/s` → `240 kHz` → `48 kHz`) usando `Soapy RTLSDR Source` con ganancia RF manual (sin AGC), filtro pasa bajos de 100 kHz, demodulador `WBFM Receive` mono con desénfasis de 75 µs y salida a tarjeta de sonido.

## Archivos Incluidos

- `receptor_fm_rtlsdr.grc` — Diagrama de bloques GNU Radio Companion.
- `captura_receptor_grc.png` — Captura de pantalla / resultado gráfico.

## Diagrama y Estructura de Bloques (`receptor_fm_rtlsdr.grc`)

```text
blocks_multiply_const_vxx_0 (blocks_multiply_const_vxx) [:0] ---> [:0] audio_sink_0 (audio_sink)
soapy_rtlsdr_source_0 (soapy_rtlsdr_source) [:0] ---> [:0] low_pass_filter_0 (low_pass_filter)
soapy_rtlsdr_source_0 (soapy_rtlsdr_source) [:0] ---> [:0] qtgui_freq_sink_x_0 (qtgui_freq_sink_x)
soapy_rtlsdr_source_0 (soapy_rtlsdr_source) [:0] ---> [:0] qtgui_waterfall_sink_x_0 (qtgui_waterfall_sink_x)
low_pass_filter_0 (low_pass_filter) [:0] ---> [:0] analog_wfm_rcv_0 (analog_wfm_rcv)
analog_wfm_rcv_0 (analog_wfm_rcv) [:0] ---> [:0] blocks_multiply_const_vxx_0 (blocks_multiply_const_vxx)
```

### Parámetros y Variables (`receptor_fm_rtlsdr.grc`)

| Variable / Control | Tipo | Valor / Rango | Descripción |
|---|---|---|---|
| `freq` | `variable_qtgui_range` | 103.8 (rango 88..108, paso 0.1) | Frecuencia (MHz) |
| `rf_gain` | `variable_qtgui_range` | 15 (rango 0..49, paso 1) | Ganancia RF (dB) |
| `samp_rate` | `variable` | `2400000.0` | Variable de configuración |
| `vol` | `variable_qtgui_range` | 0.2 (rango 0..1, paso 0.05) | Volumen Audio |

### Explicación de Bloques Utilizados (`receptor_fm_rtlsdr.grc`)

| Bloque (`id`) | Función en la Topología |
|---|---|
| `audio_sink` | Salida hacia la tarjeta de sonido del sistema operativo a la frecuencia de muestreo configurada. |
| `blocks_multiply_const_vxx` | Amplificador o atenuador lineal que multiplica la señal por una constante escalar. |
| `low_pass_filter` | Filtro FIR paso bajo (con soporte de diezmado entero y ventana Hamming/Kaiser). |
| `qtgui_freq_sink_x` | Analizador de espectro en tiempo real (FFT) basado en Qt GUI. |
| `qtgui_waterfall_sink_x` | Espectrograma en cascada (tiempo-frecuencia) basado en Qt GUI. |
| `soapy_rtlsdr_source` | Controlador de recepción para dongles RTL-SDR mediante SoapySDR. |
| `analog_wfm_rcv` | Demodulador FM de banda ancha mono con detector en cuadratura, diezmado a audio y desénfasis de 75 µs. |

## Requisitos de Software y Hardware

- **Software:** GNU Radio 3.10+ con `gr-soapy` y `SoapyRTLSDR` (`grcc` 3.10.12.0).
- **Hardware:** Dongle RTL-SDR (RTL2832U) + antena FM o conexión atenuada al transmisor.
- **Compatibilidad:** GNU Radio 3.10+ (`gr-soapy`). Compilado sin errores en 3.10.12.0.

## Procedimiento de Instalación y Ejecución

1. Instala **GNU Radio 3.10+** (en Windows se recomienda `radioconda`; en Linux `apt install gnuradio` junto con `soapysdr-tools` / `gr-osmosdr` / `gr-iio` según corresponda).
2. Descarga o clona este repositorio y abre `receptor_fm_rtlsdr.grc` en **GNU Radio Companion** (`gnuradio-companion`).
3. Verifica la ruta de archivos `.wav` si aplica (por defecto apuntan de forma relativa a esta misma carpeta).
4. Presiona **F5** (Generar) y **F6** (Ejecutar / Play) para iniciar la ejecución.

## Resultados Esperados y Estado de Validación

Compilación verificada en `grcc 3.10.12.0` y compatible directamente con `emisor_fm_hackrf.grc`. Prueba RF física pendiente por ausencia de RTL-SDR conectado.

## Capturas de Pantalla

### `captura_receptor_grc.png`

![captura_receptor_grc.png](./captura_receptor_grc.png)

## Solución de Problemas Frecuentes

- **Audio distorsionado cerca del emisor:** Reduce `rf_gain` en el slider (mantiene `AGC = False` para evitar saturación).
- **No abre dispositivo:** Verifica `SoapySDRUtil --find="driver=rtlsdr"`.
