"""Pipeline Vídeo IA Hollywood + legenda pt-BR — Mikael.

Regras fixas: rosto 100% original (nunca mudar), grade cinema equilibrada
(contraste/brilho/saturação/luz), formato 1080x1920 30fps, legenda pt-BR
revisada antes de queimar, verificar áudio e reprodução antes de entregar.
Este módulo só monta o plano/etapas — não altera vídeo nem rosto.
"""

ETAPAS = ["transcrever_ptbr", "revisar_legenda", "grade_hollywood",
          "legendar", "verificar_audio_e_reproducao"]


def plano_video(nome_arquivo: str) -> dict:
    if not nome_arquivo.strip():
        raise ValueError("nome_arquivo vazio")
    return {
        "arquivo": nome_arquivo,
        "formato": "1080x1920",
        "fps": 30,
        "rosto": "100% original — nunca mudar",
        "etapas": list(ETAPAS),
        "publicar": "somente com OK do Mikael na versão exata",
    }


if __name__ == "__main__":
    print(plano_video("video-cru.mp4"))
