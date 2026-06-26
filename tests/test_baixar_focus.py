from datetime import date
from baixar_focus import ultima_segunda


def test_ultima_segunda_quinta():
    # quinta 21/05/2026 → segunda 18/05/2026
    assert ultima_segunda(date(2026, 5, 21)) == date(2026, 5, 18)


def test_ultima_segunda_se_hoje_e_segunda():
    # segunda 18/05/2026 → segunda anterior 11/05/2026 (o truque `or 7`)
    assert ultima_segunda(date(2026, 5, 18)) == date(2026, 5, 11)