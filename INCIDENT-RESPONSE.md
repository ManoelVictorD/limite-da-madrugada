# Resposta a incidente: Limite da Madrugada

Incidente aqui é treino errado no ar, página fora ou dado de pessoa
exposto em relato. Não há servidor nem conta: o jogo roda no
navegador e nenhum dado sai do aparelho.

## Severidade e primeira ação

Regra do teto publicada errada ou falso aviso aprovado pelo jogo é
urgente: republicar o commit anterior da página na hora e corrigir
depois com teste. Página fora do ar é importante: conferir o Pages
e o monitoramento horário antes de mexer em código. Relato com dado
pessoal é contido apagando o relato público e seguindo pelo canal
privado de segurança.

## Diagnóstico e comunicação

O diagnóstico reproduz o caso em teste com mensagem anonimizada e
confere núcleo Python e script da página concordando no liberado e
no retido. A comunicação registra o que estava errado, desde quando
e qual versão corrigiu, sem expor quem relatou. MTTR é anotado no
registro do episódio quando houver incidente real.

## Depois do incidente

Caso vira teste permanente, validade da fonte é renovada e o
runbook em docs/RUNBOOK.md ganha o passo que faltou. Tabletop
trimestral revisa este plano com um falso aviso novo desenhado na
hora.
