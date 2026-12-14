# Simulaciones de GNU Radio Companion

Colección técnica, validada y documentada de **25 diagramas de flujo (`.grc`)** y scripts de validación en banda base para **GNU Radio Companion 3.10+**, organizada por modulación y arquitectura SDR (**HackRF One**, **RTL-SDR** y **ADALM-PlutoSDR**).

Cada simulación ha sido auditada, compilada con `grcc` (`GNU Radio 3.10.12.0`), limpiada de rutas locales personales y empaquetada junto a sus recursos (`.wav`, scripts auxiliares y capturas de pantalla) para poder descargarse y ejecutarse de inmediato.

---

## Tabla de Contenidos

- [Estructura del Repositorio](#-estructura-del-repositorio)
- [Índice de Simulaciones por Categoría](#-índice-de-simulaciones-por-categoría)
- [Requisitos e Instalación](#-requisitos-e-instalación)
- [Cómo Ejecutar una Simulación](#-cómo-ejecutar-una-simulación)
- [Seguridad RF y Buenas Prácticas de Laboratorio](#-seguridad-rf-y-buenas-prácticas-de-laboratorio)
- [Resumen de Auditoría y Criterios de Selección](#-resumen-de-auditoría-y-criterios-de-selección)

---

## Estructura del Repositorio

```text
Simulaciones-de-GNU-Radio/
├── README.md
├── .gitignore
├── 01-modulacion-am/
│   ├── comparacion-am-fm/
│   └── validacion-am-banda-base/
├── 02-modulacion-fm/
│   ├── ejercicios-fm-analisis-kf/
│   ├── modulacion-fm-banda-ancha/
│   ├── modulacion-fm-teorica/
│   ├── simulacion-emisor-fm/
│   └── simulacion-receptor-fm/
├── 03-modulacion-pm/
│   ├── comparacion-fm-vs-pm/
│   ├── ejercicios-pm-analisis-kp/
│   ├── modulacion-pm-banda-ancha/
│   └── modulacion-pm-teorica/
├── 04-transmisores-sdr/
│   ├── tx-am-pluto-musica/
│   ├── tx-am-pluto-offset/
│   ├── tx-am-universal-soapy/
│   ├── tx-fm-hackrf-osmosdr/
│   └── tx-fm-hackrf-soapy/
└── 05-receptores-sdr/
    ├── rx-am-rtlsdr-soapy/
    ├── rx-am-rtlsdr-xlating/
    ├── rx-am-universal-soapy/
    ├── rx-fm-offset-osmosdr/
    ├── rx-fm-rtlsdr-2048k/
    ├── rx-fm-rtlsdr-estereo-pll/
    └── rx-fm-rtlsdr-soapy/
```

---

## Índice de Simulaciones por Categoría

### 1. Modulación AM (`01-modulacion-am/`)
| Proyecto | Archivos Principales | Descripción | Hardware |
|---|---|---|---|
| [comparacion-am-fm](./01-modulacion-am/comparacion-am-fm/README.md) | `comparacion_am_fm.grc` | Comparación interactiva en tiempo y frecuencia de AM DSB-LC vs FM (`192 kHz`) | Solo software |
| [validacion-am-banda-base](./01-modulacion-am/validacion-am-banda-base/README.md) | `validacion_banda_base.py`, `validacion_estatica.py` | Validación estática y simulación en banda base AM DSB-LC (`SNR ≈ 33.6 dB`, `r = 0.9998`) | Solo software |

### 2. Modulación FM (`02-modulacion-fm/`)
| Proyecto | Archivos Principales | Descripción | Hardware |
|---|---|---|---|
| [simulacion-emisor-fm](./02-modulacion-fm/simulacion-emisor-fm/README.md) | `sim_emisor_fm.grc`, `musica_48k.wav` | Simulación WBFM (`103.8 MHz`, `2.4 MS/s`, `48 kHz`) con `Throttle`, Spectrum y Waterfall | Solo software |
| [simulacion-receptor-fm](./02-modulacion-fm/simulacion-receptor-fm/README.md) | `sim_receptor_fm.grc`, `musica_48k.wav` | Simulación de receptor WBFM con canal ruidoso Gaussiano y salida de audio | Solo software |
| [modulacion-fm-teorica](./02-modulacion-fm/modulacion-fm-teorica/README.md) | `Modulacion_FM.grc` | Análisis de $\Delta f$, $\beta_f$ y ancho de banda de Carson con etiquetas Qt GUI | Solo software |
| [modulacion-fm-banda-ancha](./02-modulacion-fm/modulacion-fm-banda-ancha/README.md) | `ModulacionFM_BandaAncha.grc` | Modulación WBFM con `analog_wfm_tx` (`192 kHz`, `Δf = 20 kHz`) y análisis I/Q | Solo software |
| [ejercicios-fm-analisis-kf](./02-modulacion-fm/ejercicios-fm-analisis-kf/README.md) | `ejercicio1_fm.grc`, `ejercicio1_fm_comparacion_kf.grc` | Demodulación en cuadratura `fi(t)` y comparación paralela `kf = 2000` vs `500 Hz/V` | Solo software |

### 3. Modulación PM (`03-modulacion-pm/`)
| Proyecto | Archivos Principales | Descripción | Hardware |
|---|---|---|---|
| [modulacion-pm-teorica](./03-modulacion-pm/modulacion-pm-teorica/README.md) | `Modulacion_PM.grc` | Modulación en fase teórica con cálculo en tiempo real de $\beta_p$, $\Delta f$ y Carson | Solo software |
| [modulacion-pm-banda-ancha](./03-modulacion-pm/modulacion-pm-banda-ancha/README.md) | `ModulacionPM_BandaAncha.grc` | Modulación PM de banda ancha (`kp = 20 rad/V`) y análisis I/Q | Solo software |
| [ejercicios-pm-analisis-kp](./03-modulacion-pm/ejercicios-pm-analisis-kp/README.md) | `ejercicio2_pm.grc`, `ejercicio2_pm_comparacion_kp.grc` | Demodulación PM y comparación paralela `kp = 2.0` vs `0.5 rad/V` | Solo software |
| [comparacion-fm-vs-pm](./03-modulacion-pm/comparacion-fm-vs-pm/README.md) | `comparacion_fm_vs_pm.grc` | Comparación directa FM vs PM ($\beta = \beta_p = 4$) y desfase de $90^\circ$ en $f_i(t)$ | Solo software |

### 4. Transmisores SDR (`04-transmisores-sdr/`)
| Proyecto | Archivos Principales | Descripción | Hardware |
|---|---|---|---|
| [tx-fm-hackrf-soapy](./04-transmisores-sdr/tx-fm-hackrf-soapy/README.md) | `emisor_fm_hackrf.grc`, `musica_48k.wav` | Transmisor WBFM mono (`103.8 MHz`, `2.4 MS/s`, `48→240 kHz`) vía `Soapy HackRF Sink` | HackRF One |
| [tx-fm-hackrf-osmosdr](./04-transmisores-sdr/tx-fm-hackrf-osmosdr/README.md) | `tx_fm_hackrf.grc`, `audio.wav` | Transmisor WBFM (`44.1→48 kHz`, `103.8 MHz`) vía `osmocom Sink` | HackRF One |
| [tx-am-pluto-musica](./04-transmisores-sdr/tx-am-pluto-musica/README.md) | `TX_AM_MUSICA_PLUTO.grc`, `audio_prueba_48k.wav` | Transmisor AM DSB-LC al 50 % (`920 MHz`, `2.4 MS/s`) | ADALM-PlutoSDR |
| [tx-am-pluto-offset](./04-transmisores-sdr/tx-am-pluto-offset/README.md) | `transmisor_de_AM.grc` | Transmisor AM de voz en vivo con desplazamiento digital `+100 kHz` (`920 MHz`) | ADALM-PlutoSDR |
| [tx-am-universal-soapy](./04-transmisores-sdr/tx-am-universal-soapy/README.md) | `transmisor_am_sdr.grc` | Transmisor AM en banda ISM `433.5 MHz` con `Soapy Custom Sink` | HackRF / Pluto / Soapy |

### 5. Receptores SDR (`05-receptores-sdr/`)
| Proyecto | Archivos Principales | Descripción | Hardware |
|---|---|---|---|
| [rx-fm-rtlsdr-soapy](./05-receptores-sdr/rx-fm-rtlsdr-soapy/README.md) | `receptor_fm_rtlsdr.grc` | Receptor WBFM mono (`103.8 MHz`, `2.4 MS/s`, `240 kHz`, `48 kHz`) vía `Soapy RTLSDR` | RTL-SDR |
| [rx-fm-rtlsdr-2048k](./05-receptores-sdr/rx-fm-rtlsdr-2048k/README.md) | `RTL_SDR_FM_Receiver.grc` | Receptor FM mono clásico a `2.048 MS/s` con `Rational Resampler` `3/32` | RTL-SDR |
| [rx-fm-rtlsdr-estereo-pll](./05-receptores-sdr/rx-fm-rtlsdr-estereo-pll/README.md) | `RTL_SDR_rcv.grc` | Receptor FM estéreo con decodificador PLL (`WBFM Receive PLL`) | RTL-SDR |
| [rx-fm-offset-osmosdr](./05-receptores-sdr/rx-fm-offset-osmosdr/README.md) | `rx_fm_hackrf.grc`, `rx_fm_rtlsdr.grc` | Receptores WBFM con sintonía desplazada `+400 kHz` (`Frequency Xlating FIR`) | HackRF One / RTL-SDR |
| [rx-am-rtlsdr-soapy](./05-receptores-sdr/rx-am-rtlsdr-soapy/README.md) | `RX_AM_MUSICA_RTLSDR.grc` | Receptor AM DSB-LC (`920 MHz`, `Complex to Mag`, `DC Blocker`, audio mono `48 kHz`) | RTL-SDR |
| [rx-am-rtlsdr-xlating](./05-receptores-sdr/rx-am-rtlsdr-xlating/README.md) | `receptor_de_AM.grc` | Receptor AM en `920.00 MHz` con offset `-50 kHz` mediante `Frequency Xlating FIR` | RTL-SDR |
| [rx-am-universal-soapy](./05-receptores-sdr/rx-am-universal-soapy/README.md) | `receptor_am_sdr.grc` | Receptor AM en banda ISM `433.5 MHz` con `Soapy Custom Source` | RTL-SDR / Soapy |

---

## Requisitos e Instalación

### Software
- **GNU Radio 3.10 o superior** (todos los diagramas fueron validados con `grcc` **3.10.12.0**).
  - **Windows:** Instalar mediante [radioconda](https://github.com/ryanvolz/radioconda) (incluye GNU Radio Companion, Python, `SoapySDR`, `gr-osmosdr` y `gr-iio`).
  - **Ubuntu / Debian:**
    ```bash
    sudo apt update
    sudo apt install gnuradio soapysdr-tools libsoapysdr-dev hackrf rtl-sdr gr-osmosdr
    ```
- **Librerías Python auxiliares** (solo para `validacion-am-banda-base`): `numpy`, `scipy`, `matplotlib`, `pyyaml`.

### Hardware (opcional según la categoría)
- Las categorías **`01-modulacion-am`**, **`02-modulacion-fm`** y **`03-modulacion-pm`** funcionan **100 % por software** sin equipos SDR.
- Las categorías **`04-transmisores-sdr`** y **`05-receptores-sdr`** requieren el hardware SDR correspondiente (**HackRF One**, **RTL-SDR** o **ADALM-PlutoSDR**).

---

## Cómo Ejecutar una Simulación

1. Clona o descarga el repositorio:
   ```bash
   git clone https://github.com/miguelproxx24/Simulaciones-de-GNU-Radio.git
   cd Simulaciones-de-GNU-Radio
   ```
2. Entra en la carpeta de la simulación deseada (por ejemplo `02-modulacion-fm/simulacion-emisor-fm/`) para que las rutas relativas de archivos `.wav` resuelvan directamente.
3. Abre el archivo `.grc` con **GNU Radio Companion**:
   ```bash
   gnuradio-companion sim_emisor_fm.grc
   ```
4. Presiona **F5** para generar el código Python y **F6** para ejecutar el diagrama.

---

## Seguridad RF y Buenas Prácticas de Laboratorio

- **Protección del receptor:** El HackRF One puede entregar hasta `+5` a `+15 dBm`. Si conectas un transmisor a un RTL-SDR por cable coaxial, intercala siempre **al menos 30–40 dB de atenuación en línea** para evitar saturación o daños en el front-end receptor.
- **Uso de frecuencias permitidas:** Las simulaciones en `88–108 MHz` (`103.8 MHz`) están diseñadas exclusivamente para pruebas en **laboratorio controlado** (cable atenuado, carga fantasma o recinto apantallado). Nunca transmitas sin autorización sobre bandas licenciadas ni con el amplificador RF activado (`AMP = False`, `VGA` bajo).
- **Sin `Throttle` en hardware real:** Ninguno de los flujos destinados a hardware SDR (`04-transmisores-sdr` y `05-receptores-sdr`) incluye el bloque `Throttle`, evitando conflictos de doble reloj.

---

## Resumen de Auditoría y Criterios de Selección

Durante el análisis previo del equipo se encontraron **62 archivos `.grc`** (52 hashes SHA-256 únicos), de los cuales se validaron y seleccionaron **25 diagramas únicos** más la suite de validación en banda base:

- **25 diagramas seleccionados y validados:** Todos compilan sin errores con `grcc 3.10.12.0`. Los flujos de simulación pura FM (`sim_emisor_fm.grc`, `sim_receptor_fm.grc`) y validación AM en banda base (`validacion_banda_base.py`) fueron además ejecutados en vivo; los flujos de hardware SDR quedan validados en compilación y topología, con la prueba RF física pendiente por ausencia de SDR conectado al equipo.
- **37 archivos descartados:**
  - **1 archivo con error de compilación:** `modulaciones_pm_fm_grc/modulacion_fm.grc`.
  - **10 duplicados exactos por SHA-256:** Copias idénticas distribuidas en múltiples carpetas de respaldo y descargas.
  - **17 versiones intermedias o simplificadas superadas:** Variantes previas de `Modulacion_PM_FM` sin variables de Carson ni controles Qt GUI, y copias tempranas de receptores AM/FM sin controles de ganancia.
  - **9 borradores sin título o pruebas mínimas:** Pruebas iniciales de 4–20 bloques (`untitled.grc`, `simulacion2.grc`, `simulacion3.grc`, `demo_en_vivo.grc`, `prueba_tono_fm.grc`, `simulacion_2.grc`, `receptor.grc`, `receptorFM.grc`, `receptor_de_AM_prueba.grc`).
