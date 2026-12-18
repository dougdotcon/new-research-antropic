# Tamesis · Claude Conjectures 29

**Atualização 0.4** · [Comparações múltiplas](MULTIPLICIDADE.md) · [Holm e Bonferroni](contrastes.csv) · [Sensibilidade](multiplicidade.csv). Execute `python3 multiplicidade.py` e `python3 -m unittest -v`.

**Atualização 0.3** · [Auditoria da fonte e comparação bayesiana](PROVENIENCIA.md) · [Contagens](fonte.csv) · [Resultados](bayes.csv). Execute `python3 bayes.py` e `python3 -m unittest -v`.

**Atualização 0.2** · [Mapa das nove trajetórias e análise de seleção](TRAJETORIAS.md) · [60 cenários](robustez.csv). Para regenerar a análise adicional, execute `python3 robustez.py`.

Auditoria estatística independente e exploratória da [Figura 3a da conjectura 29](https://conjectures.claude.com/genome-gazing/29) da Anthropic. Versão de 17 de dezembro de 2026.

**Pergunta** — Nos casos selecionados pela fonte, a frequência de duas alças previstas difere entre os grupos de 8 e 5 nucleotídeos?

| Grupo | Duas alças previstas | Uma alça prevista |
|---|---:|---:|
| 8 nt | 4 | 0 |
| 5 nt | 0 | 15 |

Sob permutabilidade das linhagens e margens fixas, apenas uma das 3.876 alocações possíveis reúne os quatro positivos no grupo de quatro. O teste exato de Fisher fornece **p = 1/3.876 ≈ 0,000258** tanto na cauda superior quanto na versão bilateral por ordenação de probabilidades.

O resultado descreve uma associação entre previsões na amostra selecionada. As contagens não demonstram a tradução de oito nucleotídeos como um aminoácido. A análise é retrospectiva, sem correção pela busca de candidatos. O teste difere da comparação da fonte restrita a primeiras alças semelhantes.

## O que muda com as premissas

A [tabela completa](cenarios.csv) inclui a tabela publicada e 138 alternativas hipotéticas. São análises de sensibilidade sobre os mesmos dados. Nenhuma delas constitui uma amostra nova.

### Dependência entre linhagens

Substituímos grupos hipotéticos de linhagens relacionadas por uma observação por grupo, mantendo a separação perfeita. A tabela mostra quantos controles independentes seriam necessários para p unilateral estritamente abaixo de 0,05.

| Unidades independentes de 8 nt | Mínimo de unidades de 5 nt |
|---:|---:|
| 4 | 3 |
| 3 | 4 |
| 2 | 5 |
| 1 | Nenhum número até 15 basta |

Com duas unidades de cada lado, p unilateral = 1/6. Com duas de 8 nt e 15 controles, p = 1/136. O arquivo não estima a genealogia real. Uma avaliação da independência exigiria informação sobre parentesco nos dois grupos.

### Incerteza de classificação

Mantendo os tamanhos 4 e 15, examinamos todas as 80 combinações de contagens positivas, incluindo a original. Uma ou duas mudanças individuais ainda deixam p unilateral abaixo de 0,05. Três mudanças podem ultrapassar esse limiar. Por exemplo, 2/4 contra 1/15 produz p ≈ 0,097. A análise não atribui probabilidades aos erros.

## Reprodução local

Python 3.12, somente biblioteca padrão. Execute na raiz do projeto.

```sh
python3 auditoria.py
python3 sensibilidade.py
python3 -m unittest -v
```

- [auditoria.py](auditoria.py) executa os seis cenários originais no Tamesis. Compare com [resultados.txt](resultados.txt). EXACT_MATCH indica concordância aritmética dos cálculos sobre as mesmas contagens.
- [sensibilidade.py](sensibilidade.py) regenera o CSV. As colunas n8 e n5 contam unidades e positivos8 e positivos5 contam as previsões de duas alças. A fração exata corresponde ao teste unilateral.
- [test_auditoria.py](test_auditoria.py) confere os dois testes por enumeração, valores de referência, cobertura e entrada inválida.
- [LEIA-ME.txt](LEIA-ME.txt) preserva as notas da primeira execução. Os quatro módulos do [Tamesis Discovery Engine](https://github.com/dougdotcon/tamesis-research-archive/tree/1ea3b377963e62648e7751f8bba76f1b3fd8cd9c/06_DISCOVERY_ENGINE/src/tamesis_discovery_engine) já estão incluídos. O estado interno PRE_REGISTERED registra a sequência de execução após consulta às contagens.

Esta auditoria usa apenas dados agregados publicados. Não houve análise de sequências brutas, validação experimental ou financiamento da Anthropic para esta execução.
