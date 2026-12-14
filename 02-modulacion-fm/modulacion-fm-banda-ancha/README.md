# Modulación FM de Banda Ancha (WBFM Transmit)

## Descripción y Objetivo

Analizar las componentes en fase (I) y cuadratura (Q) y el espectro unilateral de una señal FM de banda ancha generada mediante el bloque jerárquico `WBFM Transmit` (`audio_rate = 48 kHz`, `quad_rate = 192 kHz`, `max_dev = 20 kHz`).

## Archivos Incluidos

- `ModulacionFM_BandaAncha.grc` — Diagrama de bloques GNU Radio Companion.

## Diagrama y Estructura de Bloques (`ModulacionFM_BandaAncha.grc`)

```text
analog_sig_source_x_0 (analog_sig_source_x) [:0] ---> [:0] analog_wfm_tx_0 (analog_wfm_tx)
analog_sig_source_x_0 (analog_sig_source_x) [:0] ---> [:0] qtgui_time_sink_x_mod (qtgui_time_sink_x)
analog_wfm_tx_0 (analog_wfm_tx) [:0] ---> [:0] blocks_throttle2_0 (blocks_throttle2)
blocks_throttle2_0 (blocks_throttle2) [:0] ---> [:0] qtgui_freq_sink_x_0 (qtgui_freq_sink_x)
blocks_throttle2_0 (blocks_throttle2) [:0] ---> [:0] qtgui_time_sink_x_0 (qtgui_time_sink_x)
```

### Parámetros y Variables (`ModulacionFM_BandaAncha.grc`)

| Variable / Control | Tipo | Valor / Rango | Descripción |
|---|---|---|---|
| `Am` | `variable` | `1` | Variable de configuración |
| `fm` | `variable` | `1000` | Variable de configuración |
| `max_dev` | `variable` | `20000` | Variable de configuración |
| `quad_rate` | `variable` | `192000` | Variable de configuración |
| `samp_rate` | `variable` | `48000` | Variable de configuración |

### Explicación de Bloques Utilizados (`ModulacionFM_BandaAncha.grc`)

| Bloque (`id`) | Función en la Topología |
|---|---|
| `analog_sig_source_x` | Generador de señales periódicas (senoidal, cosenoidal, cuadrada o constante) en tiempo discreto. |
| `analog_wfm_tx` | Modulador FM de banda ancha (WBFM) con filtro interpolador paso bajo de 19 kHz y pre-énfasis integrado. |
| `blocks_throttle2` | Limitador de tasa de muestreo por software (Throttle moderno de GNU Radio 3.10+) para simulaciones sin hardware. |
| `qtgui_freq_sink_x` | Analizador de espectro en tiempo real (FFT) basado en Qt GUI. |
| `qtgui_time_sink_x` | Osciloscopio temporal basado en Qt GUI. |

## Requisitos de Software y Hardware

- **Software:** GNU Radio 3.10+ (`grcc` 3.10.12.0), Qt GUI.
- **Hardware:** No requiere hardware SDR.
- **Compatibilidad:** GNU Radio 3.10+ (`blocks_throttle2`). Compilado sin errores en 3.10.12.0.

## Procedimiento de Instalación y Ejecución

1. Instala **GNU Radio 3.10+** (en Windows se recomienda `radioconda`; en Linux `apt install gnuradio` junto con `soapysdr-tools` / `gr-osmosdr` / `gr-iio` según corresponda).
2. Descarga o clona este repositorio y abre `ModulacionFM_BandaAncha.grc` en **GNU Radio Companion** (`gnuradio-companion`).
3. Verifica la ruta de archivos `.wav` si aplica (por defecto apuntan de forma relativa a esta misma carpeta).
4. Presiona **F5** (Generar) y **F6** (Ejecutar / Play) para iniciar la ejecución.

## Resultados Esperados y Estado de Validación

Osciloscopio de la moduladora de 1 kHz, envolvente compleja I/Q en cuadratura de amplitud unitaria (±1) y espectro centrado en banda base con ancho de banda aproximado de `2*(20k + 1k) = 42 kHz`.

## Solución de Problemas Frecuentes

- **Error en `quad_rate`:** `WBFM Transmit` exige que `quad_rate` sea múltiplo entero exacto de `audio_rate` (aquí `192000 / 48000 = 4`).
