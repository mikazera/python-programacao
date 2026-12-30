#!/usr/bin/env python3
"""Diagnóstico real da máquina atual (local ou Kaggle CPU/GPU/TPU).

Só biblioteca padrão. Não inventa número: mede núcleos, RAM, disco e
procura sinais de GPU/TPU no ambiente. Uso:
    python3 diagnostico_kaggle.py
    python3 diagnostico_kaggle.py --json
    python3 diagnostico_kaggle.py --salvar registros/diagnostico.md
"""
from __future__ import annotations

import argparse
import json
import os
import platform
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path


def ram_total_gb() -> float | None:
    """RAM total em GiB via /proc/meminfo (Linux/Kaggle); None se não der."""
    try:
        for linha in Path("/proc/meminfo").read_text(encoding="utf-8").splitlines():
            if linha.startswith("MemTotal:"):
                kb = int(linha.split()[1])
                return round(kb / 1024 / 1024, 2)
    except (OSError, ValueError, IndexError):
        return None
    return None


def detectar_gpu() -> str:
    if shutil.which("nvidia-smi"):
        try:
            saida = subprocess.run(
                ["nvidia-smi", "--query-gpu=name,memory.total",
                 "--format=csv,noheader"],
                capture_output=True, text=True, timeout=10, check=False,
            ).stdout.strip()
            if saida:
                return saida.splitlines()[0].strip()
        except (OSError, subprocess.TimeoutExpired):
            pass
    return "não detectada nesta sessão"


def detectar_tpu() -> str:
    sinais = [k for k in os.environ if "TPU" in k.upper()]
    if sinais or Path("/dev/accel0").exists():
        return "sinais de TPU no ambiente: " + (", ".join(sorted(sinais)) or "/dev/accel0")
    return "não detectada nesta sessão"


def diagnostico() -> dict:
    uso = shutil.disk_usage(Path.cwd())
    no_kaggle = bool(os.environ.get("KAGGLE_KERNEL_RUN_TYPE")
                     or Path("/kaggle").exists())
    return {
        "quando_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "ambiente": "Kaggle" if no_kaggle else "local (fora do Kaggle)",
        "python": platform.python_version(),
        "sistema": f"{platform.system()} {platform.machine()}",
        "nucleos_cpu_logicos": os.cpu_count(),
        "ram_total_gib": ram_total_gb(),
        "disco_livre_gib": round(uso.free / 1024**3, 2),
        "disco_total_gib": round(uso.total / 1024**3, 2),
        "gpu": detectar_gpu(),
        "tpu": detectar_tpu(),
        "limites_kaggle_referencia": {
            "cpu": "4 núcleos, ~30 GB RAM, sessão até 12h",
            "gpu": "P100 ou T4 x2, ~29 GB RAM, quota 30h/semana",
            "tpu": "1 VM, 96 núcleos, 330 GB RAM da VM, quota 20h/semana, sessão até 9h",
            "disco_salvo_working": "20 GB em /kaggle/working",
            "aviso": "330 GB é RAM da VM TPU, NÃO é armazenamento.",
        },
    }


def para_markdown(d: dict) -> str:
    linhas = [f"# Diagnóstico — {d['quando_utc']}", ""]
    for chave in ("ambiente", "python", "sistema", "nucleos_cpu_logicos",
                  "ram_total_gib", "disco_livre_gib", "disco_total_gib",
                  "gpu", "tpu"):
        linhas.append(f"- **{chave}**: {d[chave]}")
    linhas += ["", "## Limites Kaggle (referência oficial registrada)"]
    for chave, valor in d["limites_kaggle_referencia"].items():
        linhas.append(f"- **{chave}**: {valor}")
    return "\n".join(linhas) + "\n"


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--json", action="store_true", help="saída em JSON")
    p.add_argument("--salvar", metavar="ARQUIVO", help="salvar relatório .md")
    args = p.parse_args(argv)
    d = diagnostico()
    print(json.dumps(d, ensure_ascii=False, indent=2) if args.json
          else para_markdown(d), end="" if not args.json else "\n")
    if args.salvar:
        destino = Path(args.salvar)
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text(para_markdown(d), encoding="utf-8")
        print(f"salvo em {destino}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
