# CC29 · Origem das contagens e análise bayesiana

Revisão de 17/12/2026 · [Ficha 29 da Anthropic](https://conjectures.claude.com/genome-gazing/29), resumo, Figura 3a e itens Inputs e Method associados. Extração manual das contagens agregadas em [fonte.csv](fonte.csv). A checagem confirma a consistência interna da ficha. Falta uma amostra independente.

## O que foi contado

| Unidade | Registro da fonte | Implicação |
|---|---|---|
| Linhagens | 15 de 5 nt, 4 de 8 nt, 4 de 9 nt e 1 de 15 nt | 24 ao todo. O contraste principal usa 19. As outras cinco ficam fora por definição do contraste. |
| Segmentos montados (contigs) | Em 8 de 47, a identificação do gene ou de sua ligação foi manual. O texto menciona três linhagens com inserções de pelo menos 8 nt nesse conjunto. | 8/47 não é taxa de erro. A repartição das três linhagens entre 8, 9 e 15 nt não está especificada nesse trecho. |
| Genes candidatos | 24 usados no ajuste do método | A coincidência numérica com as 24 linhagens não estabelece identidade entre conjuntos nem separação entre ajuste e avaliação. |
| Outros pares esperados | 1 de 6 encontrado | Desfecho diferente. Os cinco restantes não podem ser lançados como negativos de 8 nt. |

A ficha não permitiu reconstruir um fluxo completo de elegíveis e exclusões por grupo ou quantificar a independência entre linhagens. O relato de uma árvore não fornece por si só tamanhos amostrais efetivos. Os exemplos de seis e dezesseis adições da versão 0.2 continuam hipotéticos.

## Dois valores-p para duas perguntas

A fonte relata p = 0,001 para um subconjunto com primeira alça semelhante. O método descreve três linhagens de inserções longas contra quinze controles. Pela separação da Figura 3a, Fisher unilateral para 3/3 e 0/15 dá 1/816 = 0,00122549, compatível com o arredondamento publicado. A correspondência não confirma o teste exato usado pelos autores. A composição por comprimento dessas três linhagens não foi inferida.

Na pergunta específica de 8 nt, 4/4 contra 0/15 dá 1/3876 = 0,000258. O mesmo grupo de controle participa dos dois contrastes. Não combinar como estudos independentes.

## Quanto a conclusão depende das premissas?

O desfecho é a previsão de duas alças. M0 usa uma proporção comum. M1 permite duas proporções independentes. Cada proporção recebe uma distribuição inicial Beta(r,r), centrada em 1/2, mais concentrada conforme r cresce. Ambos os modelos supõem unidades independentes dentro do cenário. A seleção original não é corrigida por essas distribuições.

| r | BF10 para 4/4 e 0/15 | Diferença média sob M1, em pontos percentuais |
|---:|---:|---:|
| 1 | 969,00 | 77,45 |
| 2 | 209,00 | 64,47 |
| 5 | 28,64 | 44,29 |
| 10 | 8,34 | 29,76 |

BF10 divide a probabilidade dos dados sob M1 pela probabilidade sob M0, integrando as proporções. As quatro escolhas favorecem taxas distintas na tabela selecionada, mas o peso dessa evidência varia mais de cem vezes. Nenhum modelo descreve diretamente a tradução de um códon.

Com r=1 e as seis adições hipotéticas da versão 0.2, BF10 cai para 3,45. Com as dezesseis que igualam as taxas, cai para 0,43 e passa a favorecer M0. O resultado depende de quais observações entram na tabela. A prioridade documental é obter a discriminação agregada das intervenções manuais e exclusões por grupo antes de interpretar os números como estimativa populacional.

## Reprodução e verificações

Para x positivos em n, use L(n,x) = B(r+x,r+n−x)/B(r,r), onde B é a função beta. O fator de Bayes é L(n,x)L(m,y)/L(n+m,x+y). Os coeficientes binomiais comuns se cancelam. O código usa frações exatas até a exportação.

Execute `python3 bayes.py` e `python3 -m unittest -v`. O arquivo [bayes.csv](bayes.csv) cruza 60 configurações de independência, duas de adição e uma de reclassificação com quatro escolhas de r. As 252 linhas são reanálises da mesma tabela. P_maior_M1 é a probabilidade de a taxa de 8 nt exceder a de 5 nt **condicionada a M1**. diferenca_media_M1 está em proporção. Nenhuma dessas colunas dá a probabilidade de a conjectura biológica ser verdadeira.

A suíte verifica BF10 por probabilidades preditivas sequenciais e P_maior_M1 por contagem de estatísticas de ordem. Também confere a inversão dos grupos e o contraste de três contra quinze.
