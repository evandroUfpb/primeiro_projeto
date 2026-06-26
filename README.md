# Focus BCB — Pipeline de Resumo Executivo

Pipeline semanal que **baixa o boletim Focus do Banco Central do Brasil em PDF**, extrai o texto e — numa automação agendada — aciona um agente de IA para gerar um resumo executivo em Markdown com as principais revisões da semana.

> **Separação de responsabilidades:** os scripts Python (`src/`) cuidam exclusivamente de baixar e extrair o texto do PDF. A leitura do texto e a geração do resumo são realizadas por um agente de IA configurado separadamente, que consome o `.txt` produzido por esses scripts.

---

## Estrutura

```
.
├── src/
│   ├── baixar_focus.py     # Baixa o PDF mais recente do BCB e salva em data/
│   └── extrair_texto.py    # Extrai o texto do PDF e salva um .txt ao lado
│
├── tests/
│   └── test_baixar_focus.py  # Testes unitários (lógica de data, sem rede)
│
├── data/                   # PDFs baixados (gerado automaticamente, no .gitignore)
├── output/                 # Resumos gerados pelo agente em Markdown
│   └── focus/
│       └── focus_AAAA-MM-DD.md
│
├── .github/
│   └── workflows/          # GitHub Actions: disparo do download semanal
│
├── demo.py                 # Script de demonstração local (baixa + extrai)
├── pytest.ini              # Configuração do pytest (marcadores, testpaths)
├── requiremets.txt         # Dependências Python
└── CLAUDE.md               # Instruções para o agente de IA (convenções e regras)
```

---

## Como rodar localmente

**1. Instalar as dependências:**

```bash
python -m pip install -r requiremets.txt
```

**2. Executar o pipeline de download e extração:**

```bash
python demo.py
```

Adicione a flag `--abrir` para que o arquivo `.txt` extraído seja aberto automaticamente no navegador ao final:

```bash
python demo.py --abrir
```

O script irá:
1. Baixar o PDF do Focus mais recente do site do BCB e salvá-lo em `data/`
2. Extrair o texto do PDF e salvar um `.txt` no mesmo diretório

> **Nota sobre feriados:** se a segunda-feira mais recente não tiver PDF disponível, o script retrocede dia a dia por até 7 dias antes de desistir.

---

## Testes

Rodar todos os testes (incluindo os que fazem chamadas de rede):

```bash
pytest
```

Rodar apenas os testes **sem acesso à rede** (mais rápido, ideal para CI local):

```bash
pytest -m "not network"
```

Os testes de rede estão marcados com `@pytest.mark.network` e podem ser pulados em ambientes sem conectividade ou em pipelines que não precisam validar a URL do BCB.

---

## Pipeline em duas etapas

O pipeline é dividido em duas etapas com responsabilidades distintas:

### Etapa 1 — Download via GitHub Actions

O boletim Focus é baixado por um **GitHub Action** agendado (toda segunda-feira). Essa separação existe por um motivo prático: **o Banco Central bloqueia requisições originadas de IPs de provedores de cloud** (AWS, GCP, Azure etc.), mas libera IPs residenciais e de GitHub-hosted runners.

O Action executa `src/baixar_focus.py`, salva o PDF em `data/` e faz commit do arquivo no repositório.

### Etapa 2 — Resumo executivo pelo agente

Com o texto do PDF já extraído e disponível no repositório, a **automação do agente de IA** é acionada. O agente lê o `.txt` gerado por `src/extrair_texto.py`, analisa o conteúdo e produz um resumo executivo em Markdown com:

- As medianas das principais expectativas (IPCA, Selic, câmbio, PIB)
- As três revisões mais relevantes da semana
- Citações literais dos números presentes no boletim

O resumo é salvo em `output/focus/focus_AAAA-MM-DD.md` e submetido via Pull Request na branch `claude/focus-AAAA-MM-DD`.

> ⚠️ **Regra de ouro:** o agente nunca inventa números. Toda mediana citada no resumo deve estar presente no PDF original.

---

## Fonte

- Página oficial: <https://www.bcb.gov.br/publicacoes/focus>
- URL do PDF: `https://www.bcb.gov.br/content/focus/focus/R{AAAAMMDD}.pdf`
