"""Libera uma dica a cada intervalo, contado a partir do clique no botão."""

INTERVALO = 120  # segundos


def adiantar(dicas, inicio, agora):
    """Devolve um novo início que libera a próxima dica agora."""
    liberadas = len(estado(dicas, inicio, agora)["liberadas"])
    if liberadas >= len(dicas):
        return inicio
    return agora - (liberadas + 1) * INTERVALO


def estado(dicas, inicio, agora):
    total = len(dicas)
    if inicio is None:
        return {"ativo": False, "liberadas": [], "total": total, "proxima_em": None}
    quantas = max(0, min(total, int((agora - inicio) // INTERVALO)))
    proxima = None
    if quantas < total:
        proxima = max(0, round(inicio + (quantas + 1) * INTERVALO - agora))
    return {"ativo": True, "liberadas": dicas[:quantas], "total": total, "proxima_em": proxima}
