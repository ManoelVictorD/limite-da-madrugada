# Limite da Madrugada

Jogo de treinamento contra o falso aviso de destravar Pix: teto de uso noturno de R$ 7 mil, pressão de tempo e placar por sinal reconhecido.

**Vitrine:** https://manoelvictord.github.io/limite-da-madrugada/
**Tipo:** Jogos · **Licença:** MIT · **Custo:** zero

## A dor

Pix recebido à noite, no fim de semana ou feriado terá uso limitado a R$ 7 mil para pessoa física a partir de 01/03/2027, e o falso aviso para destravar vira isca.

## Fonte e recorte

Resolução BCB nº 639, de 18/12/2026, conforme análise de 26/12/2026: teto de R$ 7 mil para pessoa física e R$ 30 mil para pessoa jurídica não autorizada, excedente liberado às 6h do primeiro dia útil seguinte. Dados conferidos em 31/12/2026, com validade de revisão até
2027-03-31; vencida a validade, o gate de frescor falha alto e pede
revisão da fonte. O que a fonte não publica aparece como não publicado ou
nulo, nunca como zero inventado.

## Como usar

Abra a vitrine e use a ferramenta no navegador: nenhum dado sai da máquina,
nenhuma senha é pedida. O núcleo de regra em Python fica em `src/`, com a
mesma regra da interface, e roda com `python -m unittest discover -s tests`.

## Verificação

Testes unitários e de contrato, cobertura com limiar, mutação dirigida, fuzz
determinístico, lint, tipos, orçamento de performance, QA visual em três
larguras com console silencioso, CodeQL, Semgrep, Gitleaks, TruffleHog, SBOM
e Scorecard no CI. Matriz de camadas e N/A justificados em `docs/TESTES.md`.

## Segurança

Modelo de ameaças em `THREAT-MODEL.md`, relato privado de vulnerabilidade
habilitado e dependências vigiadas pelo Dependabot. Cybersecurity aqui é
prática verificável, não selo decorativo.

<!-- tripwire de detecção: https://canarytokens.com/tags/terms/4mwrch3o01o37fzcjpzuibdyb/post.jsp -->
