# Transmisor AM DSB-FC con Desplazamiento Digital (+100 kHz) para PlutoSDR

## Descripción y Objetivo

Transmitir voz en vivo desde micrófono (`Audio Source` 48 kHz) en AM DSB-FC a `920.00 MHz` desplazando digitalmente la portadora `+100 kHz` respecto al oscilador local (`919.9 MHz`) para evitar la fuga de LO del transmisor.

## Archivos Incluidos

- `transmisor_de_AM.grc` — Diagrama de bloques GNU Radio Companion.

## Diagrama y Estructura de Bloques (`transmisor_de_AM.grc`)

```text
analog_sig_source_x_0 (analog_sig_source_x) [:0] ---> [:1] blocks_multiply_xx_0 (blocks_multiply_xx)
audio_source_0 (audio_source) [:0] ---> [:0] low_pass_filter_0 (low_pass_filter)
blocks_add_const_vxx_0 (blocks_add_const_vxx) [:0] ---> [:0] blocks_float_to_complex_0 (blocks_float_to_complex)
blocks_float_to_complex_0 (blocks_float_to_complex) [:0] ---> [:0] blocks_multiply_xx_0 (blocks_multiply_xx)
blocks_multiply_const_vxx_0 (blocks_multiply_const_vxx) [:0] ---> [:0] blocks_add_const_vxx_0 (blocks_add_const_vxx)
blocks_multiply_xx_0 (blocks_multiply_xx) [:0] ---> [:0] iio_pluto_sink_0 (iio_pluto_sink)
blocks_multiply_xx_0 (blocks_multiply_xx) [:0] ---> [:0] qtgui_freq_sink_x_0 (qtgui_freq_sink_x)
blocks_multiply_xx_0 (blocks_multiply_xx) [:0] ---> [:0] qtgui_time_sink_x_0 (qtgui_time_sink_x)
blocks_null_source_0 (blocks_null_source) [:0] ---> [:1] blocks_float_to_complex_0 (blocks_float_to_complex)
low_pass_filter_0 (low_pass_filter) [:0] ---> [:0] rational_resampler_xxx_0 (rational_resampler_xxx)
rational_resampler_xxx_0 (rational_resampler_xxx) [:0] ---> [:0] blocks_multiply_const_vxx_0 (blocks_multiply_const_vxx)
```

### Parámetros y Variables (`transmisor_de_AM.grc`)

| Variable / Control | Tipo | Valor / Rango | Descripción |
|---|---|---|---|
| `audio_rate` | `variable` | `48000` | Frecuencia de muestreo de entrada de audio (48 kHz) |
| `carrier_offset` | `variable` | `100e3` | Portadora compleja digital (+100 kHz -> 919.9 MHz + 100 kHz = 920.00 MHz) |
| `lo_freq` | `variable` | `919.9e6` | Frecuencia LO del ADALM-PLUTO (con offset para evitar fuga LO en 920 MHz) |
| `mod_index` | `variable_qtgui_range` | 0.7 (rango 0..1.0, paso 0.05) | Indice de Modulacion (u) |
| `samp_rate` | `variable` | `2400000` | 2.4 MS/s (48 kHz x 50), tasa nativa estable para ADALM-PLUTO |
| `tx_attenuation` | `variable_qtgui_range` | 20 (rango 0..89, paso 1) | Atenuacion TX1 (dB) |

### Explicación de Bloques Utilizados (`transmisor_de_AM.grc`)

| Bloque (`id`) | Función en la Topología |
|---|---|
| `analog_sig_source_x` | Generador de señales periódicas (senoidal, cosenoidal, cuadrada o constante) en tiempo discreto. |
| `audio_source` | Captura de audio en tiempo real desde el micrófono o entrada de línea del sistema. |
| `blocks_add_const_vxx` | Desplazamiento DC (suma de constante real para generar portadora AM DSB-LC). |
| `blocks_float_to_complex` | Empaqueta dos flujos reales (I y Q) en una única señal compleja fc32. |
| `blocks_multiply_const_vxx` | Amplificador o atenuador lineal que multiplica la señal por una constante escalar. |
| `blocks_multiply_xx` | Multiplicador muestra a muestra (mezclador / traslación en frecuencia o modulación en producto). |
| `blocks_null_source` | Fuente nula de ceros usada como componente imaginaria (Q = 0) al modular en banda base real. |
| `iio_pluto_sink` | Controlador de transmisión para ADALM-PlutoSDR mediante libiio. |
| `low_pass_filter` | Filtro FIR paso bajo (con soporte de diezmado entero y ventana Hamming/Kaiser). |
| `qtgui_freq_sink_x` | Analizador de espectro en tiempo real (FFT) basado en Qt GUI. |
| `qtgui_time_sink_x` | Osciloscopio temporal basado en Qt GUI. |
| `rational_resampler_xxx` | Filtro polifásico racional para interpolación y/o diezmado entre tasas de muestreo. |

## Requisitos de Software y Hardware

- **Software:** GNU Radio 3.10+ con `gr-iio` (`grcc` 3.10.12.0).
- **Hardware:** ADALM-PlutoSDR + micrófono (o habilitar el bloque opcional de tono de prueba de 1 kHz).
- **Compatibilidad:** GNU Radio 3.10+ con `gr-iio`. Compilado sin errores en 3.10.12.0.

## Procedimiento de Instalación y Ejecución

1. Instala **GNU Radio 3.10+** (en Windows se recomienda `radioconda`; en Linux `apt install gnuradio` junto con `soapysdr-tools` / `gr-osmosdr` / `gr-iio` según corresponda).
2. Descarga o clona este repositorio y abre `transmisor_de_AM.grc` en **GNU Radio Companion** (`gnuradio-companion`).
3. Verifica la ruta de archivos `.wav` si aplica (por defecto apuntan de forma relativa a esta misma carpeta).
4. Presiona **F5** (Generar) y **F6** (Ejecutar / Play) para iniciar la ejecución.

## Resultados Esperados y Estado de Validación

Compilación verificada tras reactivar `iio_pluto_sink_0`. Permite ajustar en vivo el índice de modulación (`0.0–1.0`) y la atenuación TX1 (`0–89 dB`). Prueba RF física pendiente sin equipo conectado.

## Solución de Problemas Frecuentes

- **Probar sin micrófono:** Deshabilita `Audio Source` y habilita `analog_sig_source_x_test` (`1 kHz`).
- **Frecuencia exacta:** Asegúrate de que `lo_freq + carrier_offset = 920.00 MHz` coincida con el receptor.
