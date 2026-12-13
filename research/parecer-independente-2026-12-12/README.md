# Parecer independente sobre a arquitetura do SWH

- [ZIP original](SWH-decisao-e-avaliador.zip): decisão e avaliador offline. SHA-256: `0b4503259c7d85fb1945f8cbf739e1f2dec15ba9c6ff90d9fbf3746413d3de2d`.
- [Parecer](LEIA-ME.md) e [avaliador](avaliar.py): cópias para leitura e revisão no GitHub.
- [Medições](medicoes.json): resultados agregados com fontes, recortes, intervalos e limitações. Não são dados sintéticos de benchmark. Os testes sem inferência aparecem marcados separadamente.

As análises comparam políticas em cenários distintos: seleção de harness na entrada, nova tentativa após falha e cascata dentro da sessão. Não juntar os resultados em uma média. Em qualidade, `pp` significa pontos percentuais; em custo, `pct` é a variação percentual relativa ao controle indicado. Custos negativos são economia. As cifras estimadas de inferência não equivalem a custo integral.

As fontes públicas estão referenciadas, sem republicação dos conjuntos de terceiros. Os exports locais intermediários por tarefa e logs brutos não estavam disponíveis para esta entrega. `medicoes.json` não é entrada do avaliador: para rodá-lo são necessárias linhas reais por tarefa e braço no formato descrito no parecer. Nenhuma configuração do SWH foi alterada.

## Escopo atual: arquitetura com Switchyard

O candidato do SWH é **Pi (harness) → NVIDIA Switchyard (Stage Router) → modelo econômico como primeira opção, modelo forte quando a política de escalada justificar**. É uma escolha de arquitetura para avaliação, não uma vitória estatística nem a configuração padrão já aprovada.

- [Medições de cascata adaptativa](medicoes-cascata-adaptativa-2026-12-13.json): controles de esforço, troca aleatória com gasto equivalente e sinais de execução.
- O [Stage no DeepSWE](https://docs.nvidia.com/nemo/switchyard/evaluate-and-tune/benchmarks) foi avaliado no **Codex**, não no Pi. A integração com Pi não comprova equivalência econômica.
- A pesquisa de **Pi original sem Switchyard**, incluindo configuração e as suítes upstream, continua exclusivamente no [FineCode](https://github.com/oigorbrito/FineCode/blob/71ce87ce7a558275cdc5a3257eaa3d46eb878438/research/pi-native-routing/README.md). Não duplicar esse trabalho neste repositório.
- Para mudar o padrão, comparar tarefas pareadas com os mesmos modelos, provedor, ferramentas e verificador. Exigir não inferioridade de qualidade na margem de 3 pp e redução confirmada do custo total por solução verificada.
