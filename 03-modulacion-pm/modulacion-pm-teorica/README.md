# Simulación Teórica de Modulación en Fase (PM)

## Descripción y Objetivo

Simular la modulación angular en fase (PM) con sensibilidad ajustable `Kp`, calculando dinámicamente el índice de modulación `βp = Kp * Am`, la desviación equivalente de frecuencia `Δf = βp * fm` y el ancho de banda de Carson.

## Archivos Incluidos

- `Modulacion_PM.grc` — Diagrama de bloques GNU Radio Companion.

## Diagrama y Estructura de Bloques (`Modulacion_PM.grc`)

```text
analog_phase_modulator_fc_0 (analog_phase_modulator_fc) [:0] ---> [:0] blocks_multiply_xx_0 (blocks_multiply_xx)
analog_sig_source_x_car (analog_sig_source_x) [:0] ---> [:0] blocks_complex_to_real_car (blocks_complex_to_real)
analog_sig_source_x_car (analog_sig_source_x) [:0] ---> [:1] blocks_multiply_xx_0 (blocks_multiply_xx)
analog_sig_source_x_mod (analog_sig_source_x) [:0] ---> [:0] blocks_throttle_0 (blocks_throttle)
blocks_complex_to_real_car (blocks_complex_to_real) [:0] ---> [:1] qtgui_time_sink_x_0 (qtgui_time_sink_x)
blocks_complex_to_real_mod (blocks_complex_to_real) [:0] ---> [:0] qtgui_freq_sink_x_0 (qtgui_freq_sink_x)
blocks_complex_to_real_mod (blocks_complex_to_real) [:0] ---> [:2] qtgui_time_sink_x_0 (qtgui_time_sink_x)
blocks_multiply_xx_0 (blocks_multiply_xx) [:0] ---> [:0] blocks_complex_to_real_mod (blocks_complex_to_real)
blocks_throttle_0 (blocks_throttle) [:0] ---> [:0] analog_phase_modulator_fc_0 (analog_phase_modulator_fc)
blocks_throttle_0 (blocks_throttle) [:0] ---> [:0] qtgui_time_sink_x_0 (qtgui_time_sink_x)
```

### Parámetros y Variables (`Modulacion_PM.grc`)

| Variable / Control | Tipo | Valor / Rango | Descripción |
|---|---|---|---|
| `samp_rate` | `variable` | `200000` | Frecuencia de muestreo Fs = 200 000 Hz |
| `beta_p` | `variable` | `Kp * Am` | Indice de modulacion PM: beta_p = Kp * Am (inicial = 3.0 rad) |
| `delta_f` | `variable` | `Kp * Am * fm` | Desviacion maxima de frecuencia: delta_f = Kp * Am * fm (inicial = 3000 Hz) |
| `bw_carson` | `variable` | `2 * (delta_f + fm)` | Ancho de banda por Regla de Carson: BW = 2 * (delta_f + fm) (inicial = 8000 Hz) |
| `Ac` | `variable_qtgui_range` | 5.0 (rango 0.5..10.0, paso 0.5) | Amplitud Portadora Ac [V] |
| `Am` | `variable_qtgui_range` | 2.0 (rango 0.1..5.0, paso 0.1) | Amplitud Moduladora Am [V] |
| `fc` | `variable_qtgui_range` | 10000 (rango 2000..40000, paso 500) | Frecuencia Portadora fc [Hz] |
| `fm` | `variable_qtgui_range` | 1000 (rango 100..5000, paso 100) | Frecuencia Moduladora fm [Hz] |
| `Kp` | `variable_qtgui_range` | 1.5 (rango 0.1..5.0, paso 0.1) | Sensibilidad de Fase Kp [rad/V] |

### Explicación de Bloques Utilizados (`Modulacion_PM.grc`)

| Bloque (`id`) | Función en la Topología |
|---|---|
| `variable_qtgui_label` | Etiqueta informativa en tiempo real dentro de la ventana Qt GUI. |
| `analog_sig_source_x` | Generador de señales periódicas (senoidal, cosenoidal, cuadrada o constante) en tiempo discreto. |
| `blocks_throttle` | Limitador de tasa de muestreo por software (bloque clásico; genera aviso de deprecación en GR 3.10+). |
| `analog_phase_modulator_fc` | Modulador de fase complejo en banda base proporcional a la amplitud de entrada y sensibilidad kp. |
| `blocks_multiply_xx` | Multiplicador muestra a muestra (mezclador / traslación en frecuencia o modulación en producto). |
| `blocks_complex_to_real` | Extrae la componente real (en fase, I) de una señal compleja para visualización o análisis real. |
| `qtgui_time_sink_x` | Osciloscopio temporal basado en Qt GUI. |
| `qtgui_freq_sink_x` | Analizador de espectro en tiempo real (FFT) basado en Qt GUI. |

## Requisitos de Software y Hardware

- **Software:** GNU Radio 3.10+ (`grcc` 3.10.12.0), Qt GUI.
- **Hardware:** No requiere hardware SDR.
- **Compatibilidad:** GNU Radio 3.8 / 3.10+ (compilado en 3.10.12.0).

## Procedimiento de Instalación y Ejecución

1. Instala **GNU Radio 3.10+** (en Windows se recomienda `radioconda`; en Linux `apt install gnuradio` junto con `soapysdr-tools` / `gr-osmosdr` / `gr-iio` según corresponda).
2. Descarga o clona este repositorio y abre `Modulacion_PM.grc` en **GNU Radio Companion** (`gnuradio-companion`).
3. Verifica la ruta de archivos `.wav` si aplica (por defecto apuntan de forma relativa a esta misma carpeta).
4. Presiona **F5** (Generar) y **F6** (Ejecutar / Play) para iniciar la ejecución.

## Resultados Esperados y Estado de Validación

Muestra en tiempo real las curvas en el tiempo y espectro de la señal PM con parámetros por defecto (`Am = 2 V`, `Kp = 1.5 rad/V`, `βp = 3.0 rad`, `BW = 8000 Hz`).

## Solución de Problemas Frecuentes

- **Aviso `blocks_throttle`:** Muestra aviso de deprecación en GNU Radio 3.10.12.0, compilación exitosa.
