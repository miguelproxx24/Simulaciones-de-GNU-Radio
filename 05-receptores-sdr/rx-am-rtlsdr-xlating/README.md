# Receptor AM con Frequency Xlating FIR Filter (-50 kHz) para RTL-SDR

## Descripción y Objetivo

Sintonizar una portadora AM en `920.00 MHz` colocando el LO del RTL-SDR en `920.05 MHz` (`freq_offset = -50 kHz`) mediante `Frequency Xlating FIR Filter` (`decim = 25` → `48 kHz`) para evitar el pico DC del receptor.

## Archivos Incluidos

- `receptor_de_AM.grc` — Diagrama de bloques GNU Radio Companion.

## Diagrama y Estructura de Bloques (`receptor_de_AM.grc`)

```text
blocks_complex_to_mag_0 (blocks_complex_to_mag) [:0] ---> [:0] dc_blocker_xx_0 (dc_blocker_xx)
blocks_multiply_const_vxx_0 (blocks_multiply_const_vxx) [:0] ---> [:0] audio_sink_0 (audio_sink)
blocks_multiply_const_vxx_0 (blocks_multiply_const_vxx) [:0] ---> [:0] qtgui_freq_sink_x_1 (qtgui_freq_sink_x)
blocks_multiply_const_vxx_0 (blocks_multiply_const_vxx) [:0] ---> [:0] qtgui_time_sink_x_1 (qtgui_time_sink_x)
dc_blocker_xx_0 (dc_blocker_xx) [:0] ---> [:0] blocks_multiply_const_vxx_0 (blocks_multiply_const_vxx)
freq_xlating_fir_filter_xxx_0 (freq_xlating_fir_filter_xxx) [:0] ---> [:0] blocks_complex_to_mag_0 (blocks_complex_to_mag)
soapy_rtlsdr_source_0 (soapy_rtlsdr_source) [:0] ---> [:0] freq_xlating_fir_filter_xxx_0 (freq_xlating_fir_filter_xxx)
soapy_rtlsdr_source_0 (soapy_rtlsdr_source) [:0] ---> [:0] qtgui_freq_sink_x_0 (qtgui_freq_sink_x)
soapy_rtlsdr_source_0 (soapy_rtlsdr_source) [:0] ---> [:0] qtgui_time_sink_x_0 (qtgui_time_sink_x)
```

### Parámetros y Variables (`receptor_de_AM.grc`)

| Variable / Control | Tipo | Valor / Rango | Descripción |
|---|---|---|---|
| `audio_rate` | `variable` | `int(samp_rate / decim)` | Tasa de audio resultante (1.2 MHz / 25 = 48 kHz) |
| `center_freq` | `variable` | `920.05e6` | Frecuencia del RTL-SDR (con offset de +50 kHz respecto a 920.00 MHz) |
| `decim` | `variable` | `25` | Factor de decimacion para pasar de 1.2 MHz a 48 kHz |
| `freq_offset` | `variable` | `-50e3` | Desplazamiento de -50 kHz para centrar 920.00 MHz y evitar el pico DC |
| `rf_gain` | `variable_qtgui_range` | 30 (rango 0..49, paso 1) | Ganancia RF (dB) |
| `samp_rate` | `variable` | `1200000` | 1.2 MS/s evita aliasing e inestabilidad del RTL-SDR a tasas bajas |
| `volumen` | `variable_qtgui_range` | 2 (rango 0..20, paso 0.5) | Volumen |

### Explicación de Bloques Utilizados (`receptor_de_AM.grc`)

| Bloque (`id`) | Función en la Topología |
|---|---|
| `audio_sink` | Salida hacia la tarjeta de sonido del sistema operativo a la frecuencia de muestreo configurada. |
| `blocks_complex_to_mag` | Calcula la envolvente |I + jQ| de la señal compleja (detector de envolvente AM). |
| `blocks_multiply_const_vxx` | Amplificador o atenuador lineal que multiplica la señal por una constante escalar. |
| `dc_blocker_xx` | Filtro supresor de componente continua (DC) tras la detección de envolvente AM. |
| `freq_xlating_fir_filter_xxx` | Filtro FIR con traslación de frecuencia y diezmado para sintonizar canales desplazados y evitar el pico DC. |
| `qtgui_freq_sink_x` | Analizador de espectro en tiempo real (FFT) basado en Qt GUI. |
| `qtgui_time_sink_x` | Osciloscopio temporal basado en Qt GUI. |
| `soapy_rtlsdr_source` | Controlador de recepción para dongles RTL-SDR mediante SoapySDR. |

## Requisitos de Software y Hardware

- **Software:** GNU Radio 3.10+ con `gr-soapy` y `SoapyRTLSDR`.
- **Hardware:** Dongle RTL-SDR.
- **Compatibilidad:** GNU Radio 3.10+ (`gr-soapy`). Compilado sin errores en 3.10.12.0.

## Procedimiento de Instalación y Ejecución

1. Instala **GNU Radio 3.10+** (en Windows se recomienda `radioconda`; en Linux `apt install gnuradio` junto con `soapysdr-tools` / `gr-osmosdr` / `gr-iio` según corresponda).
2. Descarga o clona este repositorio y abre `receptor_de_AM.grc` en **GNU Radio Companion** (`gnuradio-companion`).
3. Verifica la ruta de archivos `.wav` si aplica (por defecto apuntan de forma relativa a esta misma carpeta).
4. Presiona **F5** (Generar) y **F6** (Ejecutar / Play) para iniciar la ejecución.

## Resultados Esperados y Estado de Validación

Compilación verificada en `grcc 3.10.12.0`. Prueba RF física pendiente sin RTL-SDR conectado.

## Solución de Problemas Frecuentes

- **Sin portadora centrada:** Verifica que `center_freq + freq_offset` iguale la frecuencia exacta del transmisor.
