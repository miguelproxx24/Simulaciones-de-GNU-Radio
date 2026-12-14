# Ejercicios de Análisis PM: Demodulación y Sensibilidad kp

## Descripción y Objetivo

Analizar la modulación PM con recuperación de frecuencia instantánea `fi(t)` y comparar en paralelo dos moduladores con `kp = 2.0 rad/V` (Δφ = 4 rad) frente a `kp = 0.5 rad/V` (Δφ = 1 rad).

## Archivos Incluidos

- `ejercicio2_pm.grc` — Diagrama de bloques GNU Radio Companion.
- `ejercicio2_pm_comparacion_kp.grc` — Diagrama de bloques GNU Radio Companion.

## Diagrama y Estructura de Bloques (`ejercicio2_pm.grc`)

```text
analog_sig_source_m (analog_sig_source_x) [:0] ---> [:0] blocks_throttle_0 (blocks_throttle)
blocks_throttle_0 (blocks_throttle) [:0] ---> [:0] analog_phase_modulator_fc_0 (analog_phase_modulator_fc)
blocks_throttle_0 (blocks_throttle) [:0] ---> [:0] qtgui_time_sink_signals (qtgui_time_sink_x)
analog_sig_source_c (analog_sig_source_x) [:0] ---> [:0] blocks_complex_to_real_c (blocks_complex_to_real)
analog_sig_source_c (analog_sig_source_x) [:0] ---> [:1] blocks_multiply_xx_0 (blocks_multiply_xx)
blocks_complex_to_real_c (blocks_complex_to_real) [:0] ---> [:1] qtgui_time_sink_signals (qtgui_time_sink_x)
analog_phase_modulator_fc_0 (analog_phase_modulator_fc) [:0] ---> [:0] blocks_multiply_xx_0 (blocks_multiply_xx)
blocks_multiply_xx_0 (blocks_multiply_xx) [:0] ---> [:0] blocks_complex_to_real_pm (blocks_complex_to_real)
blocks_multiply_xx_0 (blocks_multiply_xx) [:0] ---> [:0] analog_quadrature_demod_cf_0 (analog_quadrature_demod_cf)
blocks_complex_to_real_pm (blocks_complex_to_real) [:0] ---> [:2] qtgui_time_sink_signals (qtgui_time_sink_x)
blocks_complex_to_real_pm (blocks_complex_to_real) [:0] ---> [:0] qtgui_freq_sink_pm (qtgui_freq_sink_x)
analog_quadrature_demod_cf_0 (analog_quadrature_demod_cf) [:0] ---> [:0] qtgui_time_sink_fi (qtgui_time_sink_x)
```

### Parámetros y Variables (`ejercicio2_pm.grc`)

| Variable / Control | Tipo | Valor / Rango | Descripción |
|---|---|---|---|
| `samp_rate` | `variable` | `500000` | Frecuencia de muestreo (Hz). 1000 muestras = 2 ms |
| `Ac` | `variable` | `5.0` | Amplitud de la portadora (V) |
| `fc` | `variable` | `10000` | Frecuencia de la portadora (Hz) |
| `Am` | `variable_qtgui_range` | 2.0 (rango 1.0..5.0, paso 0.5) | Am - Amplitud moduladora (V) |
| `fm` | `variable_qtgui_range` | 1000.0 (rango 500.0..4000.0, paso 500.0) | fm - Frecuencia moduladora (Hz) |
| `kp` | `variable_qtgui_range` | 2.0 (rango 0.5..4.0, paso 0.5) | kp - Sensibilidad PM (rad/V) |

### Explicación de Bloques Utilizados (`ejercicio2_pm.grc`)

| Bloque (`id`) | Función en la Topología |
|---|---|
| `variable_qtgui_label` | Etiqueta informativa en tiempo real dentro de la ventana Qt GUI. |
| `analog_sig_source_x` | Generador de señales periódicas (senoidal, cosenoidal, cuadrada o constante) en tiempo discreto. |
| `blocks_throttle` | Limitador de tasa de muestreo por software (bloque clásico; genera aviso de deprecación en GR 3.10+). |
| `blocks_complex_to_real` | Extrae la componente real (en fase, I) de una señal compleja para visualización o análisis real. |
| `analog_phase_modulator_fc` | Modulador de fase complejo en banda base proporcional a la amplitud de entrada y sensibilidad kp. |
| `blocks_multiply_xx` | Multiplicador muestra a muestra (mezclador / traslación en frecuencia o modulación en producto). |
| `analog_quadrature_demod_cf` | Demodulador en cuadratura que estima la frecuencia instantánea proporcional a la derivada de fase. |
| `qtgui_time_sink_x` | Osciloscopio temporal basado en Qt GUI. |
| `qtgui_freq_sink_x` | Analizador de espectro en tiempo real (FFT) basado en Qt GUI. |

## Diagrama y Estructura de Bloques (`ejercicio2_pm_comparacion_kp.grc`)

```text
analog_sig_source_m (analog_sig_source_x) [:0] ---> [:0] blocks_throttle_0 (blocks_throttle)
blocks_throttle_0 (blocks_throttle) [:0] ---> [:0] analog_phase_mod_1 (analog_phase_modulator_fc)
blocks_throttle_0 (blocks_throttle) [:0] ---> [:0] analog_phase_mod_2 (analog_phase_modulator_fc)
blocks_throttle_0 (blocks_throttle) [:0] ---> [:0] qtgui_time_sink_comp (qtgui_time_sink_x)
analog_phase_mod_1 (analog_phase_modulator_fc) [:0] ---> [:0] blocks_multiply_1 (blocks_multiply_xx)
analog_sig_source_c (analog_sig_source_x) [:0] ---> [:1] blocks_multiply_1 (blocks_multiply_xx)
analog_phase_mod_2 (analog_phase_modulator_fc) [:0] ---> [:0] blocks_multiply_2 (blocks_multiply_xx)
analog_sig_source_c (analog_sig_source_x) [:0] ---> [:1] blocks_multiply_2 (blocks_multiply_xx)
blocks_multiply_1 (blocks_multiply_xx) [:0] ---> [:0] blocks_c2r_pm1 (blocks_complex_to_real)
blocks_multiply_1 (blocks_multiply_xx) [:0] ---> [:0] analog_qd_pm1 (analog_quadrature_demod_cf)
blocks_multiply_2 (blocks_multiply_xx) [:0] ---> [:0] blocks_c2r_pm2 (blocks_complex_to_real)
blocks_multiply_2 (blocks_multiply_xx) [:0] ---> [:0] analog_qd_pm2 (analog_quadrature_demod_cf)
blocks_c2r_pm1 (blocks_complex_to_real) [:0] ---> [:1] qtgui_time_sink_comp (qtgui_time_sink_x)
blocks_c2r_pm2 (blocks_complex_to_real) [:0] ---> [:2] qtgui_time_sink_comp (qtgui_time_sink_x)
analog_qd_pm1 (analog_quadrature_demod_cf) [:0] ---> [:0] qtgui_time_sink_fi_comp (qtgui_time_sink_x)
analog_qd_pm2 (analog_quadrature_demod_cf) [:0] ---> [:1] qtgui_time_sink_fi_comp (qtgui_time_sink_x)
```

### Parámetros y Variables (`ejercicio2_pm_comparacion_kp.grc`)

| Variable / Control | Tipo | Valor / Rango | Descripción |
|---|---|---|---|
| `samp_rate` | `variable` | `500000` | Frecuencia de muestreo (Hz) |
| `Am` | `variable` | `2.0` | Amplitud moduladora constante (V) |
| `fm` | `variable` | `1000` | Frecuencia moduladora constante (Hz) |
| `Ac` | `variable` | `5.0` | Amplitud portadora constante (V) |
| `fc` | `variable` | `10000` | Frecuencia portadora constante (Hz) |
| `kp_1` | `variable` | `2.0` | Caso original: kp = 2 rad/V (Delta_phi=4 rad, Delta_f=4000 Hz) |
| `kp_2` | `variable` | `0.5` | Inciso 6: kp = 0.5 rad/V (Delta_phi=1 rad, Delta_f=1000 Hz) |

### Explicación de Bloques Utilizados (`ejercicio2_pm_comparacion_kp.grc`)

| Bloque (`id`) | Función en la Topología |
|---|---|
| `analog_sig_source_x` | Generador de señales periódicas (senoidal, cosenoidal, cuadrada o constante) en tiempo discreto. |
| `blocks_throttle` | Limitador de tasa de muestreo por software (bloque clásico; genera aviso de deprecación en GR 3.10+). |
| `analog_phase_modulator_fc` | Modulador de fase complejo en banda base proporcional a la amplitud de entrada y sensibilidad kp. |
| `blocks_multiply_xx` | Multiplicador muestra a muestra (mezclador / traslación en frecuencia o modulación en producto). |
| `blocks_complex_to_real` | Extrae la componente real (en fase, I) de una señal compleja para visualización o análisis real. |
| `analog_quadrature_demod_cf` | Demodulador en cuadratura que estima la frecuencia instantánea proporcional a la derivada de fase. |
| `qtgui_time_sink_x` | Osciloscopio temporal basado en Qt GUI. |

## Requisitos de Software y Hardware

- **Software:** GNU Radio 3.10+ (`grcc` 3.10.12.0), Qt GUI.
- **Hardware:** No requiere hardware SDR.
- **Compatibilidad:** GNU Radio 3.8 / 3.10+ (compilado en 3.10.12.0).

## Procedimiento de Instalación y Ejecución

1. Instala **GNU Radio 3.10+** (en Windows se recomienda `radioconda`; en Linux `apt install gnuradio` junto con `soapysdr-tools` / `gr-osmosdr` / `gr-iio` según corresponda).
2. Descarga o clona este repositorio y abre `ejercicio2_pm.grc` en **GNU Radio Companion** (`gnuradio-companion`).
3. Verifica la ruta de archivos `.wav` si aplica (por defecto apuntan de forma relativa a esta misma carpeta).
4. Presiona **F5** (Generar) y **F6** (Ejecutar / Play) para iniciar la ejecución.

## Resultados Esperados y Estado de Validación

Se observa que la desviación de fase es proporcional a `kp * Am` y que al variar `fm` cambia la desviación de frecuencia en PM (`Δf = kp * Am * fm`).

## Solución de Problemas Frecuentes

- **Aviso `blocks_throttle`:** Compila y genera Python en 3.10.12.0 con aviso informativo de deprecación.
