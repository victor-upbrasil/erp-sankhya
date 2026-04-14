# UP Brasil — Lançamentos Contábeis

Interface front-end para consulta, indicadores e exportação de lançamentos contábeis integrada ao ERP Sankhya.

Status: Proof-of-concept (ajustes para produção aplicados no HTML).

## Visão geral

Este projeto contém um layout HTML/CSS/JS para consultar lançamentos contábeis a partir do Sankhya (serviço `DbExplorerSP.executeQuery`). A interface permite filtros, visualização por página, KPIs e exportação em CSV/Excel.

## Principais pontos da regra de negócio
- `empresa` é obrigatório e deve ser inteiro.
- `refIni` e `refFin` (formato `YYYY-MM`) definem o intervalo de referência; `refIni` não deve ser maior que `refFin`.
- Exportações podem atingir grandes volumes — recomenda-se execução no servidor (jobs assíncronos) para produção.

## Avisos de segurança
- NÃO construa SQL dinâmico no cliente em produção. Implemente um endpoint servidor que valide parâmetros e use prepared statements.
- Evite expor credenciais e tokens; use variáveis de ambiente e GitHub Secrets.
- Evite inserir HTML via `innerHTML` com conteúdo não confiável; use `textContent` ou criação de nós DOM.

## Requisitos
- Navegador moderno (Chrome, Edge, Firefox) com suporte a fetch/ES2017.
- Python 3.8+ (para scripts de verificação/testes presentes)

## Quick start

1. Clone o repositório:

```bash
git clone https://github.com/victor-upbrasil/erp-sankhya.git
cd erp-sankhya
```

2. Abrir a interface (modo rápido):

- Abra `layout_up_lancamentos/index.html` em um navegador.

3. Usar servidor estático (recomendado para testes):

```bash
# Python 3
python -m http.server 8000 --directory layout_up_lancamentos
# então acesse http://localhost:8000
```

4. Rodar verificações/tests (se houver):

```bash
python -m pip install -r requirements.txt
python run_checks.py
pytest -q
```

## Variáveis de ambiente (exemplo)

Coloque valores reais em um arquivo `.env` (NUNCA commite esse arquivo):

- `SANKHYA_BASE_URL` — URL base do Sankhya (ex.: `https://erp.exemplo.com`)
- `SANKHYA_SERVICE_PATH` — geralmente `/mge/service.sbr`
- `PAGE_SIZE` — tamanho de página padrão (ex.: `20`)
- `VIEW_MAX_ROWS` — limite de linhas para visualização (ex.: `5000`)

## Como funciona (resumo técnico)

O front-end atualmente monta SQL e chama o endpoint Sankhya via POST com o payload JSON. Em produção, substitua essa etapa por um serviço intermediário que:

- receba filtros do front-end;
- valide e sanitize os parâmetros;
- construa consultas parametrizadas/prepared statements;
- chame o Sankhya e retorne o JSON paginado ao cliente.

## Contribuição
- Use `feature/*` branches e PRs para `main`.
- Padrão de commits: Conventional Commits (`feat:`, `fix:`, `docs:`, `chore:`).

## Licença
Escolha uma licença adequada (ex.: MIT). Adicione um arquivo `LICENSE` no repositório.

---

Mantido por: Victor — https://github.com/victor-upbrasil
