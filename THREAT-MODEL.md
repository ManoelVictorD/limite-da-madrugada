# Modelo de ameaças: Limite da Madrugada

## Superfícies

Vitrine estática no GitHub Pages, núcleo Python local e arquivos de dados do
recorte. Sem servidor próprio, sem conta, sem coleta de dado pessoal.

| Ameaça | Controle | Teste |
|---|---|---|
| Entrada maliciosa quebra a regra | Validação de tipo e faixa no núcleo, erro declarado | Testes unitários e fuzz de 3000 entradas |
| Dado externo injeta marcação na interface | Sem innerHTML; texto sempre por textContent | Gate de contrato e QA visual |
| Fonte vence e o número apodrece | Validade 2027-03-31 com gate que falha ao vencer | Workflow de frescor |
| Segredo vaza no repositório | Gitleaks, TruffleHog, secret scanning e push protection | Workflows de secret scan |
| Dependência vulnerável | Dependabot, pip-audit, dependency review e SBOM | CI de dependências |
| Cópia silenciosa do repositório | Canário de detecção plantado e conferido sem acesso | Workflow canary-trava |
| Console poluído esconde erro real | Console silencioso como gate | console-check e QA visual |

## N/A justificados

Autenticação, sessão e banco de dados: superfície inexistente nesta entrega
local e estática. ZAP contra servidor público próprio: inexistente; a
vitrine é estática e o SAST cobre o código. HIL físico: só onde o tipo pede,
com roteiro e ressalva no repositório.

Tripwire de detecção (nunca acessar): https://canarytokens.com/tags/terms/4mwrch3o01o37fzcjpzuibdyb/post.jsp

## Catálogo de ameaças A57 a A64 e matriz de testes A65 (correção 2026-12-31)

Matriz viva deste produto (treino contra o falso aviso de destravar Pix, com teto noturno de R$ 7 mil), revisada na correção da
auditoria de 2026-12-31. Ameaça central: falso aviso que pede código e Pix acima do teto retido sem explicação. Dados em jogo:
valor recebido, valor já movimentado e mensagem recebida.

| Item | Leitura neste repo | Prevenção e detecção com evidência |
|---|---|---|
| A57 catálogo autoritativo | OWASP Top 10 e API Security lidos contra src/limite_madrugada.py | entrada validada no núcleo, teste em tests/test_core.py, SAST e varredura de segredos no CI |
| A58 ASVS por risco | nível proporcional ao dado tratado, sem login nem pagamento | validação, CSP e cabeçalhos conferidos no gate; achado mapeado para CWE no registro |
| A59 LLM, agente e MCP | conteúdo externo é entrada não confiável neste produto | nenhuma instrução vinda de dado colado é executada; recusa registrada sem segredo |
| A60 KEV e inventário | dependências inventariadas em lockfile e SBOM | Dependabot, auditoria de dependências e SBOM no CI; match exige correção na mesma passada |
| A61 SLSA e proveniência | release com atestação quando houver corte público | workflow de release com SBOM; sem corte, fica registrado como não aplicável por ausência de release |
| A62 superfícies | superfície real declarada no desenho do produto | trilha própria só onde a superfície existe; ausência nomeada, nunca por improbabilidade |
| A63 humano | golpe social é parte da dor que o produto treina ou expõe | orientação de conferência por canal conhecido dentro da própria interface |
| A64 detecção e resposta | plano em INCIDENT-RESPONSE.md e drill de rollback | exercício datado no repositório, log sem dado pessoal, MTTR registrado quando houver incidente |

Matriz de testes A65: unidade e componente em tests/test_core.py, integração
ponta a ponta do fluxo principal, contrato de entrada e saída do núcleo,
E2E e UI nos três tamanhos, acessibilidade com axe, regressão visual com
baseline, performance com orçamento medido, SAST, DAST, SCA, segredos,
fuzz e mutação dirigida. Camada sem superfície neste produto entra como
não aplicável nomeada na matriz, com o motivo escrito, e camada com
superfície sem teste reprova na auditoria recorrente.
