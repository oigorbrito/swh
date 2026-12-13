# SWH: decisão de arquitetura e critério de reabertura
**12/12/2026 · Parecer independente · Não aplicar mudanças no SWH**

## Decisão
**Adotar harness e modelo fixos dentro de cada tarefa.** Não colocar seleção automática de harness, migração de sessão ou cascata no caminho padrão. Se houver uma segunda tentativa, repetir do zero com a mesma configuração por padrão. Isso não impede trocar a configuração fixa em uma revisão planejada. Não é uma escolha de marca/modelo nem uma afirmação de que fixo vence sempre.

## Evidência decisiva
- **Roteador de harness na entrada:** [FrontierHarness v1.1](https://runta.com/blog/introducing-frontierharness-eval-v1-1/), análise pareada, 30 tarefas de calibração e 32 reservadas, quatro tentativas arquivadas por tarefa e configuração. A economia frente ao controle fixo (6,4%, inferência e execução) caiu a 1,1% frente ao sorteio calculado com os mesmos harnesses e proporções. IC 95% da diferença de custo: −4,9% a +2,6%; diferença de acerto −0,21 ponto percentual. Não demonstrou que selecionar a tarefa certa é melhor que usar a mesma mistura sem seleção.
- **Troca após falha:** [Harness Leaderboard v0.1.16](https://huggingface.co/buckets/harness-hub/harness-leaderboard/tree/results), reanálise de execuções separadas, não migração ao vivo. No DeepSWE a troca de harness partindo da mesma configuração poupou 11,9% por solução, mas o IC de qualidade foi [−6,2; +6,1] pp. No Terminal-Bench, trocar teve 77,9% contra 81,2% do próprio harness alternativo usado fixo e custo por solução 9,6% maior. No DeepSWE a melhor troca de modelo em acerto na calibração perdeu 6,0 pp e usou 9,9% mais tokens por solução no conjunto reservado.
- **Cascata na sessão:** [Switchyard Stage](https://nvidia-nemo.github.io/Switchyard/benchmarks/) é candidato a piloto. No DeepSWE, −23,2% de custo estimado de inferência por solução frente à referência fixa forte. A vantagem pontual de acerto é +0,59 pp, mas faltam os pares por tarefa para comprovar não inferioridade. O resultado não autoriza adoção nem compra.
- **Migração de sessão:** teste offline com Pi 1.9.0 e Codex 0.172.0-alpha.2 leu histórias nativas sintéticas, mas rejeitou os formatos cruzados. O [ACP](https://agentclientprotocol.com/protocol/v1/session-setup#loading-sessions) não certifica portabilidade. Medir expor/reconstruir contexto separadamente se houver adaptador.

## Só reabrir se houver evidência nova que possa mudar a decisão
1. Antes de ver os resultados, congelar tarefas, repositórios/agrupamentos, verificador, configurações e limites. Separar calibração de validação. Fixar provedores, versão e esforço **por modelo**, catálogo de ferramentas, concorrência e regras de repetição. No teste de roteador de harness mexer só no harness; no teste de cascata usar o mesmo harness em todos os braços.
2. Usar fixos fortes e econômicos pertinentes, não só o fixo caro. Para seleção de harness, rodar os harnesses que o candidato realmente usa também como fixos. Medir o sorteio de mesmas proporções como controle de atribuição ou calcular a expectativa sem chamá-la de execução. Escolher as referências exigidas antes do teste em cada cenário. Não comparar dinheiro entre trabalhos diferentes.
3. Contabilizar cada envio físico, classificador, tentativa falha, reconstrução de contexto e ambiente de execução no braço que os gerou. Somar gastos de sucessos e falhas; dividir pelo número de soluções verificadas. Um custo ausente bloqueia a decisão econômica. Um HTTP 200 não substitui o verificador.
4. Exigir limite inferior de qualidade **≥ −3 pontos percentuais** e limite superior da razão de custos **< 1** contra as referências pré-registradas aplicáveis. Não ajustar pesos, braços, tamanho de amostra ou margem após ver o resultado. Piloto curto é triagem, não validação para adoção. Sem autorização implícita de gasto.

## Avaliador independente
Python 3.10+; biblioteca padrão; não executa benchmarks nem usa rede. Rodar:
```sh
python avaliar.py --self-test
python avaliar.py resultados.csv --fixos fixo_A fixo_B --candidatos router_harness cascata
```

CSV: `tarefa,braco,resolveu,custo_micro_usd`. Uma linha por tarefa e braço, mesmo conjunto em todos; somar o gasto de toda a política nesta linha, mesmo que a tarefa falhe. Use zero só quando comprovado. Para tarefas repetidas, não faça de várias tentativas uma amostra de tarefas independentes; este avaliador espera uma unidade independente por tarefa e não substitui análise por clusters, desenho sequencial ou randomização. Comparar cenários separadamente se não compartilham as mesmas referências, controles e tarefas.

O script testa cada candidato contra cada fixo informado. A qualidade usa um limite inferior conservador para a diferença: limite inferior das vitórias exclusivas menos limite superior das derrotas exclusivas, ambos por [Clopper–Pearson](https://itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm). O custo usa limite superior aproximado por reamostragem pareada. Divide o erro em testes de qualidade/custo e comparações; não corrige vieses de coleta, dependência entre tarefas nem seleção de hipóteses. Nenhum inscrito passa automaticamente. Resultado com mais de um aprovado exige a regra de desempate pré-definida; o programa não escolhe após ver o placar.

Os dados acima são resultados arquivados da pesquisa; não se confundem com os cenários simulados do `--self-test`.
