from datetime import date, timedelta
from pathlib import Path
import requests

URL = "https://www.bcb.gov.br/content/focus/focus/R{ymd}.pdf"
UA = "Mozilla/5.0 (compatible; routine-focus/1.0)"


def ultima_segunda(hoje: date) -> date:
    # weekday() de segunda é 0; o `or 7` força segunda a recuar uma semana
    return hoje - timedelta(days=(hoje.weekday() or 7))


def baixar(dest: Path) -> tuple[date, Path]:
    dest.mkdir(parents=True, exist_ok=True)
    candidato = ultima_segunda(date.today())
    for _ in range(7):
        ymd = candidato.strftime("%Y%m%d")
        resp = requests.get(URL.format(ymd=ymd), headers={"User-Agent": UA}, timeout=30)
        if resp.status_code == 200 and resp.content[:4] == b"%PDF":
            arq = dest / f"focus_{candidato}.pdf"
            arq.write_bytes(resp.content)
            return candidato, arq
        candidato -= timedelta(days=1)
    raise RuntimeError("Nenhum PDF do Focus encontrado nos últimos 7 dias.")