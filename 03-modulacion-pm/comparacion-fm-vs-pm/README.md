# Comparación Directa FM vs PM (Desfase de 90° en Frecuencia Instantánea)

## Descripción y Objetivo

Comparar en paralelo `s_FM(t)` (`kf = 2000 Hz/V`) frente a `s_PM(t)` (`kp = 2.0 rad/V`) con igual índice de modulación (`β = βp = 4`) y misma desviación máxima de frecuencia (`4000 Hz`).

## Archivos Incluidos

- `comparacion_fm_vs_pm.grc` — Diagrama de bloques GNU Radio Companion.

## Diagrama y Estructura de Bloques (`comparacion_fm_vs_pm.grc`)

```text
analog_sig_source_m (analog_sig_source_x) [:0] ---> [:0] blocks_throttle_0 (blocks_throttle)
blocks_throttle_0 (blocks_throttle) [:0] ---> [:0] analog_freq_mod_fm (analog_frequency_modulator_fc)
blocks_throttle_0 (blocks_throttle) [:0] ---> [:0] analog_phase_mod_pm (analog_phase_modulator_fc)
blocks_throttle_0 (blocks_throttle) [:0] ---> [:0] qtgui_time_sink_fm_pm (qtgui_time_sink_x)
analog_freq_mod_fm (analog_frequency_modulator_fc) [:0] ---> [:0] blocks_multiply_fm (blocks_multiply_xx)
analog_sig_source_c (analog_sig_source_x) [:0] ---> [:1] blocks_multiply_fm (blocks_multiply_xx)
analog_phase_mod_pm (analog_phase_modulator_fc) [:0] ---> [:0] blocks_multiply_pm (blocks_multiply_xx)
analog_sig_source_c (analog_sig_source_x) [:0] ---> [:1] blocks_multiply_pm (blocks_multiply_xx)
blocks_multiply_fm (blocks_multiply_xx) [:0] ---> [:0] blocks_c2r_fm (blocks_complex_to_real)
blocks_multiply_fm (blocks_multiply_xx) [:0] ---> [:0] analog_qd_fm (analog_quadrature_demod_cf)
blocks_multiply_pm (blocks_multiply_xx) [:0] ---> [:0] blocks_c2r_pm (blocks_complex_to_real)
blocks_multiply_pm (blocks_multiply_xx) [:0] ---> [:0] analog_qd_pm (analog_quadrature_demod_cf)
blocks_c2r_fm (blocks_complex_to_real) [:0] ---> [:1] qtgui_time_sink_fm_pm (qtgui_time_sink_x)
blocks_c2r_pm (blocks_complex_to_real) [:0] ---> [:2] qtgui_time_sink_fm_pm (qtgui_time_sink_x)
analog_qd_fm (analog_quadrature_demod_cf) [:0] ---> [:0] qtgui_time_sink_fi_fm_pm (qtgui_time_sink_x)
analog_qd_pm (analog_quadrature_demod_cf) [:0] ---> [:1] qtgui_time_sink_fi_fm_pm (qtgui_time_sink_x)
```

### Parámetros y Variables (`comparacion_fm_vs_pm.grc`)

| Variable / Control | Tipo | Valor / Rango | Descripción |
|---|---|---|---|
| `samp_rate` | `variable` | `500000` | Frecuencia de muestreo (Hz) |
| `Am` | `variable` | `2.0` | Amplitud moduladora (V) |
| `fm` | `variable` | `1000` | Frecuencia moduladora (Hz) |
| `Ac` | `variable` | `5.0` | Amplitud portadora (V) |
| `fc` | `variable` | `10000` | Frecuencia portadora (Hz) |
| `kf` | `variable` | `2000` | Sensibilidad FM (Hz/V) -> beta = 4 |
| `kp` | `variable` | `2.0` | Sensibilidad PM (rad/V) -> beta_p = 4 |

### Explicación de Bloques Utilizados (`comparacion_fm_vs_pm.grc`)

| Bloque (`id`) | Función en la Topología |
|---|---|
| `analog_sig_source_x` | Generador de señales periódicas (senoidal, cosenoidal, cuadrada o constante) en tiempo discreto. |
| `blocks_throttle` | Limitador de tasa de muestreo por software (bloque clásico; genera aviso de deprecación en GR 3.10+). |
| `analog_frequency_modulator_fc` | Modulador de frecuencia complejo en banda base mediante integración discreta de fase. |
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
2. Descarga o clona este repositorio y abre `comparacion_fm_vs_pm.grc` en **GNU Radio Companion** (`gnuradio-companion`).
3. Verifica la ruta de archivos `.wav` si aplica (por defecto apuntan de forma relativa a esta misma carpeta).
4. Presiona **F5** (Generar) y **F6** (Ejecutar / Play) para iniciar la ejecución.

## Resultados Esperados y Estado de Validación

Demuestra visualmente en `fi_FM(t)` vs `fi_PM(t)` el desfase exacto de 90 grados (`0.25 ms` para `fm = 1000 Hz`) dado que la frecuencia instantánea en PM depende de la derivada de `m(t)`.

## Solución de Problemas Frecuentes

- **Aviso `blocks_throttle`:** Compila correctamente en 3.10.12.0 con advertencia menor de deprecación.
