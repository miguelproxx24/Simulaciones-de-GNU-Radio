# Transmisor AM Universal (433.5 MHz ISM) vía SoapySDR

## Descripción y Objetivo

Generar y transmitir un tono AM DSB-LC ajustable (`300–4000 Hz`) en la banda libre ISM de `433.5 MHz` utilizando `Soapy Custom Sink`, configurable mediante la variable `sdr_driver` (`'hackrf'`, `'plutosdr'`, `'lime'`).

## Archivos Incluidos

- `transmisor_am_sdr.grc` — Diagrama de bloques GNU Radio Companion.

## Diagrama y Estructura de Bloques (`transmisor_am_sdr.grc`)

```text
am_carrier_dc (blocks_add_const_vxx) [:0] ---> [:0] tx_norm (blocks_multiply_const_vxx)
am_depth (blocks_multiply_const_vxx) [:0] ---> [:0] am_carrier_dc (blocks_add_const_vxx)
f_to_c (blocks_float_to_complex) [:0] ---> [:0] tx_resamp (rational_resampler_xxx)
msg_src (analog_sig_source_x) [:0] ---> [:0] am_depth (blocks_multiply_const_vxx)
tx_norm (blocks_multiply_const_vxx) [:0] ---> [:0] f_to_c (blocks_float_to_complex)
tx_norm (blocks_multiply_const_vxx) [:0] ---> [:0] tx_time_sink (qtgui_time_sink_x)
tx_resamp (rational_resampler_xxx) [:0] ---> [:0] sdr_tx (soapy_custom_sink)
tx_resamp (rational_resampler_xxx) [:0] ---> [:0] tx_freq_sink (qtgui_freq_sink_x)
```

### Parámetros y Variables (`transmisor_am_sdr.grc`)

| Variable / Control | Tipo | Valor / Rango | Descripción |
|---|---|---|---|
| `audio_rate` | `variable` | `48000` | Variable de configuración |
| `f_tono` | `variable_qtgui_range` | 1000 (rango 300..4000, paso 100) | f_tono |
| `freq` | `variable_qtgui_range` | 433.5e6 (rango 433.1e6..434.7e6, paso 10e3) | freq |
| `mod_index` | `variable_qtgui_range` | 0.7 (rango 0.0..1.0, paso 0.05) | mod_index |
| `samp_rate` | `variable` | `2400000` | Variable de configuración |
| `sdr_driver` | `variable` | `'hackrf'` | Variable de configuración |
| `tx_gain` | `variable_qtgui_range` | 12 (rango 0..30, paso 2) | tx_gain |

### Explicación de Bloques Utilizados (`transmisor_am_sdr.grc`)

| Bloque (`id`) | Función en la Topología |
|---|---|
| `blocks_add_const_vxx` | Desplazamiento DC (suma de constante real para generar portadora AM DSB-LC). |
| `blocks_multiply_const_vxx` | Amplificador o atenuador lineal que multiplica la señal por una constante escalar. |
| `blocks_float_to_complex` | Empaqueta dos flujos reales (I y Q) en una única señal compleja fc32. |
| `analog_sig_source_x` | Generador de señales periódicas (senoidal, cosenoidal, cuadrada o constante) en tiempo discreto. |
| `soapy_custom_sink` | Controlador de transmisión genérico SoapySDR configurable por nombre de driver (HackRF, Pluto, Lime, etc.). |
| `qtgui_freq_sink_x` | Analizador de espectro en tiempo real (FFT) basado en Qt GUI. |
| `rational_resampler_xxx` | Filtro polifásico racional para interpolación y/o diezmado entre tasas de muestreo. |
| `qtgui_time_sink_x` | Osciloscopio temporal basado en Qt GUI. |

## Requisitos de Software y Hardware

- **Software:** GNU Radio 3.10+ con `gr-soapy` y el módulo Soapy del SDR correspondiente.
- **Hardware:** Cualquier SDR transmisor compatible con SoapySDR (por defecto HackRF One).
- **Compatibilidad:** GNU Radio 3.10+ (`gr-soapy`). Compilado sin errores en 3.10.12.0.

## Procedimiento de Instalación y Ejecución

1. Instala **GNU Radio 3.10+** (en Windows se recomienda `radioconda`; en Linux `apt install gnuradio` junto con `soapysdr-tools` / `gr-osmosdr` / `gr-iio` según corresponda).
2. Descarga o clona este repositorio y abre `transmisor_am_sdr.grc` en **GNU Radio Companion** (`gnuradio-companion`).
3. Verifica la ruta de archivos `.wav` si aplica (por defecto apuntan de forma relativa a esta misma carpeta).
4. Presiona **F5** (Generar) y **F6** (Ejecutar / Play) para iniciar la ejecución.

## Resultados Esperados y Estado de Validación

Compilación verificada en `grcc 3.10.12.0`. Prueba RF física pendiente sin dispositivo conectado.

## Solución de Problemas Frecuentes

- **Cambiar de equipo SDR:** Edita la variable `sdr_driver` al identificador de tu hardware en `SoapySDRUtil --info`.
