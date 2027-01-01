# Operação do Limite da Madrugada

O jogo treina reconhecer o falso aviso de destravar Pix: teto de uso
noturno de R$ 7 mil, pressão de tempo e placar por sinal
reconhecido. A operação cobre a página estática, o núcleo em Python
que espelha a regra e a fonte da resolução do Banco Central.

## Publicar a página do treino

A vitrine sobe pelo Pages com HTML, estilo e script da pasta de
ativos, junto do security.txt. Antes de subir, a suíte em Python
roda com cobertura e o QA visual confere as três larguras; o exemplo
inicial da tela, com a mensagem pedindo código, tem que continuar
sendo reconhecido como falso aviso.

## Saúde e validade da regra

Monitoramento horário abre a página e confere título e
security.txt. A regra do teto tem validade de revisão declarada e a
qualidade do repositório reprova recorte vencido, porque teto que
muda sem a página saber treina a pessoa para o limite errado. O
núcleo em `src/limite_madrugada.py` e o script da página precisam
concordar no valor liberado e no retido.

## Sinal que o jogo não reconhece

Golpe novo muda a frase, não o desenho: urgência, código, taxa e
link fora do aplicativo continuam sendo os sinais. Relato de frase
que passou entra como caso de teste com a mensagem anonimizada,
nunca com dado de conta, e o placar só muda depois do teste provar
o reconhecimento. Valor negativo e valor acima do teto têm resposta
própria e não podem virar número inventado.

## Voltar uma versão

Rollback da página é republicar o commit anterior; placar é da
sessão e não há conta para restaurar. Se a regra do teto foi
publicada errada, a reversão é imediata e a página volta com a
validade da fonte renovada e o teste do exemplo inicial verde,
porque treino errado em madrugada de Pix é dano real.

## Contato e sigilo

Mensagem de golpe recebida de verdade não se cola em issue pública:
relato com dado pessoal vai pelo canal privado de segurança, só com
o desenho da frase. O mantenedor registra sinal novo reconhecido,
fonte conferida e data da revisão do teto, e quem relatou confere
dentro do aplicativo do banco, nunca pelo link da mensagem.
