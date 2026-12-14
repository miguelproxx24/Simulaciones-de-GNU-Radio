# Receptor AM Universal (433.5 MHz ISM) vía SoapySDR

## Descripción y Objetivo

Recibir señales AM DSB-LC en `433.5 MHz` con `Soapy Custom Source` (`driver = 'rtlsdr'` por defecto), filtrado en dos etapas (`÷10` → `240 kHz` y `÷5` → `48 kHz`), detección de envolvente, `DC Blocker` y salida de audio.

## Archivos Incluidos

- `receptor_am_sdr.grc` — Diagrama de bloques GNU Radio Companion.

## Diagrama y Estructura de Bloques (`receptor_am_sdr.grc`)

```text
am_demod (blocks_complex_to_mag) [:0] ---> [:0] dc_block (dc_blocker_xx)
audio_vol (blocks_multiply_const_vxx) [:0] ---> [:0] audio_out (audio_sink)
audio_vol (blocks_multiply_const_vxx) [:0] ---> [:0] rx_time_sink (qtgui_time_sink_x)
dc_block (dc_blocker_xx) [:0] ---> [:0] audio_vol (blocks_multiply_const_vxx)
lpf_stage1 (low_pass_filter) [:0] ---> [:0] lpf_stage2 (low_pass_filter)
lpf_stage2 (low_pass_filter) [:0] ---> [:0] am_demod (blocks_complex_to_mag)
sdr_rx (soapy_custom_source) [:0] ---> [:0] lpf_stage1 (low_pass_filter)
sdr_rx (soapy_custom_source) [:0] ---> [:0] rx_freq_sink (qtgui_freq_sink_x)
```

### Parámetros y Variables (`receptor_am_sdr.grc`)

| Variable / Control | Tipo | Valor / Rango | Descripción |
|---|---|---|---|
| `audio_rate` | `variable` | `48000` | Variable de configuración |
| `freq` | `variable_qtgui_range` | 433.5e6 (rango 433.1e6..434.7e6, paso 10e3) | freq |
| `rf_gain` | `variable_qtgui_range` | 20 (rango 0..40, paso 2) | rf_gain |
| `samp_rate` | `variable` | `2400000` | Variable de configuración |
| `sdr_driver` | `variable` | `'rtlsdr'` | Variable de configuración |
| `volume` | `variable_qtgui_range` | 0.8 (rango 0.0..3.0, paso 0.1) | volume |

### Explicación de Bloques Utilizados (`receptor_am_sdr.grc`)

| Bloque (`id`) | Función en la Topología |
|---|---|
| `blocks_complex_to_mag` | Calcula la envolvente |I + jQ| de la señal compleja (detector de envolvente AM). |
| `audio_sink` | Salida hacia la tarjeta de sonido del sistema operativo a la frecuencia de muestreo configurada. |
| `blocks_multiply_const_vxx` | Amplificador o atenuador lineal que multiplica la señal por una constante escalar. |
| `dc_blocker_xx` | Filtro supresor de componente continua (DC) tras la detección de envolvente AM. |
| `low_pass_filter` | Filtro FIR paso bajo (con soporte de diezmado entero y ventana Hamming/Kaiser). |
| `qtgui_freq_sink_x` | Analizador de espectro en tiempo real (FFT) basado en Qt GUI. |
| `qtgui_time_sink_x` | Osciloscopio temporal basado en Qt GUI. |
| `soapy_custom_source` | Controlador de recepción genérico SoapySDR configurable por nombre de driver (RTL-SDR, HackRF, etc.). |

## Requisitos de Software y Hardware

- **Software:** GNU Radio 3.10+ con `gr-soapy`.
- **Hardware:** Dongle RTL-SDR o cualquier receptor compatible con SoapySDR.
- **Compatibilidad:** GNU Radio 3.10+ (`gr-soapy`). Compilado sin errores en 3.10.12.0.

## Procedimiento de Instalación y Ejecución

1. Instala **GNU Radio 3.10+** (en Windows se recomienda `radioconda`; en Linux `apt install gnuradio` junto con `soapysdr-tools` / `gr-osmosdr` / `gr-iio` según corresponda).
2. Descarga o clona este repositorio y abre `receptor_am_sdr.grc` en **GNU Radio Companion** (`gnuradio-companion`).
3. Verifica la ruta de archivos `.wav` si aplica (por defecto apuntan de forma relativa a esta misma carpeta).
4. Presiona **F5** (Generar) y **F6** (Ejecutar / Play) para iniciar la ejecución.

## Resultados Esperados y Estado de Validación

Compilación verificada en `grcc 3.10.12.0`. Compatible con `transmisor_am_sdr.grc`. Prueba RF física pendiente sin equipo conectado.

## Solución de Problemas Frecuentes

- **Cambiar hardware:** Modifica la variable `sdr_driver` al driver Soapy de tu dispositivo.
