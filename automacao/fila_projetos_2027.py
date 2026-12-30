#!/usr/bin/env python3
"""Fila de projetos 2027 — bolso/Pix, com métrica honesta.

Guarda a fila em `fila_2027.json` ao lado deste script. Nada aqui aborda
cliente nem publica: é organização interna. Abordagem/publicação só com
OK do Mikael no texto, prospecto e preço exatos.

Uso:
    python3 fila_projetos_2027.py listar
    python3 fila_projetos_2027.py proximo
    python3 fila_projetos_2027.py concluir 1 --metrica "abordagens=0 pix=0"
    python3 fila_projetos_2027.py adicionar "Novo projeto" --preco "R$ 29,90"
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
ARQUIVO_PADRAO = BASE / "fila_2027.json"

FILA_INICIAL = [
    {"projeto": "Vídeo Campeão Hollywood + legenda pt-BR",
     "preco": "R$ 29,90 teste · 4 por R$ 99,90", "status": "aguardando OK da v5 e dos textos",
     "metrica": "abordagens=0 respostas=0 pix=R$ 0"},
    {"projeto": "Perfil Campeão Dev IA (GitHub + Hermes + Kaggle)",
     "preco": "R$ 49,90 / 99,90 / 149,90", "status": "aguardando OK de preço na página",
     "metrica": "abordagens=0 respostas=0 pix=R$ 0"},
    {"projeto": "Notebook público Kaggle nº 1 (show-first)",
     "preco": "grátis (prova pública)", "status": "preparado, aguardando OK para publicar",
     "metrica": "publicado=0 votos=0"},
    {"projeto": "Curso Kaggle Python -> Pandas -> Intro ML",
     "preco": "grátis", "status": "fila 2027", "metrica": "cursos_concluidos=0"},
    {"projeto": "Transcritor pt-BR em lote (Whisper) — estudo Kaggle, serviço fora da quota",
     "preco": "a definir com OK", "status": "fila 2027", "metrica": "clientes=0 pix=R$ 0"},
]


def carregar(arquivo: Path = ARQUIVO_PADRAO) -> list[dict]:
    if arquivo.exists():
        return json.loads(arquivo.read_text(encoding="utf-8"))
    salvar(FILA_INICIAL, arquivo)
    return [dict(item) for item in FILA_INICIAL]


def salvar(fila: list[dict], arquivo: Path = ARQUIVO_PADRAO) -> None:
    arquivo.write_text(json.dumps(fila, ensure_ascii=False, indent=2) + "\n",
                       encoding="utf-8")


def proximo(fila: list[dict]) -> dict | None:
    for item in fila:
        if not item["status"].startswith("concluído"):
            return item
    return None


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="comando", required=True)
    sub.add_parser("listar")
    sub.add_parser("proximo")
    c = sub.add_parser("concluir"); c.add_argument("numero", type=int)
    c.add_argument("--metrica", default="")
    a = sub.add_parser("adicionar"); a.add_argument("projeto")
    a.add_argument("--preco", default="a definir com OK")
    args = p.parse_args(argv)

    fila = carregar()
    if args.comando == "listar":
        for i, item in enumerate(fila, 1):
            print(f"{i}. [{item['status']}] {item['projeto']} — {item['preco']} "
                  f"· {item['metrica']}")
    elif args.comando == "proximo":
        item = proximo(fila)
        print(f"Próximo: {item['projeto']} — {item['status']}" if item
              else "Fila concluída.")
    elif args.comando == "concluir":
        item = fila[args.numero - 1]
        item["status"] = "concluído"
        if args.metrica:
            item["metrica"] = args.metrica
        salvar(fila)
        print(f"Concluído: {item['projeto']} · {item['metrica']}")
    elif args.comando == "adicionar":
        fila.append({"projeto": args.projeto, "preco": args.preco,
                     "status": "fila 2027", "metrica": "abordagens=0 pix=R$ 0"})
        salvar(fila)
        print(f"Adicionado na posição {len(fila)}: {args.projeto}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
