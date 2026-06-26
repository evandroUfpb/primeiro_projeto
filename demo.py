import sys
from pathlib import Path

ROOT = Path(__file__).parent
sys.path.insert(0, str(ROOT / "src"))

from baixar_focus import baixar
from extrair_texto import extrair

data_pub, pdf = baixar(ROOT / "data")
print(f"[1/2] PDF baixado: {pdf.name} ({pdf.stat().st_size // 1024} KB)")

txt = extrair(pdf)
print(f"[2/2] Texto extraído: {txt}")