# Receptor FM Estéreo RTL-SDR con Demodulador PLL (`WBFM Receive PLL`)

## Descripción y Objetivo

Demodular emisoras FM comerciales en estéreo (decodificando piloto de 19 kHz y subportadora L-R de 38 kHz mediante `WBFM Receive PLL`) a `2.048 MS/s` con salida estéreo de 2 canales.

## Archivos Incluidos

- `RTL_SDR_rcv.grc` — Diagrama de bloques GNU Radio Companion.

## Diagrama y Estructura de Bloques (`RTL_SDR_rcv.grc`)

```text
analog_wfm_rcv_pll_0 (analog_wfm_rcv_pll) [:0] ---> [:0] blocks_multiply_const_vxx_0_0 (blocks_multiply_const_vxx)
analog_wfm_rcv_pll_0 (analog_wfm_rcv_pll) [:1] ---> [:0] blocks_multiply_const_vxx_0_0_0 (blocks_multiply_const_vxx)
blocks_multiply_const_vxx_0_0 (blocks_multiply_const_vxx) [:0] ---> [:0] audio_sink_0 (audio_sink)
blocks_multiply_const_vxx_0_0_0 (blocks_multiply_const_vxx) [:0] ---> [:1] audio_sink_0 (audio_sink)
rational_resampler_xxx_0 (rational_resampler_xxx) [:0] ---> [:0] analog_wfm_rcv_pll_0 (analog_wfm_rcv_pll)
soapy_rtlsdr_source_0 (soapy_rtlsdr_source) [:0] ---> [:0] qtgui_freq_sink_x_0 (qtgui_freq_sink_x)
soapy_rtlsdr_source_0 (soapy_rtlsdr_source) [:0] ---> [:0] qtgui_time_sink_x_0 (qtgui_time_sink_x)
soapy_rtlsdr_source_0 (soapy_rtlsdr_source) [:0] ---> [:0] rational_resampler_xxx_0 (rational_resampler_xxx)
```

### Parámetros y Variables (`RTL_SDR_rcv.grc`)

| Variable / Control | Tipo | Valor / Rango | Descripción |
|---|---|---|---|
| `freq` | `variable_qtgui_range` | 102.1e6 (rango 87.9e6..107.9e6, paso 200e3) | Frequency |
| `rfGain` | `variable_qtgui_range` | 10 (rango 0..50, paso 1) | RF Gain (db) |
| `samp_rate` | `variable` | `2048000` | Variable de configuración |
| `volume` | `variable_qtgui_range` | 0.2 (rango 0..1.0, paso 0.05) | Volume |

### Explicación de Bloques Utilizados (`RTL_SDR_rcv.grc`)

| Bloque (`id`) | Función en la Topología |
|---|---|
| `analog_wfm_rcv_pll` | Demodulador FM estéreo con enganche de fase (PLL) para piloto de 19 kHz, subportadora de 38 kHz y desénfasis. |
| `audio_sink` | Salida hacia la tarjeta de sonido del sistema operativo a la frecuencia de muestreo configurada. |
| `blocks_multiply_const_vxx` | Amplificador o atenuador lineal que multiplica la señal por una constante escalar. |
| `qtgui_freq_sink_x` | Analizador de espectro en tiempo real (FFT) basado en Qt GUI. |
| `qtgui_time_sink_x` | Osciloscopio temporal basado en Qt GUI. |
| `rational_resampler_xxx` | Filtro polifásico racional para interpolación y/o diezmado entre tasas de muestreo. |
| `soapy_rtlsdr_source` | Controlador de recepción para dongles RTL-SDR mediante SoapySDR. |

## Requisitos de Software y Hardware

- **Software:** GNU Radio 3.10+ con `gr-soapy` y `SoapyRTLSDR`.
- **Hardware:** Dongle RTL-SDR.
- **Compatibilidad:** GNU Radio 3.10+ (`gr-soapy`). Compilado sin errores en 3.10.12.0.

## Procedimiento de Instalación y Ejecución

1. Instala **GNU Radio 3.10+** (en Windows se recomienda `radioconda`; en Linux `apt install gnuradio` junto con `soapysdr-tools` / `gr-osmosdr` / `gr-iio` según corresponda).
2. Descarga o clona este repositorio y abre `RTL_SDR_rcv.grc` en **GNU Radio Companion** (`gnuradio-companion`).
3. Verifica la ruta de archivos `.wav` si aplica (por defecto apuntan de forma relativa a esta misma carpeta).
4. Presiona **F5** (Generar) y **F6** (Ejecutar / Play) para iniciar la ejecución.

## Resultados Esperados y Estado de Validación

Compilación verificada en `grcc 3.10.12.0`. Prueba RF física pendiente sin hardware conectado.

## Solución de Problemas Frecuentes

- **Sonido entrecortado:** Comprueba que tu tarjeta de audio acepte `48000 Hz` estéreo y `ok_to_block = False` si hay ligeras diferencias de reloj.
