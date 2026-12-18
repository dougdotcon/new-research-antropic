# CC29 · Mapa de pesquisa e decisão

**Revisão 0.4** · [Etapa 5](MULTIPLICIDADE.md). Ajustes locais concluídos. A correção global depende do histórico de busca. A etapa 7 exige dados independentes.

**Revisão 0.3** · [Proveniência e análise bayesiana](PROVENIENCIA.md). A etapa 4 foi concluída até o limite da ficha pública e a etapa 6 foi executada condicionalmente. A tabela abaixo preserva as decisões da versão 0.2.

O objetivo imediato é distinguir o que se mantém sob seleção e dependência do que exige evidência adicional. A unidade de análise é a contagem agregada da [Figura 3a](https://conjectures.claude.com/genome-gazing/29). A fonte descreve uma hipótese molecular mais ampla que a comparação de 8 e 5 nt aqui estudada.

## Prioridades e ramificações

A ordem favorece perguntas que alteram a interpretação, admitem conferência independente e usam dados disponíveis. São avaliações qualitativas de utilidade, sem estimar probabilidade de sucesso.

| Trajetória | Decisão e condição para avançar |
|---|---|
| 1. Reprodução aritmética | Concluída. Se a tabela publicada mudar, preservar a versão atual e repetir com a nova extração. |
| 2. Classificação | Concluída a varredura de rótulos da tabela fixa. Se surgirem estimativas independentes de erro, ponderar os cenários. |
| 3. Seleção e dependência | Prioridade atual. Quantificar os limites de robustez em ambos os grupos. Resultados abaixo. |
| 4. Proveniência | Próxima prioridade. Registrar totais elegíveis, excluídos e motivos por grupo, além do número de grupos independentes documentados. Sem esses totais, manter limites hipotéticos. |
| 5. Multiplicidade | Se o universo de comparações for conhecido, distinguir hipóteses planejadas de contrastes escolhidos após inspeção. Sem histórico de busca, não atribuir um p corrigido global. |
| 6. Estimativa bayesiana | Comparar distribuições da diferença de proporções sob diferentes premissas sobre dependência e seleção. Adiar inferência populacional enquanto essas premissas não tiverem base externa. |
| 7. Generalização | Se houver uma tabela agregada independente, fixar o contraste antes de consultá-la e relatar cada fonte separadamente. Com sobreposição desconhecida, evitar combinação. |
| 8. Hipóteses concorrentes | Distinguir associação de previsões, processamento de RNA e tradução. O desfecho agregado não discrimina os mecanismos. Reservar a conclusão funcional para evidência independente. |
| 9. Revisão externa e comunicação | Disponibilizar código e limites agora. Se uma equipe externa reproduzir a análise, documentar divergências e versões. Separar eventual proposta de financiamento do julgamento científico. |

## Resultado escolhido · Quanto viés mudaria a leitura?

A auditoria anterior dizia o que acontece se mudarmos os rótulos de observações presentes. Aqui perguntamos o que acontece se houver observações ausentes ou se a própria seleção favorecer o contraste. Avaliamos cada modelo separadamente para 60 combinações de unidades independentes. As unidades agrupadas são hipotéticas. Não há estimativa de parentesco, exclusões ou viés real.

### A. Adição de observações omitidas

Partimos de n/n contra 0/m. Acrescentamos x negativos ao primeiro grupo e y positivos ao segundo. Para cada total crescente, percorremos todas as divisões entre x e y. O teste de Fisher unilateral é recalculado com as novas margens. Acrescentar observações na direção contrária ao contraste original permite estudar o pior caso. Os mínimos valem para esse modelo e não para mudanças de rótulo ou exclusões das linhas existentes.

| Unidades n e m | Menor total para p ≥ 0,05 | Um exemplo (x,y) | p nesse exemplo | Menor total para diferença ≤ 0 |
|---|---:|---:|---:|---:|
| 4 e 15 | 6 | 2, 4 | 0,05929 | 16 |
| 3 e 8 | 2 | 1, 1 | 0,05175 | 10 |
| 2 e 15 | 2 | 1, 1 | 0,05057 | 11 |
| 2 e 5 | 1 | 0, 1 | 0,10714 | 7 |
| 1 e 15 | 0 | 0, 0 | 0,06250 | 8 |

No primeiro exemplo, 4/6 contra 4/19 ainda representa 45,6 pontos percentuais de diferença. A direção só deixa de ser positiva quando n/(n+x) ≤ y/(m+y), ou seja, xy ≥ nm. Com 15 adições o produto máximo é 56, inferior a 60. Com 16, x=6 e y=10 levam a 4/10 contra 10/25, ambos 40%. A perda do limiar estatístico ocorre bem antes da igualdade.

### B. Seleção diferencial com margens fixas

Em outro cenário, mantemos as margens fixas. Sob uma referência sem associação antes da seleção, damos peso relativo g elevado a k a cada alocação com k positivos no primeiro grupo. g ≥ 1 favorece o contraste observado. É um parâmetro de sensibilidade, não uma probabilidade de inclusão. Se j positivos estiverem no segundo grupo, há C(n,j) C(m,j) alocações. A probabilidade condicional da separação observada é

$$
P_g = \left[\sum_{j=0}^{\min(n,m)} {n \choose j}{m \choose j}g^{-j}\right]^{-1}.
$$

Com g=1 recuperamos Fisher unilateral. Com 4 e 15 unidades, o limite para atingir 0,05 é g ≈ 8,501. Com 2 e 15 cai para 3,269. Com 2 e 5 cai para 1,035. Quando o valor inicial já alcança 0,05, o arquivo registra 1. A tabela sozinha não identifica esse fator nem separa seleção de associação subjacente.

## Reprodução e leitura do CSV

Execute `python3 robustez.py` e `python3 -m unittest -v`. O [CSV](robustez.csv) contém n8 e n5, probabilidades p1, p2, p5 e p10 para os quatro valores de g, fator_limite obtido por bisseção, totais mínimos k_p e k_sinal e as respectivas testemunhas x e y. p_final corresponde à primeira testemunha de k_p. Os testes conferem a enumeração ponderada, o limite de 5%, as adições mínimas por outra contagem combinatória e o limite algébrico do sinal.

Todos os limites são retrospectivos. Os 60 cenários reutilizam uma única tabela. Os resultados não medem a probabilidade de a conjectura molecular ser verdadeira.
