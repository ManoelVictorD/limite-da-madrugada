"""Teto de uso do Pix recebido fora do horário comercial e sinais de golpe."""
from __future__ import annotations

TETO_PF = 7000.0
TETO_PJ = 30000.0
SINAIS = ("pede codigo", "pede taxa", "link fora do aplicativo",
          "urgencia para destravar", "numero desconhecido")


def avaliar(dados: dict) -> dict:
    """Calcula quanto do Pix recebido fica retido e pontua o falso aviso."""
    try:
        recebido = float(dados.get("recebido", 0))
        ja_usado = float(dados.get("ja_usado", 0))
    except (TypeError, ValueError):
        return {"ok": False, "erro": "Valores precisam ser números."}
    if recebido < 0 or ja_usado < 0:
        return {"ok": False, "erro": "Valor negativo não existe neste jogo."}
    teto = TETO_PJ if dados.get("pessoa") == "juridica" else TETO_PF
    fora = bool(dados.get("fora_do_horario", True))
    liberado = recebido if not fora else max(0.0, min(recebido, teto - ja_usado))
    retido = round(recebido - liberado, 2)
    texto = str(dados.get("mensagem", "")).lower()
    sinais = [s for s in SINAIS if s in texto]
    return {
        "ok": True, "teto": teto, "liberado_agora": round(liberado, 2),
        "retido_ate_dia_util_6h": retido, "sinais_de_golpe": sinais,
        "veredito": ("Falso aviso: não clicar, não pagar taxa, não passar código."
                     if sinais else
                     "Sem sinal conhecido; conferir só dentro do aplicativo do banco."),
    }
