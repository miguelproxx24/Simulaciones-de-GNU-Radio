#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Validacion en banda base de la arquitectura TX/RX AM DSB-LC.
No usa hardware SDR: simula la cadena completa con los mismos bloques,
parametros y tipos de dato que los diagramas .grc.

TX: WAV -> LPF 15k -> Rail +-1 -> x0.25 -> +0.5 -> Resampler 50/1 -> FloatToComplex
RX: complejo -> LPF 20k decim 50 -> ComplexToMag -> DC Blocker -> LPF 15k -> x4
"""

import json
import os
import numpy as np
from scipy.io import wavfile
from scipy import signal
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from gnuradio import gr, blocks, filter, analog
from gnuradio.filter import firdes
from gnuradio.fft import window

BASE = os.path.dirname(os.path.abspath(__file__))
WAV = os.environ.get("VALIDACION_WAV", os.path.join(BASE, "PRUEBA_1KHZ_NORMALIZADA.wav"))
PREFIX = os.environ.get("VALIDACION_PREFIX", "validacion_banda_base")
OUT_JSON = os.path.join(BASE, PREFIX + ".json")
OUT_TX = os.path.join(BASE, PREFIX + "_tx.png")
OUT_RX = os.path.join(BASE, PREFIX + "_rx.png")

SAMP_RATE = 2.4e6
AUDIO_RATE = 48000
AUDIO_CUTOFF = 15000
AUDIO_TRANSITION = 3000
RF_CUTOFF = 20000
RF_TRANSITION = 2000
RF_DECIM = 50
AUDIO_VOLUME = 4.0


class ValidacionAM(gr.top_block):
    def __init__(self):
        super().__init__("Validacion banda base TX/RX AM DSB-LC")

        # ---------- TX ----------
        self.wav_src = blocks.wavfile_source(WAV, False)
        self.lpf_audio = filter.fir_filter_fff(
            1,
            firdes.low_pass(1, AUDIO_RATE, AUDIO_CUTOFF, AUDIO_TRANSITION,
                            window.WIN_HAMMING, 6.76),
        )
        self.clip_audio = analog.rail_ff(-1.0, 1.0)
        self.mult_audio = blocks.multiply_const_ff(0.25)
        self.dc_source = analog.sig_source_f(AUDIO_RATE, analog.GR_CONST_WAVE,
                                             0, 0, 0.5, 0)
        self.add_dc = blocks.add_vff(1)
        self.resampler = filter.rational_resampler_fff(
            interpolation=50,
            decimation=1,
            taps=firdes.low_pass(50, SAMP_RATE, AUDIO_CUTOFF, AUDIO_TRANSITION,
                                 window.WIN_HAMMING),
            fractional_bw=0,
        )
        self.null_source = blocks.null_source(gr.sizeof_float)
        self.float_to_complex = blocks.float_to_complex(1)
        self.tx_sink = blocks.vector_sink_c()

        # ---------- RX ----------
        self.lpf_rf = filter.fir_filter_ccf(
            RF_DECIM,
            firdes.low_pass(1, SAMP_RATE, RF_CUTOFF, RF_TRANSITION,
                            window.WIN_HAMMING, 6.76),
        )
        self.complex_to_mag = blocks.complex_to_mag(1)
        self.dc_blocker = filter.dc_blocker_ff(1024, True)
        self.lpf_audio_rx = filter.fir_filter_fff(
            1,
            firdes.low_pass(1, AUDIO_RATE, AUDIO_CUTOFF, AUDIO_TRANSITION,
                            window.WIN_HAMMING, 6.76),
        )
        self.mult_audio_rx = blocks.multiply_const_ff(AUDIO_VOLUME)
        self.rx_sink = blocks.vector_sink_f()

        # ---------- Conexiones TX ----------
        self.connect(self.wav_src, self.lpf_audio)
        self.connect(self.lpf_audio, self.clip_audio)
        self.connect(self.clip_audio, self.mult_audio)
        self.connect(self.mult_audio, (self.add_dc, 0))
        self.connect(self.dc_source, (self.add_dc, 1))
        self.connect(self.add_dc, self.resampler)
        self.connect(self.resampler, (self.float_to_complex, 0))
        self.connect(self.null_source, (self.float_to_complex, 1))
        self.connect(self.float_to_complex, self.tx_sink)

        # ---------- Conexiones RX (desde la salida I/Q del TX) ----------
        self.connect(self.float_to_complex, self.lpf_rf)
        self.connect(self.lpf_rf, self.complex_to_mag)
        self.connect(self.complex_to_mag, self.dc_blocker)
        self.connect(self.dc_blocker, self.lpf_audio_rx)
        self.connect(self.lpf_audio_rx, self.mult_audio_rx)
        self.connect(self.mult_audio_rx, self.rx_sink)


def main():
    fs_wav, wav = wavfile.read(WAV)
    if wav.dtype == np.int16:
        m_orig = wav.astype(np.float64) / 32768.0
    else:
        m_orig = wav.astype(np.float64)
    if m_orig.ndim > 1:
        m_orig = m_orig.mean(axis=1)
    duration = len(m_orig) / fs_wav

    tb = ValidacionAM()
    tb.run()

    tx = np.asarray(tb.tx_sink.data(), dtype=np.complex128)
    rx = np.asarray(tb.rx_sink.data(), dtype=np.float64)
    env = np.abs(tx)

    # ----- TX: comprobaciones de nivel, tasa y espectro -----
    n_skip_tx = int(0.10 * SAMP_RATE)
    tx_ss = tx[n_skip_tx:]
    env_ss = env[n_skip_tx:]

    tx_rate_measured = len(tx) / duration
    dc_level = float(np.mean(env_ss))
    env_min = float(np.min(env_ss))
    env_max = float(np.max(env_ss))
    m_peak = float(np.max(np.abs(m_orig)))
    mu_est = float((env_max - dc_level) / dc_level) if dc_level else None

    # Espectro TX en banda base (solo una ventana para no cargar memoria)
    nfft = 1 << 18
    tx_win = tx[n_skip_tx:n_skip_tx + nfft]
    tx_spec = np.fft.fftshift(np.fft.fft(tx_win * np.hanning(len(tx_win))))
    tx_freqs = np.fft.fftshift(np.fft.fftfreq(len(tx_win), 1 / SAMP_RATE))
    tx_spec_db = 20 * np.log10(np.abs(tx_spec) / (len(tx_win) / 2) + 1e-12)

    # ----- RX: alineacion y comparacion con el audio original -----
    n_skip_rx = int(0.30 * AUDIO_RATE)
    rx_ss = rx[n_skip_rx:]
    m_ref = m_orig[int(0.30 * AUDIO_RATE):]

    n = min(len(rx_ss), len(m_ref))
    rx_ss = rx_ss[:n]
    m_ref = m_ref[:n]

    # Buscar el desfase de grupo del filtro (correlacion cruzada en una ventana)
    seg = min(len(rx_ss), 3 * AUDIO_RATE)
    corr = signal.correlate(rx_ss[:seg], m_ref[:seg], mode="full", method="fft")
    lag = int(np.argmax(np.abs(corr)) - (seg - 1))
    if lag >= 0:
        a = rx_ss[lag:lag + seg]
        b = m_ref[:len(a)]
    else:
        a = rx_ss[:seg + lag]
        b = m_ref[-lag:-lag + len(a)]

    # Ajuste de escala optimo y correlacion
    denom = float(np.dot(a, a))
    scale = float(np.dot(a, b) / denom) if denom else 0.0
    a_scaled = a * scale
    corr_coef = float(np.corrcoef(a_scaled, b)[0, 1]) if len(a) > 2 else None
    rmse = float(np.sqrt(np.mean((a_scaled - b) ** 2)))
    rms_ref = float(np.sqrt(np.mean(b ** 2)))
    rms_rx = float(np.sqrt(np.mean(a ** 2)))

    # Espectro del audio recuperado
    nfft_rx = 1 << 15
    rx_win = rx_ss[:nfft_rx] * np.hanning(nfft_rx)
    rx_spec = np.fft.rfft(rx_win)
    rx_freqs = np.fft.rfftfreq(nfft_rx, 1 / AUDIO_RATE)
    rx_spec_db = 20 * np.log10(np.abs(rx_spec) / (nfft_rx / 2) + 1e-12)

    result = {
        "wav_file": WAV,
        "wav_fs": int(fs_wav),
        "wav_channels": 1 if wav.ndim == 1 else int(wav.shape[1]),
        "wav_duration_s": round(float(duration), 3),
        "tx_complex_samples": int(len(tx)),
        "tx_rate_measured_sps": round(float(tx_rate_measured), 1),
        "tx_rate_expected_sps": int(SAMP_RATE),
        "tx_rate_error_ppm": round(float((tx_rate_measured - SAMP_RATE) / SAMP_RATE * 1e6), 2),
        "tx_dc_level_mean": round(dc_level, 6),
        "tx_envelope_min": round(env_min, 6),
        "tx_envelope_max": round(env_max, 6),
        "tx_modulation_index_estimated": round(mu_est, 4) if mu_est is not None else None,
        "tx_original_audio_peak": round(m_peak, 6),
        "rx_samples": int(len(rx)),
        "rx_rate_expected_sps": int(AUDIO_RATE),
        "rx_rms": round(rms_rx, 6),
        "reference_rms": round(rms_ref, 6),
        "rx_best_fit_scale": round(scale, 6),
        "rx_group_delay_samples": int(lag),
        "rx_correlation_coefficient": round(corr_coef, 6) if corr_coef is not None else None,
        "rx_rmse_after_scale": round(rmse, 6),
        "rx_snr_estimate_db": round(float(20 * np.log10(rms_ref / (rmse + 1e-12))), 2) if rmse else None,
        "hardware_tests_pending": [
            "Reconocimiento del ADALM-PlutoSDR por libiio/SoapySDR",
            "Reconocimiento del RTL-SDR por SoapySDR",
            "Transmision RF real en 920 MHz",
            "Recepcion RF real y reproduccion en Audio Sink",
        ],
    }

    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2, ensure_ascii=False)

    # ----- Graficas -----
    plt.figure(figsize=(12, 7))
    ax1 = plt.subplot(2, 1, 1)
    t_tx = np.arange(len(tx_ss[: int(0.005 * SAMP_RATE)])) / SAMP_RATE * 1e6
    ax1.plot(t_tx, env_ss[: len(t_tx)], lw=0.8, label="Envolvente |I+jQ|")
    ax1.axhline(dc_level, color="r", ls="--", lw=1, label=f"Nivel DC = {dc_level:.3f}")
    ax1.set_xlabel("Tiempo (µs)")
    ax1.set_ylabel("Amplitud")
    ax1.set_title("TX AM DSB-LC: envolvente en banda base (0.5 + 0.25·m(t))")
    ax1.grid(True, alpha=0.3)
    ax1.legend(loc="upper right")

    ax2 = plt.subplot(2, 1, 2)
    ax2.plot(tx_freqs / 1e3, tx_spec_db, lw=0.8)
    ax2.set_xlim(-40, 40)
    ax2.set_xlabel("Frecuencia respecto a 920 MHz (kHz)")
    ax2.set_ylabel("Magnitud (dB)")
    ax2.set_title("TX: espectro en banda base (portadora en DC + bandas laterales de audio)")
    ax2.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(OUT_TX, dpi=150)
    plt.close()

    plt.figure(figsize=(12, 7))
    ax3 = plt.subplot(2, 1, 1)
    t_rx = np.arange(len(a[: int(0.02 * AUDIO_RATE)])) / AUDIO_RATE * 1e3
    ax3.plot(t_rx, a[: len(t_rx)], lw=0.9, label="Audio recuperado (×4)")
    ax3.plot(t_rx, b[: len(t_rx)], lw=0.9, alpha=0.7, label="Audio original (referencia)")
    ax3.set_xlabel("Tiempo (ms)")
    ax3.set_ylabel("Amplitud")
    ax3.set_title(f"RX AM: audio recuperado vs original (correlación = {corr_coef:.4f})")
    ax3.grid(True, alpha=0.3)
    ax3.legend(loc="upper right")

    ax4 = plt.subplot(2, 1, 2)
    ax4.plot(rx_freqs / 1e3, rx_spec_db, lw=0.8)
    ax4.set_xlim(0, 20)
    ax4.set_xlabel("Frecuencia (kHz)")
    ax4.set_ylabel("Magnitud (dB)")
    ax4.set_title("RX: espectro del audio demodulado (0–20 kHz)")
    ax4.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(OUT_RX, dpi=150)
    plt.close()

    print(json.dumps(result, indent=2, ensure_ascii=False))
    print("PNG:", OUT_TX)
    print("PNG:", OUT_RX)


if __name__ == "__main__":
    main()
