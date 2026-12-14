# Comparación Interactiva de Señales AM y FM

## Descripción y Objetivo

Comparar simultáneamente en dominio del tiempo y espectro de frecuencia una señal AM DSB-LC frente a una señal FM moduladas por el mismo tono mensaje, con controles interactivos de índice de modulación AM y desviación FM.

## Archivos Incluidos

- `comparacion_am_fm.grc` — Diagrama de bloques GNU Radio Companion.

## Diagrama y Estructura de Bloques (`comparacion_am_fm.grc`)

```text
msg_src (analog_sig_source_x) [:0] ---> [:0] am_scale (blocks_multiply_const_vxx)
am_scale (blocks_multiply_const_vxx) [:0] ---> [:0] am_dc (blocks_add_const_vxx)
am_dc (blocks_add_const_vxx) [:0] ---> [:0] am_mult (blocks_multiply_xx)
am_carrier (analog_sig_source_x) [:0] ---> [:1] am_mult (blocks_multiply_xx)
am_mult (blocks_multiply_xx) [:0] ---> [:0] am_throttle (blocks_throttle2)
msg_src (analog_sig_source_x) [:0] ---> [:0] fm_mod (analog_frequency_modulator_fc)
fm_mod (analog_frequency_modulator_fc) [:0] ---> [:0] fm_shift (blocks_multiply_xx)
fm_carrier (analog_sig_source_x) [:0] ---> [:1] fm_shift (blocks_multiply_xx)
fm_shift (blocks_multiply_xx) [:0] ---> [:0] fm_real (blocks_complex_to_real)
fm_real (blocks_complex_to_real) [:0] ---> [:0] fm_throttle (blocks_throttle2)
am_throttle (blocks_throttle2) [:0] ---> [:0] time_sink (qtgui_time_sink_x)
am_throttle (blocks_throttle2) [:0] ---> [:0] freq_sink (qtgui_freq_sink_x)
fm_throttle (blocks_throttle2) [:0] ---> [:1] time_sink (qtgui_time_sink_x)
fm_throttle (blocks_throttle2) [:0] ---> [:1] freq_sink (qtgui_freq_sink_x)
```

### Parámetros y Variables (`comparacion_am_fm.grc`)

| Variable / Control | Tipo | Valor / Rango | Descripción |
|---|---|---|---|
| `samp_rate` | `variable` | `192000.0` | Variable de configuración |
| `f_msg` | `variable_qtgui_range` | 1000 (rango 500..5000, paso 100) | f_msg |
| `f_carr` | `variable_qtgui_range` | 20000 (rango 10000..40000, paso 1000) | f_carr |
| `am_index` | `variable_qtgui_range` | 0.8 (rango 0.0..1.5, paso 0.1) | am_index |
| `fm_dev` | `variable_qtgui_range` | 5000 (rango 1000..15000, paso 500) | fm_dev |

### Explicación de Bloques Utilizados (`comparacion_am_fm.grc`)

| Bloque (`id`) | Función en la Topología |
|---|---|
| `analog_sig_source_x` | Generador de señales periódicas (senoidal, cosenoidal, cuadrada o constante) en tiempo discreto. |
| `blocks_multiply_const_vxx` | Amplificador o atenuador lineal que multiplica la señal por una constante escalar. |
| `blocks_add_const_vxx` | Desplazamiento DC (suma de constante real para generar portadora AM DSB-LC). |
| `blocks_multiply_xx` | Multiplicador muestra a muestra (mezclador / traslación en frecuencia o modulación en producto). |
| `blocks_throttle2` | Limitador de tasa de muestreo por software (Throttle moderno de GNU Radio 3.10+) para simulaciones sin hardware. |
| `analog_frequency_modulator_fc` | Modulador de frecuencia complejo en banda base mediante integración discreta de fase. |
| `blocks_complex_to_real` | Extrae la componente real (en fase, I) de una señal compleja para visualización o análisis real. |
| `qtgui_time_sink_x` | Osciloscopio temporal basado en Qt GUI. |
| `qtgui_freq_sink_x` | Analizador de espectro en tiempo real (FFT) basado en Qt GUI. |

## Requisitos de Software y Hardware

- **Software:** GNU Radio 3.10+ (validado con `grcc` 3.10.12.0), Python 3, Qt GUI.
- **Hardware:** No requiere hardware SDR (simulación 100 % por software).
- **Compatibilidad:** GNU Radio 3.10+ (`blocks_throttle2`). Validado por compilación con `grcc 3.10.12.0`.

## Procedimiento de Instalación y Ejecución

1. Instala **GNU Radio 3.10+** (en Windows se recomienda `radioconda`; en Linux `apt install gnuradio` junto con `soapysdr-tools` / `gr-osmosdr` / `gr-iio` según corresponda).
2. Descarga o clona este repositorio y abre `comparacion_am_fm.grc` en **GNU Radio Companion** (`gnuradio-companion`).
3. Verifica la ruta de archivos `.wav` si aplica (por defecto apuntan de forma relativa a esta misma carpeta).
4. Presiona **F5** (Generar) y **F6** (Ejecutar / Play) para iniciar la ejecución.

## Resultados Esperados y Estado de Validación

En el osciloscopio se observa la envolvente variable de AM frente a la envolvente constante de FM; en el analizador espectral se aprecian las dos bandas laterales de AM frente a las múltiples bandas laterales de Bessel en FM.

## Solución de Problemas Frecuentes

- **Gráficas congeladas o muy rápidas:** Verifica que ambos bloques `Throttle` estén habilitados a `192 kHz`.
- **Sobremodulación AM:** Mantén `am_index <= 1.0` para evitar inversión de fase en la envolvente.
