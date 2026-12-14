# Transmisor AM DSB-LC con Audio WAV para ADALM-PlutoSDR (920 MHz)

## Descripción y Objetivo

Transmitir audio mono de 48 kHz modulado en AM DSB-LC (`s(t) = 0.5 + 0.25·m(t)`, índice de modulación 50 %) hacia un ADALM-PlutoSDR en la banda ISM de `920 MHz` a `2.4 MS/s`.

## Archivos Incluidos

- `TX_AM_MUSICA_PLUTO.grc` — Diagrama de bloques GNU Radio Companion.
- `audio_prueba_48k.wav` — Archivo de audio de prueba.
- `captura_TX_AM_MUSICA_PLUTO.png` — Captura de pantalla / resultado gráfico.

## Diagrama y Estructura de Bloques (`TX_AM_MUSICA_PLUTO.grc`)

```text
wav_src (blocks_wavfile_source) [:0] ---> [:0] lpf_audio (low_pass_filter)
lpf_audio (low_pass_filter) [:0] ---> [:0] clip_audio (analog_rail_ff)
clip_audio (analog_rail_ff) [:0] ---> [:0] mult_audio (blocks_multiply_const_vxx)
mult_audio (blocks_multiply_const_vxx) [:0] ---> [:0] add_dc (blocks_add_xx)
dc_source (analog_sig_source_x) [:0] ---> [:1] add_dc (blocks_add_xx)
add_dc (blocks_add_xx) [:0] ---> [:0] resampler (rational_resampler_xxx)
resampler (rational_resampler_xxx) [:0] ---> [:0] float_to_complex (blocks_float_to_complex)
null_source (blocks_null_source) [:0] ---> [:1] float_to_complex (blocks_float_to_complex)
float_to_complex (blocks_float_to_complex) [:0] ---> [:0] pluto_sink (iio_pluto_sink)
float_to_complex (blocks_float_to_complex) [:0] ---> [:0] time_sink_tx (qtgui_time_sink_x)
float_to_complex (blocks_float_to_complex) [:0] ---> [:0] freq_sink_tx (qtgui_freq_sink_x)
```

### Parámetros y Variables (`TX_AM_MUSICA_PLUTO.grc`)

| Variable / Control | Tipo | Valor / Rango | Descripción |
|---|---|---|---|
| `samp_rate` | `variable` | `2400000.0` | Variable de configuración |
| `audio_rate` | `variable` | `48000` | Variable de configuración |
| `center_freq` | `variable` | `920e6` | Variable de configuración |
| `audio_cutoff` | `variable` | `15000` | Variable de configuración |
| `audio_transition` | `variable` | `3000` | Variable de configuración |
| `pluto_uri` | `variable` | `"ip:192.168.2.1"` | Variable de configuración |
| `tx_attenuation` | `variable` | `60` | Variable de configuración |
| `rf_bandwidth` | `variable` | `200e3` | Variable de configuración |
| `wav_file` | `variable` | `"audio_prueba_48k.wav"` | Variable de configuración |

### Explicación de Bloques Utilizados (`TX_AM_MUSICA_PLUTO.grc`)

| Bloque (`id`) | Función en la Topología |
|---|---|
| `blocks_wavfile_source` | Lector de archivos de audio WAV normalizados en punto flotante [-1.0, +1.0]. |
| `low_pass_filter` | Filtro FIR paso bajo (con soporte de diezmado entero y ventana Hamming/Kaiser). |
| `analog_rail_ff` | Limitador de amplitud (clipping) que acota la señal real entre valores mínimo y máximo. |
| `blocks_multiply_const_vxx` | Amplificador o atenuador lineal que multiplica la señal por una constante escalar. |
| `blocks_add_xx` | Sumador lineal de múltiples flujos de señal (combinación de portadora, señal o ruido). |
| `analog_sig_source_x` | Generador de señales periódicas (senoidal, cosenoidal, cuadrada o constante) en tiempo discreto. |
| `rational_resampler_xxx` | Filtro polifásico racional para interpolación y/o diezmado entre tasas de muestreo. |
| `blocks_null_source` | Fuente nula de ceros usada como componente imaginaria (Q = 0) al modular en banda base real. |
| `blocks_float_to_complex` | Empaqueta dos flujos reales (I y Q) en una única señal compleja fc32. |
| `iio_pluto_sink` | Controlador de transmisión para ADALM-PlutoSDR mediante libiio. |
| `qtgui_time_sink_x` | Osciloscopio temporal basado en Qt GUI. |
| `qtgui_freq_sink_x` | Analizador de espectro en tiempo real (FFT) basado en Qt GUI. |

## Requisitos de Software y Hardware

- **Software:** GNU Radio 3.10+ con soporte `gr-iio` (`iio_pluto_sink`), `audio_prueba_48k.wav` incluido.
- **Hardware:** ADALM-PlutoSDR (`ip:192.168.2.1` o URI USB correspondiente).
- **Compatibilidad:** GNU Radio 3.10+ con `gr-iio`. Compilado sin errores en 3.10.12.0.

## Procedimiento de Instalación y Ejecución

1. Instala **GNU Radio 3.10+** (en Windows se recomienda `radioconda`; en Linux `apt install gnuradio` junto con `soapysdr-tools` / `gr-osmosdr` / `gr-iio` según corresponda).
2. Descarga o clona este repositorio y abre `TX_AM_MUSICA_PLUTO.grc` en **GNU Radio Companion** (`gnuradio-companion`).
3. Verifica la ruta de archivos `.wav` si aplica (por defecto apuntan de forma relativa a esta misma carpeta).
4. Presiona **F5** (Generar) y **F6** (Ejecutar / Play) para iniciar la ejecución.

## Resultados Esperados y Estado de Validación

Compilación verificada (`grcc 3.10.12.0`) y validado matemáticamente en banda base en `01-modulacion-am/validacion-am-banda-base/` (índice μ ≈ 0.50). Prueba RF física con PlutoSDR pendiente por ausencia de hardware conectado.

## Capturas de Pantalla

### `captura_TX_AM_MUSICA_PLUTO.png`

![captura_TX_AM_MUSICA_PLUTO.png](./captura_TX_AM_MUSICA_PLUTO.png)

## Solución de Problemas Frecuentes

- **Error de conexión URI:** Cambia `pluto_uri` a la IP o URI USB real de tu PlutoSDR (`iio_info -s`).
- **Audio propio:** Reemplaza `audio_prueba_48k.wav` por un archivo WAV mono PCM a 48 kHz.
