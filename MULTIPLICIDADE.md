# CC29 · Quantas comparações mudam a leitura?

**Resultado de 17/12/2026.** A associação entre o grupo de 8 nt e a previsão de duas alças permanece abaixo do limiar de 5% após ajustar as três comparações da Figura 3a contra o mesmo controle. A conclusão depende de como definimos o conjunto de comparações e de quantas linhagens representam observações independentes.

## Qual conjunto conseguimos avaliar?

O [anúncio da Anthropic](https://www.anthropic.com/conjectures) descreve dezenas de milhares de ideias candidatas e uma seleção de centenas. A [ficha 29](https://conjectures.claude.com/genome-gazing/29) permite identificar quatro grupos na Figura 3a. Nessas duas fontes não encontramos o registro de todos os contrastes considerados até a escolha da figura. Uma ideia pode levar a vários testes ou a nenhum teste formal. Não usamos o tamanho do catálogo como multiplicador.

Escolhemos retrospectivamente uma família local. Para cada comprimento diferente de 5 nt, comparamos a frequência de duas alças previstas com a dos mesmos 15 controles de 5 nt. Usamos Fisher unilateral para enriquecimento, como na primeira auditoria. Os três contrastes compartilham controles. Holm e Bonferroni admitem dependência entre testes quando os valores-p individuais são válidos. A dependência entre linhagens dentro de um teste continua sendo um problema separado.

| Grupo | Duas alças | p bruto | Holm | Bonferroni |
|---|---:|---:|---:|---:|
| 8 nt | 4/4 | 0,000258 | 0,000774 | 0,000774 |
| 9 nt | 4/4 | 0,000258 | 0,000774 | 0,000774 |
| 15 nt | 1/1 | 0,062500 | 0,062500 | 0,187500 |

Os primeiros dois valores são idênticos porque as contagens são iguais. O resultado de 15 nt tem uma única linhagem. Não alcançar o limiar nesse grupo não demonstra ausência de associação. Comparar cada grupo com o controle tampouco testa se 8 e 9 nt diferem entre si.

## Onde o resultado muda?

Bonferroni multiplica p pelo número total M de comparações, incluindo a de interesse, com teto de 1. Para p ajustado ≤ 0,05, o maior M é a parte inteira de 0,05/p. Usamos frações exatas. Holm ordena os valores-p e aplica multiplicadores decrescentes com máximo acumulado. Para famílias hipotéticas maiores faltam os demais valores-p para calcular Holm.

| Unidades independentes no grupo de 8 nt | Controles | p bruto | Maior M por Bonferroni | p ajustado com M + 1 |
|---:|---:|---:|---:|---:|
| 4 | 15 | 1/3876 | 193 | 0,050052 |
| 3 | 15 | 1/816 | 40 | 0,050245 |
| 2 | 15 | 1/136 | 6 | 0,051471 |
| 1 | 15 | 1/16 | 0 | 0,062500 |

Na primeira linha, 193/3876 ≈ 0,04979. O limite de 193 é condicional à tabela e ao método. Não estima o número real de testes realizados. A linha de três unidades representa um agrupamento hipotético de 8 nt. A coincidência com a conta do subconjunto descrito na [auditoria de origem](PROVENIENCIA.md) é aritmética.

**Decisão.** Manter a associação como achado exploratório da amostra selecionada. Antes de propor um ajuste global, obter o registro dos contrastes avaliados, critérios de seleção e resultados descartados. Para uma replicação agregada, fixar de antemão o contraste primário de 8 contra 5 nt, a unidade independente e os critérios de inclusão. Verificar sobreposição com a amostra original antes de combinar evidências. A auditoria não determina como o RNA é traduzido.

## Reprodução

Execute `python3 multiplicidade.py` e `python3 -m unittest -v`. [Contrastes locais](contrastes.csv) usa [fonte.csv](fonte.csv). A [grade de sensibilidade](multiplicidade.csv) reusa as 60 configurações hipotéticas da etapa 0.2. B3 a B1000 são ajustes de Bonferroni para os tamanhos indicados. p_seguinte é o primeiro valor acima de 0,05. Os testes verificam Holm por enumeração das interseções e as fronteiras por contagem combinatória.

Referência metodológica · [R stats, p.adjust e bibliografia de Holm (1979)](https://stat.ethz.ch/R-manual/R-devel/library/stats/help/p.adjust.html).
