# Simulación del Emisor WBFM (2.4 MS/s) sin Hardware SDR

## Descripción y Objetivo

Simular por software el comportamiento exacto del emisor FM de banda ancha configurado para HackRF One (`103.8 MHz`, `2.4 MS/s`, audio WAV a `48 kHz`), reemplazando `Soapy HackRF Sink` por `Throttle` para inspeccionar el espectro y waterfall en tiempo real.

## Archivos Incluidos

- `sim_emisor_fm.grc` — Diagrama de bloques GNU Radio Companion.
- `musica_48k.wav` — Archivo de audio de prueba.
- `captura_sim_emisor_grc.png` — Captura de pantalla / resultado gráfico.
- `captura_sim_emisor_gui.png` — Captura de pantalla / resultado gráfico.

## Diagrama y Estructura de Bloques (`sim_emisor_fm.grc`)

```text
blocks_wavfile_source_0 (blocks_wavfile_source) [:0] ---> [:0] blocks_multiply_const_vxx_0 (blocks_multiply_const_vxx)
blocks_multiply_const_vxx_0 (blocks_multiply_const_vxx) [:0] ---> [:0] analog_wfm_tx_0 (analog_wfm_tx)
analog_wfm_tx_0 (analog_wfm_tx) [:0] ---> [:0] rational_resampler_xxx_0 (rational_resampler_xxx)
rational_resampler_xxx_0 (rational_resampler_xxx) [:0] ---> [:0] blocks_throttle2_0 (blocks_throttle2)
blocks_throttle2_0 (blocks_throttle2) [:0] ---> [:0] qtgui_freq_sink_x_0 (qtgui_freq_sink_x)
blocks_throttle2_0 (blocks_throttle2) [:0] ---> [:0] qtgui_waterfall_sink_x_0 (qtgui_waterfall_sink_x)
```

### Parámetros y Variables (`sim_emisor_fm.grc`)

| Variable / Control | Tipo | Valor / Rango | Descripción |
|---|---|---|---|
| `samp_rate` | `variable` | `2400000.0` | Variable de configuración |
| `freq` | `variable_qtgui_range` | 103.8 (rango 88..108, paso 0.1) | Frecuencia FM (MHz) |
| `vol` | `variable_qtgui_range` | 0.8 (rango 0..1, paso 0.05) | Volumen Audio |
| `tx_vga` | `variable_qtgui_range` | 10 (rango 0..47, paso 1) | Ganancia TX VGA (dB) |

### Explicación de Bloques Utilizados (`sim_emisor_fm.grc`)

| Bloque (`id`) | Función en la Topología |
|---|---|
| `blocks_wavfile_source` | Lector de archivos de audio WAV normalizados en punto flotante [-1.0, +1.0]. |
| `blocks_multiply_const_vxx` | Amplificador o atenuador lineal que multiplica la señal por una constante escalar. |
| `analog_wfm_tx` | Modulador FM de banda ancha (WBFM) con filtro interpolador paso bajo de 19 kHz y pre-énfasis integrado. |
| `rational_resampler_xxx` | Filtro polifásico racional para interpolación y/o diezmado entre tasas de muestreo. |
| `blocks_throttle2` | Limitador de tasa de muestreo por software (Throttle moderno de GNU Radio 3.10+) para simulaciones sin hardware. |
| `qtgui_freq_sink_x` | Analizador de espectro en tiempo real (FFT) basado en Qt GUI. |
| `qtgui_waterfall_sink_x` | Espectrograma en cascada (tiempo-frecuencia) basado en Qt GUI. |

## Requisitos de Software y Hardware

- **Software:** GNU Radio 3.10+ (`grcc` 3.10.12.0), Qt GUI, audio `musica_48k.wav` incluido en la carpeta.
- **Hardware:** No requiere hardware SDR.
- **Compatibilidad:** GNU Radio 3.10+ (`blocks_throttle2`). Compilado y ejecutado con éxito en 3.10.12.0.

## Procedimiento de Instalación y Ejecución

1. Instala **GNU Radio 3.10+** (en Windows se recomienda `radioconda`; en Linux `apt install gnuradio` junto con `soapysdr-tools` / `gr-osmosdr` / `gr-iio` según corresponda).
2. Descarga o clona este repositorio y abre `sim_emisor_fm.grc` en **GNU Radio Companion** (`gnuradio-companion`).
3. Verifica la ruta de archivos `.wav` si aplica (por defecto apuntan de forma relativa a esta misma carpeta).
4. Presiona **F5** (Generar) y **F6** (Ejecutar / Play) para iniciar la ejecución.

## Resultados Esperados y Estado de Validación

Ejecución en vivo verificada: muestra la envolvente espectral FM de ~180 kHz (Regla de Carson) centrada en `103.8 MHz` en `Espectro FM TX (Simulacion)` y traza continua en `Waterfall FM TX (Simulacion)`.

## Capturas de Pantalla

### `captura_sim_emisor_grc.png`

![captura_sim_emisor_grc.png](./captura_sim_emisor_grc.png)

### `captura_sim_emisor_gui.png`

![captura_sim_emisor_gui.png](./captura_sim_emisor_gui.png)

## Solución de Problemas Frecuentes

- **Error al abrir `musica_48k.wav`:** Ejecuta GNU Radio Companion desde esta carpeta o selecciona manualmente `musica_48k.wav` en `Wav File Source`.
- **Sobremodulación:** Mantén `vol <= 1.0` (nominal `0.8`).
