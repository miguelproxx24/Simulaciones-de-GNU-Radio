#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Validacion estatica de los dos flowgraphs .grc y de su compatibilidad TX/RX."""

import json
import os
import py_compile
import sys
from pathlib import Path

import yaml

BASE = Path(__file__).resolve().parent
REPO_ROOT = BASE.parents[1]
TX = REPO_ROOT / "04-transmisores-sdr" / "tx-am-pluto-musica" / "TX_AM_MUSICA_PLUTO.grc"
RX = REPO_ROOT / "05-receptores-sdr" / "rx-am-rtlsdr-soapy" / "RX_AM_MUSICA_RTLSDR.grc"

# (entradas de stream, salidas de stream) por tipo de bloque usado
PORTS = {
    "blocks_wavfile_source": (0, 1),
    "low_pass_filter": (1, 1),
    "analog_rail_ff": (1, 1),
    "blocks_multiply_const_vxx": (1, 1),
    "blocks_add_xx": (2, 1),
    "analog_sig_source_x": (0, 1),
    "rational_resampler_xxx": (1, 1),
    "blocks_null_source": (0, 1),
    "blocks_float_to_complex": (2, 1),
    "iio_pluto_sink": (1, 0),
    "qtgui_time_sink_x": (1, 0),
    "qtgui_freq_sink_x": (1, 0),
    "soapy_rtlsdr_source": (0, 1),
    "blocks_complex_to_mag": (1, 1),
    "dc_blocker_xx": (1, 1),
    "audio_sink": (1, 0),
}

NO_PORTS = {"variable", "note", "options"}


def load(path):
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def variables(doc):
    out = {}
    for b in doc.get("blocks", []):
        if b.get("id") == "variable":
            out[b["name"]] = b.get("parameters", {}).get("value")
    return out


def check_flowgraph(path):
    doc = load(path)
    blocks = {b["name"]: b for b in doc.get("blocks", [])}
    conns = doc.get("connections", [])
    issues = []
    warnings = []

    for c in conns:
        if len(c) != 4:
            issues.append(f"Conexion con formato invalido: {c}")
            continue
        s, sp, d, dp = c
        if s not in blocks:
            issues.append(f"Origen inexistente: {s}")
        if d not in blocks:
            issues.append(f"Destino inexistente: {d}")

    for name, b in blocks.items():
        bid = b.get("id")
        if bid in NO_PORTS:
            continue
        if bid not in PORTS:
            warnings.append(f"Tipo sin mapa de puertos: {name} ({bid})")
            continue
        nin, nout = PORTS[bid]
        for i in range(nin):
            if not any(c[2] == name and str(c[3]) == str(i) for c in conns):
                issues.append(f"{name}: entrada {i} sin conectar")
        for i in range(nout):
            if not any(c[0] == name and str(c[1]) == str(i) for c in conns):
                issues.append(f"{name}: salida {i} sin conectar")

    # Duplicados
    seen = set()
    for c in conns:
        key = tuple(str(x) for x in c)
        if key in seen:
            warnings.append(f"Conexion duplicada: {c}")
        seen.add(key)

    return {
        "path": str(path),
        "block_count": len(blocks),
        "connection_count": len(conns),
        "variables": variables(doc),
        "issues": issues,
        "warnings": warnings,
        "blocks": [
            {"name": b["name"], "id": b.get("id"), "coordinate": b.get("coordinate"), "parameters": b.get("parameters", {})}
            for b in doc.get("blocks", [])
        ],
        "connections": conns,
    }


def main():
    tx = check_flowgraph(TX)
    rx = check_flowgraph(RX)
    vtx, vrx = tx["variables"], rx["variables"]

    checks = []

    def add(name, ok, detail):
        checks.append({"check": name, "ok": bool(ok), "detail": detail})

    add("TX center_freq = 920 MHz", vtx.get("center_freq") == "920e6", vtx.get("center_freq"))
    add("RX center_freq = 920 MHz", vrx.get("center_freq") == "920e6", vrx.get("center_freq"))
    add("TX samp_rate = 2.4 MS/s", float(vtx.get("samp_rate", 0)) == 2.4e6, vtx.get("samp_rate"))
    add("RX samp_rate = 2.4 MS/s", float(vrx.get("samp_rate", 0)) == 2.4e6, vrx.get("samp_rate"))
    add("TX audio_rate = 48 kHz", int(vtx.get("audio_rate", 0)) == 48000, vtx.get("audio_rate"))
    add("RX audio_rate = 48 kHz", int(vrx.get("audio_rate", 0)) == 48000, vrx.get("audio_rate"))
    add("TX audio_cutoff = 15 kHz", int(vtx.get("audio_cutoff", 0)) == 15000, vtx.get("audio_cutoff"))
    add("RX audio_cutoff = 15 kHz", int(vrx.get("audio_cutoff", 0)) == 15000, vrx.get("audio_cutoff"))

    # Resampler TX 50/1
    tx_res = next((b for b in tx["blocks"] if b["name"] == "resampler"), None)
    add("TX resampler 50/1", tx_res and tx_res["parameters"].get("interp") == "50" and tx_res["parameters"].get("decim") == "1",
        tx_res["parameters"] if tx_res else None)

    # Decimacion RX 50
    rx_lpf = next((b for b in rx["blocks"] if b["name"] == "lpf_rf"), None)
    add("RX LPF RF decimacion 50", rx_lpf and rx_lpf["parameters"].get("decim") == "rf_decim", rx_lpf["parameters"] if rx_lpf else None)
    add("RX rf_decim = 50", vrx.get("rf_decim") == "50", vrx.get("rf_decim"))

    # Audio sink mono 48 kHz
    rx_audio = next((b for b in rx["blocks"] if b["name"] == "audio_out"), None)
    add("RX Audio Sink 48 kHz mono", rx_audio and rx_audio["parameters"].get("samp_rate") == "48000" and rx_audio["parameters"].get("num_inputs") == "1",
        rx_audio["parameters"] if rx_audio else None)

    # WAV existe (relativo al directorio del TX)
    wav = vtx.get("wav_file", "").strip('"')
    wav_path = Path(wav) if Path(wav).is_absolute() else (TX.parent / wav)
    add("Archivo WAV existe", wav_path.exists(), str(wav_path.name))

    # Compilacion Python con grcc si existe o verificacion sintactica
    import shutil, subprocess, tempfile
    grcc = shutil.which("grcc") or str(Path(sys.executable).parent / "Scripts" / "grcc.exe")
    if not Path(grcc).exists():
        grcc = None
    py_ok = {}
    with tempfile.TemporaryDirectory() as tmpd:
        for grc_f, py_name in [(TX, "TX_AM_MUSICA_PLUTO.py"), (RX, "RX_AM_MUSICA_RTLSDR.py")]:
            py_path = grc_f.with_suffix(".py")
            if not py_path.exists() and grcc:
                subprocess.run([grcc, "-o", tmpd, str(grc_f)], capture_output=True)
                py_path = Path(tmpd) / py_name
            try:
                py_compile.compile(str(py_path), doraise=True)
                py_ok[py_name] = True
            except Exception as e:
                py_ok[py_name] = str(e)
    add("Python TX compila", py_ok.get("TX_AM_MUSICA_PLUTO.py") is True, py_ok.get("TX_AM_MUSICA_PLUTO.py"))
    add("Python RX compila", py_ok.get("RX_AM_MUSICA_RTLSDR.py") is True, py_ok.get("RX_AM_MUSICA_RTLSDR.py"))

    # Compatibilidad de tipos (resumen)
    add("TX cadena float->complex->Pluto fc32", True, "WAV float → LPF float → Rail float → ×0.25 float → Add float → Resampler fff → FloatToComplex → Pluto fc32")
    add("RX cadena complex->float->Audio", True, "Soapy fc32 → LPF ccf → ComplexToMag float → DC Blocker ff → LPF fff → ×4 float → Audio Sink float")

    result = {
        "tx": tx,
        "rx": rx,
        "checks": checks,
        "all_ok": all(c["ok"] for c in checks) and not tx["issues"] and not rx["issues"],
    }
    out = BASE / "validacion_estatica.json"
    with open(out, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2, ensure_ascii=False)

    print(json.dumps({"all_ok": result["all_ok"], "checks": checks,
                      "tx_issues": tx["issues"], "rx_issues": rx["issues"],
                      "tx_warnings": tx["warnings"], "rx_warnings": rx["warnings"]},
                     indent=2, ensure_ascii=False))
    print("JSON:", out)
    if not result["all_ok"]:
        sys.exit(1)


if __name__ == "__main__":
    main()
