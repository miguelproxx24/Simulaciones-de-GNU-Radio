# Simulación Teórica de Modulación en Frecuencia (FM) con Cálculo de Carson

## Descripción y Objetivo

Estudiar la modulación FM en banda base trasladada a una portadora de 10 kHz, calculando en tiempo real la desviación máxima Δf, el índice de modulación βf y el ancho de banda de Carson mostrados mediante etiquetas Qt GUI.

## Archivos Incluidos

- `Modulacion_FM.grc` — Diagrama de bloques GNU Radio Companion.

## Diagrama y Estructura de Bloques (`Modulacion_FM.grc`)

```text
analog_frequency_modulator_fc_0 (analog_frequency_modulator_fc) [:0] ---> [:0] blocks_multiply_xx_0 (blocks_multiply_xx)
analog_sig_source_x_car (analog_sig_source_x) [:0] ---> [:0] blocks_complex_to_real_car (blocks_complex_to_real)
analog_sig_source_x_car (analog_sig_source_x) [:0] ---> [:1] blocks_multiply_xx_0 (blocks_multiply_xx)
analog_sig_source_x_mod (analog_sig_source_x) [:0] ---> [:0] blocks_throttle_0 (blocks_throttle)
blocks_complex_to_real_car (blocks_complex_to_real) [:0] ---> [:1] qtgui_time_sink_x_0 (qtgui_time_sink_x)
blocks_complex_to_real_mod (blocks_complex_to_real) [:0] ---> [:0] qtgui_freq_sink_x_0 (qtgui_freq_sink_x)
blocks_complex_to_real_mod (blocks_complex_to_real) [:0] ---> [:2] qtgui_time_sink_x_0 (qtgui_time_sink_x)
blocks_multiply_xx_0 (blocks_multiply_xx) [:0] ---> [:0] blocks_complex_to_real_mod (blocks_complex_to_real)
blocks_throttle_0 (blocks_throttle) [:0] ---> [:0] analog_frequency_modulator_fc_0 (analog_frequency_modulator_fc)
blocks_throttle_0 (blocks_throttle) [:0] ---> [:0] qtgui_time_sink_x_0 (qtgui_time_sink_x)
```

### Parámetros y Variables (`Modulacion_FM.grc`)

| Variable / Control | Tipo | Valor / Rango | Descripción |
|---|---|---|---|
| `samp_rate` | `variable` | `200000` | Frecuencia de muestreo Fs = 200 000 Hz |
| `delta_f` | `variable` | `Kf * Am` | Desviacion maxima de frecuencia: delta_f = Kf * Am (inicial = 3000 Hz) |
| `beta_f` | `variable` | `delta_f / fm` | Indice de modulacion FM: beta_f = (Kf * Am) / fm (inicial = 3.0) |
| `bw_carson` | `variable` | `2 * (delta_f + fm)` | Ancho de banda por Regla de Carson: BW = 2 * (delta_f + fm) (inicial = 8000 Hz) |
| `Ac` | `variable_qtgui_range` | 5.0 (rango 0.5..10.0, paso 0.5) | Amplitud Portadora Ac [V] |
| `Am` | `variable_qtgui_range` | 2.0 (rango 0.1..5.0, paso 0.1) | Amplitud Moduladora Am [V] |
| `fc` | `variable_qtgui_range` | 10000 (rango 2000..40000, paso 500) | Frecuencia Portadora fc [Hz] |
| `fm` | `variable_qtgui_range` | 1000 (rango 100..5000, paso 100) | Frecuencia Moduladora fm [Hz] |
| `Kf` | `variable_qtgui_range` | 1500 (rango 100..5000, paso 100) | Sensibilidad de Frecuencia Kf [Hz/V] |

### Explicación de Bloques Utilizados (`Modulacion_FM.grc`)

| Bloque (`id`) | Función en la Topología |
|---|---|
| `variable_qtgui_label` | Etiqueta informativa en tiempo real dentro de la ventana Qt GUI. |
| `analog_sig_source_x` | Generador de señales periódicas (senoidal, cosenoidal, cuadrada o constante) en tiempo discreto. |
| `blocks_throttle` | Limitador de tasa de muestreo por software (bloque clásico; genera aviso de deprecación en GR 3.10+). |
| `analog_frequency_modulator_fc` | Modulador de frecuencia complejo en banda base mediante integración discreta de fase. |
| `blocks_multiply_xx` | Multiplicador muestra a muestra (mezclador / traslación en frecuencia o modulación en producto). |
| `blocks_complex_to_real` | Extrae la componente real (en fase, I) de una señal compleja para visualización o análisis real. |
| `qtgui_time_sink_x` | Osciloscopio temporal basado en Qt GUI. |
| `qtgui_freq_sink_x` | Analizador de espectro en tiempo real (FFT) basado en Qt GUI. |

## Requisitos de Software y Hardware

- **Software:** GNU Radio 3.10+ (`grcc` 3.10.12.0), Qt GUI.
- **Hardware:** No requiere hardware SDR.
- **Compatibilidad:** GNU Radio 3.8 / 3.10+ (compilado en 3.10.12.0 con aviso de deprecación en `blocks_throttle`).

## Procedimiento de Instalación y Ejecución

1. Instala **GNU Radio 3.10+** (en Windows se recomienda `radioconda`; en Linux `apt install gnuradio` junto con `soapysdr-tools` / `gr-osmosdr` / `gr-iio` según corresponda).
2. Descarga o clona este repositorio y abre `Modulacion_FM.grc` en **GNU Radio Companion** (`gnuradio-companion`).
3. Verifica la ruta de archivos `.wav` si aplica (por defecto apuntan de forma relativa a esta misma carpeta).
4. Presiona **F5** (Generar) y **F6** (Ejecutar / Play) para iniciar la ejecución.

## Resultados Esperados y Estado de Validación

Visualización temporal de portadora/moduladora/FM, espectro de Bessel y métricas en pantalla (`Δf = 3000 Hz`, `βf = 3.0`, `BW = 8000 Hz` por defecto).

## Solución de Problemas Frecuentes

- **Advertencia en consola:** `blocks_throttle_0` muestra aviso de bloque deprecado en GNU Radio 3.10.12.0, pero compila y funciona correctamente (puede sustituirse por `Throttle` moderno).
