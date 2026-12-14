# Transmisor FM (WBFM Mono) con HackRF One vía SoapySDR

## Descripción y Objetivo

Transmitir audio WAV muestreado a 48 kHz en FM de banda ancha mono (`103.8 MHz`, `2.4 MS/s`, `240 kHz` de cuadratura, `±75 kHz` de desviación, `τ = 75 µs`) usando el bloque moderno `Soapy HackRF Sink` y visualización simultánea de espectro y waterfall.

## Archivos Incluidos

- `emisor_fm_hackrf.grc` — Diagrama de bloques GNU Radio Companion.
- `musica_48k.wav` — Archivo de audio de prueba.
- `captura_emisor_grc.png` — Captura de pantalla / resultado gráfico.

## Diagrama y Estructura de Bloques (`emisor_fm_hackrf.grc`)

```text
analog_wfm_tx_0 (analog_wfm_tx) [:0] ---> [:0] rational_resampler_xxx_0 (rational_resampler_xxx)
blocks_multiply_const_vxx_0 (blocks_multiply_const_vxx) [:0] ---> [:0] analog_wfm_tx_0 (analog_wfm_tx)
blocks_wavfile_source_0 (blocks_wavfile_source) [:0] ---> [:0] blocks_multiply_const_vxx_0 (blocks_multiply_const_vxx)
rational_resampler_xxx_0 (rational_resampler_xxx) [:0] ---> [:0] qtgui_freq_sink_x_0 (qtgui_freq_sink_x)
rational_resampler_xxx_0 (rational_resampler_xxx) [:0] ---> [:0] qtgui_waterfall_sink_x_0 (qtgui_waterfall_sink_x)
rational_resampler_xxx_0 (rational_resampler_xxx) [:0] ---> [:0] soapy_hackrf_sink_0 (soapy_hackrf_sink)
```

### Parámetros y Variables (`emisor_fm_hackrf.grc`)

| Variable / Control | Tipo | Valor / Rango | Descripción |
|---|---|---|---|
| `freq` | `variable_qtgui_range` | 103.8 (rango 88..108, paso 0.1) | Frecuencia FM (MHz) |
| `samp_rate` | `variable` | `2400000.0` | Variable de configuración |
| `tx_vga` | `variable_qtgui_range` | 10 (rango 0..47, paso 1) | Ganancia TX VGA (dB) |
| `vol` | `variable_qtgui_range` | 0.8 (rango 0..1, paso 0.05) | Volumen Audio |

### Explicación de Bloques Utilizados (`emisor_fm_hackrf.grc`)

| Bloque (`id`) | Función en la Topología |
|---|---|
| `analog_wfm_tx` | Modulador FM de banda ancha (WBFM) con filtro interpolador paso bajo de 19 kHz y pre-énfasis integrado. |
| `blocks_multiply_const_vxx` | Amplificador o atenuador lineal que multiplica la señal por una constante escalar. |
| `blocks_wavfile_source` | Lector de archivos de audio WAV normalizados en punto flotante [-1.0, +1.0]. |
| `qtgui_freq_sink_x` | Analizador de espectro en tiempo real (FFT) basado en Qt GUI. |
| `qtgui_waterfall_sink_x` | Espectrograma en cascada (tiempo-frecuencia) basado en Qt GUI. |
| `rational_resampler_xxx` | Filtro polifásico racional para interpolación y/o diezmado entre tasas de muestreo. |
| `soapy_hackrf_sink` | Controlador de transmisión para HackRF One mediante la arquitectura estándar SoapySDR. |

## Requisitos de Software y Hardware

- **Software:** GNU Radio 3.10+ con `SoapySDR` y `SoapyHackRF` (`grcc` 3.10.12.0), archivo `musica_48k.wav` incluido.
- **Hardware:** HackRF One conectado por USB (usar atenuador de 30–40 dB si se conecta por cable al receptor o carga fantasma en laboratorio controlado).
- **Compatibilidad:** GNU Radio 3.10+ (`gr-soapy`). Compilado y validado en 3.10.12.0.

## Procedimiento de Instalación y Ejecución

1. Instala **GNU Radio 3.10+** (en Windows se recomienda `radioconda`; en Linux `apt install gnuradio` junto con `soapysdr-tools` / `gr-osmosdr` / `gr-iio` según corresponda).
2. Descarga o clona este repositorio y abre `emisor_fm_hackrf.grc` en **GNU Radio Companion** (`gnuradio-companion`).
3. Verifica la ruta de archivos `.wav` si aplica (por defecto apuntan de forma relativa a esta misma carpeta).
4. Presiona **F5** (Generar) y **F6** (Ejecutar / Play) para iniciar la ejecución.

## Resultados Esperados y Estado de Validación

Compilación verificada sin errores. Al conectar el HackRF One, transmite portadora FM de ~180 kHz centrada en `103.8 MHz` sin sobremodulación (`vol <= 1.0`) y sin conflicto de reloj (`sin Throttle`). La transmisión RF física no se ejecutó por ausencia de hardware conectado durante la auditoría.

## Capturas de Pantalla

### `captura_emisor_grc.png`

![captura_emisor_grc.png](./captura_emisor_grc.png)

## Solución de Problemas Frecuentes

- **No detecta HackRF:** Ejecuta `SoapySDRUtil --find="driver=hackrf"` y verifica drivers WinUSB/Zadig (Windows) o permisos udev (Linux).
- **Saturación del receptor cercano:** Mantén `AMP = False` y `tx_vga` entre `0` y `15 dB`.
