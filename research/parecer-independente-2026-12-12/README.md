# Parecer independente sobre a arquitetura do SWH

- [ZIP original](SWH-decisao-e-avaliador.zip): decisão e avaliador offline. SHA-256: `0b4503259c7d85fb1945f8cbf739e1f2dec15ba9c6ff90d9fbf3746413d3de2d`.
- [Parecer](LEIA-ME.md) e [avaliador](avaliar.py): cópias para leitura e revisão no GitHub.
- [Medições](medicoes.json): resultados agregados com fontes, recortes, intervalos e limitações. Não são dados sintéticos de benchmark. Os testes sem inferência aparecem marcados separadamente.

As análises comparam políticas em cenários distintos: seleção de harness na entrada, nova tentativa após falha e cascata dentro da sessão. Não juntar os resultados em uma média. Em qualidade, `pp` significa pontos percentuais; em custo, `pct` é a variação percentual relativa ao controle indicado. Custos negativos são economia. As cifras estimadas de inferência não equivalem a custo integral.

As fontes públicas estão referenciadas, sem republicação dos conjuntos de terceiros. Os exports locais intermediários por tarefa e logs brutos não estavam disponíveis para esta entrega. `medicoes.json` não é entrada do avaliador: para rodá-lo são necessárias linhas reais por tarefa e braço no formato descrito no parecer. Nenhuma configuração do SWH foi alterada.
