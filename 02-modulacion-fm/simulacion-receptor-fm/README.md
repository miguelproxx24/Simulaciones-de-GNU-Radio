# Simulación del Receptor WBFM con Canal Ruidoso Gaussiano

## Descripción y Objetivo

Simular el receptor FM RTL-SDR (`103.8 MHz`, `2.4 MS/s`) generando una portadora WBFM de prueba sumada a ruido gaussiano complejo (`Noise Source` + `Add`), permitiendo verificar la visualización espectral, el filtrado de 100 kHz, la demodulación FM y la salida de audio a 48 kHz.

## Archivos Incluidos

- `sim_receptor_fm.grc` — Diagrama de bloques GNU Radio Companion.
- `musica_48k.wav` — Archivo de audio de prueba.
- `captura_sim_receptor_grc.png` — Captura de pantalla / resultado gráfico.
- `captura_sim_receptor_gui.png` — Captura de pantalla / resultado gráfico.

## Diagrama y Estructura de Bloques (`sim_receptor_fm.grc`)

```text
analog_noise_source_x_0 (analog_noise_source_x) [:0] ---> [:1] blocks_add_xx_0 (blocks_add_xx)
analog_wfm_rcv_pll_0 (analog_wfm_rcv_pll) [:0] ---> [:0] blocks_multiply_const_vxx_0 (blocks_multiply_const_vxx)
analog_wfm_rcv_pll_0 (analog_wfm_rcv_pll) [:1] ---> [:0] blocks_multiply_const_vxx_1 (blocks_multiply_const_vxx)
analog_wfm_tx_0 (analog_wfm_tx) [:0] ---> [:0] rational_resampler_xxx_0 (rational_resampler_xxx)
blocks_add_xx_0 (blocks_add_xx) [:0] ---> [:0] low_pass_filter_0 (low_pass_filter)
blocks_add_xx_0 (blocks_add_xx) [:0] ---> [:0] qtgui_freq_sink_x_0 (qtgui_freq_sink_x)
blocks_add_xx_0 (blocks_add_xx) [:0] ---> [:0] qtgui_waterfall_sink_x_0 (qtgui_waterfall_sink_x)
blocks_multiply_const_vxx_0 (blocks_multiply_const_vxx) [:0] ---> [:0] audio_sink_0 (audio_sink)
blocks_multiply_const_vxx_1 (blocks_multiply_const_vxx) [:0] ---> [:1] audio_sink_0 (audio_sink)
blocks_wavfile_source_0 (blocks_wavfile_source) [:0] ---> [:0] analog_wfm_tx_0 (analog_wfm_tx)
low_pass_filter_0 (low_pass_filter) [:0] ---> [:0] analog_wfm_rcv_pll_0 (analog_wfm_rcv_pll)
rational_resampler_xxx_0 (rational_resampler_xxx) [:0] ---> [:0] blocks_add_xx_0 (blocks_add_xx)
```

### Parámetros y Variables (`sim_receptor_fm.grc`)

| Variable / Control | Tipo | Valor / Rango | Descripción |
|---|---|---|---|
| `freq` | `variable_qtgui_range` | 103.8 (rango 88..108, paso 0.1) | Frecuencia (MHz) |
| `rf_gain` | `variable_qtgui_range` | 15 (rango 0..49, paso 1) | Ganancia RF (dB) |
| `samp_rate` | `variable` | `2400000.0` | Variable de configuración |
| `vol` | `variable_qtgui_range` | 0.2 (rango 0..1, paso 0.05) | Volumen Audio |

### Explicación de Bloques Utilizados (`sim_receptor_fm.grc`)

| Bloque (`id`) | Función en la Topología |
|---|---|
| `analog_noise_source_x` | Generador de ruido estocástico (Gaussiano/Uniforme) para simular canales RF ruidosos. |
| `analog_wfm_rcv_pll` | Demodulador FM estéreo con enganche de fase (PLL) para piloto de 19 kHz, subportadora de 38 kHz y desénfasis. |
| `analog_wfm_tx` | Modulador FM de banda ancha (WBFM) con filtro interpolador paso bajo de 19 kHz y pre-énfasis integrado. |
| `audio_sink` | Salida hacia la tarjeta de sonido del sistema operativo a la frecuencia de muestreo configurada. |
| `blocks_add_xx` | Sumador lineal de múltiples flujos de señal (combinación de portadora, señal o ruido). |
| `blocks_multiply_const_vxx` | Amplificador o atenuador lineal que multiplica la señal por una constante escalar. |
| `blocks_wavfile_source` | Lector de archivos de audio WAV normalizados en punto flotante [-1.0, +1.0]. |
| `low_pass_filter` | Filtro FIR paso bajo (con soporte de diezmado entero y ventana Hamming/Kaiser). |
| `qtgui_freq_sink_x` | Analizador de espectro en tiempo real (FFT) basado en Qt GUI. |
| `qtgui_waterfall_sink_x` | Espectrograma en cascada (tiempo-frecuencia) basado en Qt GUI. |
| `rational_resampler_xxx` | Filtro polifásico racional para interpolación y/o diezmado entre tasas de muestreo. |

## Requisitos de Software y Hardware

- **Software:** GNU Radio 3.10+ (`grcc` 3.10.12.0), Qt GUI, `musica_48k.wav` incluido.
- **Hardware:** No requiere hardware SDR (usa tarjeta de sonido a 48 kHz).
- **Compatibilidad:** GNU Radio 3.10+ (`grcc` 3.10.12.0`). Compilado y ejecutado en vivo.

## Procedimiento de Instalación y Ejecución

1. Instala **GNU Radio 3.10+** (en Windows se recomienda `radioconda`; en Linux `apt install gnuradio` junto con `soapysdr-tools` / `gr-osmosdr` / `gr-iio` según corresponda).
2. Descarga o clona este repositorio y abre `sim_receptor_fm.grc` en **GNU Radio Companion** (`gnuradio-companion`).
3. Verifica la ruta de archivos `.wav` si aplica (por defecto apuntan de forma relativa a esta misma carpeta).
4. Presiona **F5** (Generar) y **F6** (Ejecutar / Play) para iniciar la ejecución.

## Resultados Esperados y Estado de Validación

Ejecución en vivo verificada: muestra la señal FM de ~180 kHz elevándose ~55 dB por encima del piso de ruido de `-75 dB` en `Espectro FM RX (Simulacion)` y reproduce el audio demodulado.

## Capturas de Pantalla

### `captura_sim_receptor_grc.png`

![captura_sim_receptor_grc.png](./captura_sim_receptor_grc.png)

### `captura_sim_receptor_gui.png`

![captura_sim_receptor_gui.png](./captura_sim_receptor_gui.png)

## Solución de Problemas Frecuentes

- **Sin sonido:** Verifica que `Audio Sink` esté configurado a `48000 Hz` compatibles con tu tarjeta de sonido.
- **Ruta del WAV:** Abre el `.grc` con directorio de trabajo en esta carpeta o selecciona `musica_48k.wav`.
