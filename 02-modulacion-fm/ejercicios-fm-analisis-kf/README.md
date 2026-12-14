# Ejercicios de Análisis FM: Demodulación y Sensibilidad kf

## Descripción y Objetivo

Evaluar el efecto de variar la amplitud moduladora, frecuencia y constante de sensibilidad `kf` sobre el índice de modulación β, incluyendo demodulación de frecuencia instantánea `fi(t)` y comparación paralela entre `kf = 2000 Hz/V` (β = 4) y `kf = 500 Hz/V` (β = 1).

## Archivos Incluidos

- `ejercicio1_fm.grc` — Diagrama de bloques GNU Radio Companion.
- `ejercicio1_fm_comparacion_kf.grc` — Diagrama de bloques GNU Radio Companion.

## Diagrama y Estructura de Bloques (`ejercicio1_fm.grc`)

```text
analog_sig_source_m (analog_sig_source_x) [:0] ---> [:0] blocks_throttle_0 (blocks_throttle)
blocks_throttle_0 (blocks_throttle) [:0] ---> [:0] analog_frequency_modulator_fc_0 (analog_frequency_modulator_fc)
blocks_throttle_0 (blocks_throttle) [:0] ---> [:0] qtgui_time_sink_signals (qtgui_time_sink_x)
analog_sig_source_c (analog_sig_source_x) [:0] ---> [:0] blocks_complex_to_real_c (blocks_complex_to_real)
analog_sig_source_c (analog_sig_source_x) [:0] ---> [:1] blocks_multiply_xx_0 (blocks_multiply_xx)
blocks_complex_to_real_c (blocks_complex_to_real) [:0] ---> [:1] qtgui_time_sink_signals (qtgui_time_sink_x)
analog_frequency_modulator_fc_0 (analog_frequency_modulator_fc) [:0] ---> [:0] blocks_multiply_xx_0 (blocks_multiply_xx)
blocks_multiply_xx_0 (blocks_multiply_xx) [:0] ---> [:0] blocks_complex_to_real_fm (blocks_complex_to_real)
blocks_multiply_xx_0 (blocks_multiply_xx) [:0] ---> [:0] analog_quadrature_demod_cf_0 (analog_quadrature_demod_cf)
blocks_complex_to_real_fm (blocks_complex_to_real) [:0] ---> [:2] qtgui_time_sink_signals (qtgui_time_sink_x)
blocks_complex_to_real_fm (blocks_complex_to_real) [:0] ---> [:0] qtgui_freq_sink_fm (qtgui_freq_sink_x)
analog_quadrature_demod_cf_0 (analog_quadrature_demod_cf) [:0] ---> [:0] qtgui_time_sink_fi (qtgui_time_sink_x)
```

### Parámetros y Variables (`ejercicio1_fm.grc`)

| Variable / Control | Tipo | Valor / Rango | Descripción |
|---|---|---|---|
| `samp_rate` | `variable` | `500000` | Frecuencia de muestreo (Hz). 1000 muestras = 2 ms |
| `Ac` | `variable` | `5.0` | Amplitud de la portadora (V) |
| `fc` | `variable` | `10000` | Frecuencia de la portadora (Hz) |
| `Am` | `variable_qtgui_range` | 2.0 (rango 1.0..5.0, paso 0.5) | Am - Amplitud moduladora (V) |
| `fm` | `variable_qtgui_range` | 1000.0 (rango 500.0..4000.0, paso 500.0) | fm - Frecuencia moduladora (Hz) |
| `kf` | `variable_qtgui_range` | 2000.0 (rango 500.0..4000.0, paso 500.0) | kf - Sensibilidad FM (Hz/V) |

### Explicación de Bloques Utilizados (`ejercicio1_fm.grc`)

| Bloque (`id`) | Función en la Topología |
|---|---|
| `variable_qtgui_label` | Etiqueta informativa en tiempo real dentro de la ventana Qt GUI. |
| `analog_sig_source_x` | Generador de señales periódicas (senoidal, cosenoidal, cuadrada o constante) en tiempo discreto. |
| `blocks_throttle` | Limitador de tasa de muestreo por software (bloque clásico; genera aviso de deprecación en GR 3.10+). |
| `blocks_complex_to_real` | Extrae la componente real (en fase, I) de una señal compleja para visualización o análisis real. |
| `analog_frequency_modulator_fc` | Modulador de frecuencia complejo en banda base mediante integración discreta de fase. |
| `blocks_multiply_xx` | Multiplicador muestra a muestra (mezclador / traslación en frecuencia o modulación en producto). |
| `analog_quadrature_demod_cf` | Demodulador en cuadratura que estima la frecuencia instantánea proporcional a la derivada de fase. |
| `qtgui_time_sink_x` | Osciloscopio temporal basado en Qt GUI. |
| `qtgui_freq_sink_x` | Analizador de espectro en tiempo real (FFT) basado en Qt GUI. |

## Diagrama y Estructura de Bloques (`ejercicio1_fm_comparacion_kf.grc`)

```text
analog_sig_source_m (analog_sig_source_x) [:0] ---> [:0] blocks_throttle_0 (blocks_throttle)
blocks_throttle_0 (blocks_throttle) [:0] ---> [:0] analog_freq_mod_1 (analog_frequency_modulator_fc)
blocks_throttle_0 (blocks_throttle) [:0] ---> [:0] analog_freq_mod_2 (analog_frequency_modulator_fc)
blocks_throttle_0 (blocks_throttle) [:0] ---> [:0] qtgui_time_sink_comp (qtgui_time_sink_x)
analog_freq_mod_1 (analog_frequency_modulator_fc) [:0] ---> [:0] blocks_multiply_1 (blocks_multiply_xx)
analog_sig_source_c (analog_sig_source_x) [:0] ---> [:1] blocks_multiply_1 (blocks_multiply_xx)
analog_freq_mod_2 (analog_frequency_modulator_fc) [:0] ---> [:0] blocks_multiply_2 (blocks_multiply_xx)
analog_sig_source_c (analog_sig_source_x) [:0] ---> [:1] blocks_multiply_2 (blocks_multiply_xx)
blocks_multiply_1 (blocks_multiply_xx) [:0] ---> [:0] blocks_c2r_fm1 (blocks_complex_to_real)
blocks_multiply_1 (blocks_multiply_xx) [:0] ---> [:0] analog_qd_fm1 (analog_quadrature_demod_cf)
blocks_multiply_2 (blocks_multiply_xx) [:0] ---> [:0] blocks_c2r_fm2 (blocks_complex_to_real)
blocks_multiply_2 (blocks_multiply_xx) [:0] ---> [:0] analog_qd_fm2 (analog_quadrature_demod_cf)
blocks_c2r_fm1 (blocks_complex_to_real) [:0] ---> [:1] qtgui_time_sink_comp (qtgui_time_sink_x)
blocks_c2r_fm2 (blocks_complex_to_real) [:0] ---> [:2] qtgui_time_sink_comp (qtgui_time_sink_x)
analog_qd_fm1 (analog_quadrature_demod_cf) [:0] ---> [:0] qtgui_time_sink_fi_comp (qtgui_time_sink_x)
analog_qd_fm2 (analog_quadrature_demod_cf) [:0] ---> [:1] qtgui_time_sink_fi_comp (qtgui_time_sink_x)
```

### Parámetros y Variables (`ejercicio1_fm_comparacion_kf.grc`)

| Variable / Control | Tipo | Valor / Rango | Descripción |
|---|---|---|---|
| `samp_rate` | `variable` | `500000` | Frecuencia de muestreo (Hz) |
| `Am` | `variable` | `2.0` | Amplitud moduladora constante (V) |
| `fm` | `variable` | `1000` | Frecuencia moduladora constante (Hz) |
| `Ac` | `variable` | `5.0` | Amplitud portadora constante (V) |
| `fc` | `variable` | `10000` | Frecuencia portadora constante (Hz) |
| `kf_1` | `variable` | `2000` | Caso original: kf = 2000 Hz/V (Delta_f=4000 Hz, beta=4) |
| `kf_2` | `variable` | `500` | Inciso 7: kf = 500 Hz/V (Delta_f=1000 Hz, beta=1) |

### Explicación de Bloques Utilizados (`ejercicio1_fm_comparacion_kf.grc`)

| Bloque (`id`) | Función en la Topología |
|---|---|
| `analog_sig_source_x` | Generador de señales periódicas (senoidal, cosenoidal, cuadrada o constante) en tiempo discreto. |
| `blocks_throttle` | Limitador de tasa de muestreo por software (bloque clásico; genera aviso de deprecación en GR 3.10+). |
| `analog_frequency_modulator_fc` | Modulador de frecuencia complejo en banda base mediante integración discreta de fase. |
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
2. Descarga o clona este repositorio y abre `ejercicio1_fm.grc` en **GNU Radio Companion** (`gnuradio-companion`).
3. Verifica la ruta de archivos `.wav` si aplica (por defecto apuntan de forma relativa a esta misma carpeta).
4. Presiona **F5** (Generar) y **F6** (Ejecutar / Play) para iniciar la ejecución.

## Resultados Esperados y Estado de Validación

Permite medir en `0 <= t <= 2 ms` la señal moduladora, la onda FM resultante, la frecuencia instantánea `fi(t)` en Hz centrada en `10 kHz` y la expansión espectral al cuadruplicar `kf`.

## Solución de Problemas Frecuentes

- **Aviso `blocks_throttle`:** Aparece advertencia de bloque clásico deprecado al compilar en 3.10.12.0; no impide la ejecución.
