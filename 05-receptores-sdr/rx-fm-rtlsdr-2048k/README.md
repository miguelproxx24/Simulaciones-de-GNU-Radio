# Receptor FM Mono RTL-SDR a 2.048 MS/s (Rational Resampler 3/32)

## Descripción y Objetivo

Demodular radiodifusión FM mono comercial (`87.7–107.9 MHz`, paso `200 kHz`) capturando a `2.048 MS/s` y convirtiendo la tasa a `192 kHz` mediante un `Rational Resampler` (`3 / 32`) antes de `WBFM Receive` (`decim = 4` → `48 kHz`).

## Archivos Incluidos

- `RTL_SDR_FM_Receiver.grc` — Diagrama de bloques GNU Radio Companion.

## Diagrama y Estructura de Bloques (`RTL_SDR_FM_Receiver.grc`)

```text
soapy_rtlsdr_source_0 (soapy_rtlsdr_source) [:0] ---> [:0] qtgui_time_sink_x_0 (qtgui_time_sink_x)
soapy_rtlsdr_source_0 (soapy_rtlsdr_source) [:0] ---> [:0] qtgui_freq_sink_x_0 (qtgui_freq_sink_x)
soapy_rtlsdr_source_0 (soapy_rtlsdr_source) [:0] ---> [:0] rational_resampler_xxx_0 (rational_resampler_xxx)
rational_resampler_xxx_0 (rational_resampler_xxx) [:0] ---> [:0] analog_wfm_rcv_0 (analog_wfm_rcv)
analog_wfm_rcv_0 (analog_wfm_rcv) [:0] ---> [:0] blocks_multiply_const_vxx_0 (blocks_multiply_const_vxx)
blocks_multiply_const_vxx_0 (blocks_multiply_const_vxx) [:0] ---> [:0] audio_sink_0 (audio_sink)
```

### Parámetros y Variables (`RTL_SDR_FM_Receiver.grc`)

| Variable / Control | Tipo | Valor / Rango | Descripción |
|---|---|---|---|
| `samp_rate` | `variable` | `2048000` | Variable de configuración |
| `freq` | `variable_qtgui_range` | 88.5e6 (rango 87.7e6..107.9e6, paso 200e3) | Center Frequency |
| `rfGain` | `variable_qtgui_range` | 10 (rango 0..50, paso 1) | RF Gain (dB) |
| `volume` | `variable_qtgui_range` | -6 (rango -100..10, paso 0.1) | Volume (dB) |

### Explicación de Bloques Utilizados (`RTL_SDR_FM_Receiver.grc`)

| Bloque (`id`) | Función en la Topología |
|---|---|
| `soapy_rtlsdr_source` | Controlador de recepción para dongles RTL-SDR mediante SoapySDR. |
| `qtgui_time_sink_x` | Osciloscopio temporal basado en Qt GUI. |
| `qtgui_freq_sink_x` | Analizador de espectro en tiempo real (FFT) basado en Qt GUI. |
| `rational_resampler_xxx` | Filtro polifásico racional para interpolación y/o diezmado entre tasas de muestreo. |
| `analog_wfm_rcv` | Demodulador FM de banda ancha mono con detector en cuadratura, diezmado a audio y desénfasis de 75 µs. |
| `blocks_multiply_const_vxx` | Amplificador o atenuador lineal que multiplica la señal por una constante escalar. |
| `audio_sink` | Salida hacia la tarjeta de sonido del sistema operativo a la frecuencia de muestreo configurada. |

## Requisitos de Software y Hardware

- **Software:** GNU Radio 3.10+ con `gr-soapy` y `SoapyRTLSDR`.
- **Hardware:** Dongle RTL-SDR.
- **Compatibilidad:** GNU Radio 3.10+ (`gr-soapy`). Compilado sin errores en 3.10.12.0.

## Procedimiento de Instalación y Ejecución

1. Instala **GNU Radio 3.10+** (en Windows se recomienda `radioconda`; en Linux `apt install gnuradio` junto con `soapysdr-tools` / `gr-osmosdr` / `gr-iio` según corresponda).
2. Descarga o clona este repositorio y abre `RTL_SDR_FM_Receiver.grc` en **GNU Radio Companion** (`gnuradio-companion`).
3. Verifica la ruta de archivos `.wav` si aplica (por defecto apuntan de forma relativa a esta misma carpeta).
4. Presiona **F5** (Generar) y **F6** (Ejecutar / Play) para iniciar la ejecución.

## Resultados Esperados y Estado de Validación

Compilación verificada en `grcc 3.10.12.0`. Prueba RF física pendiente sin hardware conectado.

## Solución de Problemas Frecuentes

- **Control de volumen en dB:** El volumen usa escala logarítmica `10**(volume/20)` entre `-100 dB` y `+10 dB`.
