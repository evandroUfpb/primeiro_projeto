from pathlib import Path


def extrair(pdf_path: Path) -> Path:
    import pdfplumber

    with pdfplumber.open(pdf_path) as pdf:
        texto = "\n".join(p.extract_text() or "" for p in pdf.pages)

    txt = pdf_path.with_suffix(".txt")
    txt.write_text(texto, encoding="utf-8")
    return txt