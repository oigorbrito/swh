# Exact paired bootstrap bounds

Owner accepts local, remote and hybrid routers on equal terms; no authorization for paid inference. Quality margin and weights unchanged.

For n paired binary outcomes with w router-only solves and l baseline-only solves, the empirical bootstrap distribution of a single difference is {-1:l/n,0:1-(w+l)/n,+1:w/n}. Convolve n times and take inverse CDF at .025 and .975. Exact distribution up to floating-point rounding; not an exact population confidence procedure. Enumerate feasible both-solved counts from max(0,r+b-n) through min(r,b). This does not presume that feasible overlaps are equally probable.

TwinRouterBench pinned 1f9c3aac01d82d27d81ef1f2ff3d04f279348ecb leaderboard/data/leaderboard.json, locked 100:
- UR trained 75 vs 74: 26 feasible tables, 3 PASS; maximum discordant pairs for PASS 5; extreme intervals [0,3] and [-13,15] pp.
- UR rules 73 vs 74: 27 tables, 1 PASS; max discordance 1; extreme intervals [-3,0] and [-15,13]. CPA is substantially worse than fixed.
- SR-KNN 75 vs 74: same bounds as UR trained; reference embedding method not a verified deployable policy.
- Jiuwen 79 vs 74: 22 tables, 8 PASS; max discordance 19; extreme intervals [1,10] and [-8,18]. Additional rejected-call cost and unreleased submission code remain constraints.
These are identification bounds, not probabilities or independent observations. No new quality PASS for aggregate-only arms.

Jev pinned f2932199e1ef1d9f089b51d39430c87be0f560b5 bench/results/test_argon_flash_per_task.csv blob 70f2a72f0007d2a4e708aa3d7eb2c0aa4bd9d4d1: mini-swe-agent 55/74 $58.32024806 vs 49/74 $67.28386890; 9 wins, 3 losses, paired delta +8.1081 pp, exact bootstrap percentile interval [0,17.5676]; CPA savings 22.7779%. Other harnesses: pi 44 vs39, 20.2932% CPA saving, sampled CI [-4.0541,17.5676]; dsh 52 vs49, 12.0176% savings, sampled CI [-5.4054,13.5135]; t2 25 vs20, 45.4682% CPA increase, degraded baseline. Codex OpenAI separate 20 pairs 17 vs17, 6.5221% saving, sampled CI [-15,15]. Pi author interval lower endpoint -2.7027 differs from independent seeded resampling; do not claim robust PASS. Jev remote typesafe/jev-1.13, tau .5, Argon high and Flash low; local weights not equivalent. Published proxy accounting, no new inference. Multiple explored configurations and one repeat constrain inference; no universal winner.

Decision: Jev mini-swe-agent is a conditional quality-qualified reference, not cross-router winner. UR needs only discordant-pair count or overlap, plus artifact identity and full cost coverage. Switchyard repeated-task outcomes require clustered analysis. vLLM lacks matched agent economics. ACRouter affected API remains suspended. No changes to SCORING.
