# Transmisor FM (WBFM) con HackRF One vía gr-osmosdr

## Descripción y Objetivo

Implementar un transmisor WBFM alternativo para HackRF One utilizando `osmocom Sink` (`gr-osmosdr`), con remuestreo de entrada `44.1 kHz → 48 kHz`, filtro pasa bajos de audio de `15 kHz` y control de ganancias TX IF y RF Amp.

## Archivos Incluidos

- `tx_fm_hackrf.grc` — Diagrama de bloques GNU Radio Companion.
- `audio.wav` — Archivo de audio de prueba.
- `tx_fm_hackrf.png` — Captura de pantalla / resultado gráfico.

## Diagrama y Estructura de Bloques (`tx_fm_hackrf.grc`)

```text
wav (blocks_wavfile_source) [:0] ---> [:0] resamp (rational_resampler_xxx)
resamp (rational_resampler_xxx) [:0] ---> [:0] lpf_audio (low_pass_filter)
lpf_audio (low_pass_filter) [:0] ---> [:0] wfm_tx (analog_wfm_tx)
lpf_audio (low_pass_filter) [:0] ---> [:0] audio_scope (qtgui_time_sink_x)
wfm_tx (analog_wfm_tx) [:0] ---> [:0] resamp_rf (rational_resampler_xxx)
resamp_rf (rational_resampler_xxx) [:0] ---> [:0] nivel_iq (blocks_multiply_const_vxx)
nivel_iq (blocks_multiply_const_vxx) [:0] ---> [:0] hackrf_sink (osmosdr_sink)
nivel_iq (blocks_multiply_const_vxx) [:0] ---> [:0] espectro (qtgui_freq_sink_x)
```

### Parámetros y Variables (`tx_fm_hackrf.grc`)

| Variable / Control | Tipo | Valor / Rango | Descripción |
|---|---|---|---|
| `samp_rate` | `variable` | `2400000` | Variable de configuración |
| `audio_rate` | `variable` | `48000` | Variable de configuración |
| `wav_rate` | `variable` | `44100` | Variable de configuración |
| `hackrf_tx` | `variable` | `"hackrf=0"` | Variable de configuración |
| `freq_mhz` | `variable_qtgui_range` | 103.8 (rango 88..108, paso 0.1) | Frecuencia (MHz) |
| `volumen` | `variable_qtgui_range` | 0.5 (rango 0..1, paso 0.05) | Volumen |
| `if_gain` | `variable_qtgui_range` | 16 (rango 0..47, paso 1) | Ganancia TX IF (dB) |
| `rf_amp` | `variable_qtgui_range` | 0 (rango 0..14, paso 14) | Amplificador RF (dB) |

### Explicación de Bloques Utilizados (`tx_fm_hackrf.grc`)

| Bloque (`id`) | Función en la Topología |
|---|---|
| `blocks_wavfile_source` | Lector de archivos de audio WAV normalizados en punto flotante [-1.0, +1.0]. |
| `rational_resampler_xxx` | Filtro polifásico racional para interpolación y/o diezmado entre tasas de muestreo. |
| `low_pass_filter` | Filtro FIR paso bajo (con soporte de diezmado entero y ventana Hamming/Kaiser). |
| `analog_wfm_tx` | Modulador FM de banda ancha (WBFM) con filtro interpolador paso bajo de 19 kHz y pre-énfasis integrado. |
| `blocks_multiply_const_vxx` | Amplificador o atenuador lineal que multiplica la señal por una constante escalar. |
| `osmosdr_sink` | Controlador clásico de transmisión Osmocom (gr-osmosdr) compatible con HackRF One. |
| `qtgui_freq_sink_x` | Analizador de espectro en tiempo real (FFT) basado en Qt GUI. |
| `qtgui_time_sink_x` | Osciloscopio temporal basado en Qt GUI. |

## Requisitos de Software y Hardware

- **Software:** GNU Radio 3.10+ con paquete `gr-osmosdr` instalado (`grcc` 3.10.12.0), archivo `audio.wav` (44.1 kHz) incluido.
- **Hardware:** HackRF One conectado por USB.
- **Compatibilidad:** GNU Radio 3.8 / 3.10+ con `gr-osmosdr`. Compilado sin errores en 3.10.12.0.

## Procedimiento de Instalación y Ejecución

1. Instala **GNU Radio 3.10+** (en Windows se recomienda `radioconda`; en Linux `apt install gnuradio` junto con `soapysdr-tools` / `gr-osmosdr` / `gr-iio` según corresponda).
2. Descarga o clona este repositorio y abre `tx_fm_hackrf.grc` en **GNU Radio Companion** (`gnuradio-companion`).
3. Verifica la ruta de archivos `.wav` si aplica (por defecto apuntan de forma relativa a esta misma carpeta).
4. Presiona **F5** (Generar) y **F6** (Ejecutar / Play) para iniciar la ejecución.

## Resultados Esperados y Estado de Validación

Compilación verificada en `grcc 3.10.12.0`. Incluye captura del diagrama en GRC (`tx_fm_hackrf.png`). Prueba RF física pendiente por falta de hardware conectado.

## Capturas de Pantalla

### `tx_fm_hackrf.png`

![tx_fm_hackrf.png](./tx_fm_hackrf.png)

## Solución de Problemas Frecuentes

- **Error con archivo WAV:** Se sustituyó la ruta Linux original por `audio.wav` relativo a 44.1 kHz dentro de esta carpeta.
- **Falta `osmosdr`:** Instala `gr-osmosdr` o utiliza la versión moderna `tx-fm-hackrf-soapy`.
