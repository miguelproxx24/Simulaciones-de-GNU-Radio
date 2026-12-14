# Modulación PM de Banda Ancha (kp = 20 rad/V)

## Descripción y Objetivo

Visualizar el ensanchamiento espectral y las variaciones rápidas de fase en las componentes I/Q cuando se aplica un índice de modulación en fase elevado (`kp = 20`) a `192 kHz`.

## Archivos Incluidos

- `ModulacionPM_BandaAncha.grc` — Diagrama de bloques GNU Radio Companion.

## Diagrama y Estructura de Bloques (`ModulacionPM_BandaAncha.grc`)

```text
analog_phase_modulator_fc_0 (analog_phase_modulator_fc) [:0] ---> [:0] blocks_throttle2_0 (blocks_throttle2)
analog_sig_source_x_0 (analog_sig_source_x) [:0] ---> [:0] analog_phase_modulator_fc_0 (analog_phase_modulator_fc)
analog_sig_source_x_0 (analog_sig_source_x) [:0] ---> [:0] qtgui_time_sink_x_mod (qtgui_time_sink_x)
blocks_throttle2_0 (blocks_throttle2) [:0] ---> [:0] qtgui_freq_sink_x_0 (qtgui_freq_sink_x)
blocks_throttle2_0 (blocks_throttle2) [:0] ---> [:0] qtgui_time_sink_x_0 (qtgui_time_sink_x)
```

### Parámetros y Variables (`ModulacionPM_BandaAncha.grc`)

| Variable / Control | Tipo | Valor / Rango | Descripción |
|---|---|---|---|
| `Am` | `variable` | `1` | Variable de configuración |
| `fm` | `variable` | `1000` | Variable de configuración |
| `kp` | `variable` | `20` | Variable de configuración |
| `quad_rate` | `variable` | `192000` | Variable de configuración |

### Explicación de Bloques Utilizados (`ModulacionPM_BandaAncha.grc`)

| Bloque (`id`) | Función en la Topología |
|---|---|
| `analog_phase_modulator_fc` | Modulador de fase complejo en banda base proporcional a la amplitud de entrada y sensibilidad kp. |
| `analog_sig_source_x` | Generador de señales periódicas (senoidal, cosenoidal, cuadrada o constante) en tiempo discreto. |
| `blocks_throttle2` | Limitador de tasa de muestreo por software (Throttle moderno de GNU Radio 3.10+) para simulaciones sin hardware. |
| `qtgui_freq_sink_x` | Analizador de espectro en tiempo real (FFT) basado en Qt GUI. |
| `qtgui_time_sink_x` | Osciloscopio temporal basado en Qt GUI. |

## Requisitos de Software y Hardware

- **Software:** GNU Radio 3.10+ (`grcc` 3.10.12.0), Qt GUI.
- **Hardware:** No requiere hardware SDR.
- **Compatibilidad:** GNU Radio 3.10+ (`blocks_throttle2`). Compilado sin errores en 3.10.12.0.

## Procedimiento de Instalación y Ejecución

1. Instala **GNU Radio 3.10+** (en Windows se recomienda `radioconda`; en Linux `apt install gnuradio` junto con `soapysdr-tools` / `gr-osmosdr` / `gr-iio` según corresponda).
2. Descarga o clona este repositorio y abre `ModulacionPM_BandaAncha.grc` en **GNU Radio Companion** (`gnuradio-companion`).
3. Verifica la ruta de archivos `.wav` si aplica (por defecto apuntan de forma relativa a esta misma carpeta).
4. Presiona **F5** (Generar) y **F6** (Ejecutar / Play) para iniciar la ejecución.

## Resultados Esperados y Estado de Validación

Espectro amplio con múltiples lóbulos de Bessel y envolvente compleja I/Q de módulo constante.

## Solución de Problemas Frecuentes

- **Escala de frecuencia:** El eje horizontal del `Frequency Sink` muestra frecuencias positivas (`freqhalf = False`) hasta `quad_rate / 2 = 96 kHz`.
