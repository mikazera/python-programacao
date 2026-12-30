#!/usr/bin/env python3
"""Registro diário de progresso real — o que preenche o bloquinho verde.

O gráfico de contribuições do GitHub só pinta o dia em que existe commit
real feito e enviado (push) naquele dia, com o e-mail da conta. Este
script cria/atualiza `registros/AAAA-MM-DD.md` com o trabalho de verdade
do dia. Sem backdating, sem commit vazio fingido, sem automação falsa:
um dia = um registro honesto do que foi feito.

Uso:
    python3 registro_diario.py --nota "Rodei diagnóstico Kaggle CPU"
    python3 registro_diario.py --projeto "Vídeo Campeão" --metrica "abordagens=0 pix=0"
"""
from __future__ import annotations

import argparse
from datetime import date
from pathlib import Path

BASE = Path(__file__).resolve().parent


def registrar(nota: str, projeto: str = "", metrica: str = "",
              dia: date | None = None, pasta: Path | None = None) -> Path:
    dia = dia or date.today()
    pasta = pasta or (BASE / "registros")
    pasta.mkdir(parents=True, exist_ok=True)
    arquivo = pasta / f"{dia.isoformat()}.md"
    if not arquivo.exists():
        arquivo.write_text(
            f"# Progresso real — {dia.isoformat()}\n\n"
            "Mikael Kenedy Mota · GitHub `mikazera` · Kaggle `mikaelkenedymota`\n\n",
            encoding="utf-8")
    linha = f"- {nota}"
    if projeto:
        linha += f" · projeto: {projeto}"
    if metrica:
        linha += f" · métrica real: {metrica}"
    with arquivo.open("a", encoding="utf-8") as f:
        f.write(linha + "\n")
    return arquivo


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--nota", required=True, help="o que foi feito de verdade hoje")
    p.add_argument("--projeto", default="")
    p.add_argument("--metrica", default="", help="número real, incluindo zero")
    args = p.parse_args(argv)
    arquivo = registrar(args.nota, args.projeto, args.metrica)
    print(f"registro salvo em {arquivo}")
    print("Próximo passo (só com OK do Mikael): git add, commit e push no dia — "
          "é o push do commit real que pinta o bloquinho verde.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
