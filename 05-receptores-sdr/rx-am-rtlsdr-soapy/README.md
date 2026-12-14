# Receptor AM DSB-LC con RTL-SDR vía SoapySDR (920 MHz)

## Descripción y Objetivo

Recibir la señal AM transmitida por `TX_AM_MUSICA_PLUTO.grc` a `920 MHz` (`2.4 MS/s`), filtrando a `±20 kHz` con decimación `50` (`48 kHz`), detectando la envolvente (`Complex to Mag`), eliminando la DC (`DC Blocker`) y reproduciendo audio mono.

## Archivos Incluidos

- `RX_AM_MUSICA_RTLSDR.grc` — Diagrama de bloques GNU Radio Companion.
- `captura_RX_AM_MUSICA_RTLSDR.png` — Captura de pantalla / resultado gráfico.

## Diagrama y Estructura de Bloques (`RX_AM_MUSICA_RTLSDR.grc`)

```text
rtlsdr_src (soapy_rtlsdr_source) [:0] ---> [:0] lpf_rf (low_pass_filter)
lpf_rf (low_pass_filter) [:0] ---> [:0] complex_to_mag (blocks_complex_to_mag)
complex_to_mag (blocks_complex_to_mag) [:0] ---> [:0] dc_blocker (dc_blocker_xx)
dc_blocker (dc_blocker_xx) [:0] ---> [:0] lpf_audio_rx (low_pass_filter)
lpf_audio_rx (low_pass_filter) [:0] ---> [:0] mult_audio_rx (blocks_multiply_const_vxx)
mult_audio_rx (blocks_multiply_const_vxx) [:0] ---> [:0] audio_out (audio_sink)
rtlsdr_src (soapy_rtlsdr_source) [:0] ---> [:0] freq_sink_rf (qtgui_freq_sink_x)
mult_audio_rx (blocks_multiply_const_vxx) [:0] ---> [:0] time_sink_audio (qtgui_time_sink_x)
mult_audio_rx (blocks_multiply_const_vxx) [:0] ---> [:0] freq_sink_audio (qtgui_freq_sink_x)
```

### Parámetros y Variables (`RX_AM_MUSICA_RTLSDR.grc`)

| Variable / Control | Tipo | Valor / Rango | Descripción |
|---|---|---|---|
| `samp_rate` | `variable` | `2400000.0` | Variable de configuración |
| `audio_rate` | `variable` | `48000` | Variable de configuración |
| `center_freq` | `variable` | `920e6` | Variable de configuración |
| `audio_cutoff` | `variable` | `15000` | Variable de configuración |
| `audio_transition` | `variable` | `3000` | Variable de configuración |
| `rf_cutoff` | `variable` | `20000` | Variable de configuración |
| `rf_transition` | `variable` | `2000` | Variable de configuración |
| `rf_decim` | `variable` | `50` | Variable de configuración |
| `rf_gain` | `variable` | `20` | Variable de configuración |
| `audio_volume` | `variable` | `4` | Variable de configuración |
| `rtlsdr_args` | `variable` | `"driver=rtlsdr"` | Variable de configuración |
| `freq_correction` | `variable` | `0` | Variable de configuración |

### Explicación de Bloques Utilizados (`RX_AM_MUSICA_RTLSDR.grc`)

| Bloque (`id`) | Función en la Topología |
|---|---|
| `soapy_rtlsdr_source` | Controlador de recepción para dongles RTL-SDR mediante SoapySDR. |
| `low_pass_filter` | Filtro FIR paso bajo (con soporte de diezmado entero y ventana Hamming/Kaiser). |
| `blocks_complex_to_mag` | Calcula la envolvente |I + jQ| de la señal compleja (detector de envolvente AM). |
| `dc_blocker_xx` | Filtro supresor de componente continua (DC) tras la detección de envolvente AM. |
| `blocks_multiply_const_vxx` | Amplificador o atenuador lineal que multiplica la señal por una constante escalar. |
| `audio_sink` | Salida hacia la tarjeta de sonido del sistema operativo a la frecuencia de muestreo configurada. |
| `qtgui_freq_sink_x` | Analizador de espectro en tiempo real (FFT) basado en Qt GUI. |
| `qtgui_time_sink_x` | Osciloscopio temporal basado en Qt GUI. |

## Requisitos de Software y Hardware

- **Software:** GNU Radio 3.10+ con `gr-soapy` y `SoapyRTLSDR`.
- **Hardware:** Dongle RTL-SDR.
- **Compatibilidad:** GNU Radio 3.10+ (`gr-soapy`). Compilado sin errores en 3.10.12.0.

## Procedimiento de Instalación y Ejecución

1. Instala **GNU Radio 3.10+** (en Windows se recomienda `radioconda`; en Linux `apt install gnuradio` junto con `soapysdr-tools` / `gr-osmosdr` / `gr-iio` según corresponda).
2. Descarga o clona este repositorio y abre `RX_AM_MUSICA_RTLSDR.grc` en **GNU Radio Companion** (`gnuradio-companion`).
3. Verifica la ruta de archivos `.wav` si aplica (por defecto apuntan de forma relativa a esta misma carpeta).
4. Presiona **F5** (Generar) y **F6** (Ejecutar / Play) para iniciar la ejecución.

## Resultados Esperados y Estado de Validación

Compilación verificada en `grcc 3.10.12.0` y compatible con `TX_AM_MUSICA_PLUTO.grc`. Prueba RF física pendiente sin RTL-SDR conectado.

## Capturas de Pantalla

### `captura_RX_AM_MUSICA_RTLSDR.png`

![captura_RX_AM_MUSICA_RTLSDR.png](./captura_RX_AM_MUSICA_RTLSDR.png)

## Solución de Problemas Frecuentes

- **Desajuste de frecuencia:** Si el oscilador del PlutoSDR/RTL-SDR tiene error en ppm, ajusta `freq_correction`.
