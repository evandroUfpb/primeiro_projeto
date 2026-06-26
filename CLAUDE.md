# Resumo Focus — Routine semanal

## Objetivo

Toda segunda-feira, baixar o boletim Focus do BCB em PDF, gerar resumo
executivo + análise das três principais revisões da semana, abrir PR com
o markdown pronto.

## Fonte

- Página: https://www.bcb.gov.br/publicacoes/focus
- PDF: https://www.bcb.gov.br/content/focus/focus/R{AAAAMMDD}.pdf

## Convenções

- Saída: `output/focus/focus_AAAA-MM-DD.md` (nunca sobrescreve)
- Branch: `claude/focus-AAAA-MM-DD`
- Push direto em `main` é proibido

## Regras

- Nunca inventar número. Toda mediana citada deve estar no PDF.
- Citação literal entre aspas é preferível quando o boletim traz
  número-chave atualizado.
- Quando segunda é feriado, o script retrocede dia a dia até 7 dias antes
  de desistir.