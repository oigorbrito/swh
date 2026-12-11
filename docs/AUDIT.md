# Candidate audit execution

The source inventory workflow fetches fixed public commits without checking out or executing upstream code. It measures physical lines and blob sizes, separates identifiable test paths, lists dependency manifests and extracts Python import roots as preliminary evidence only. Reports are retained as CI artifacts for 30 days. No credentials for model providers or inference are used.

Independent upstream tests, resolved dependency graphs, code-only LOC, complexity and simulated execution are separate pending gates. Before executing upstream code, inspect original installation/test commands and use an isolated environment with no secrets and network blocked during tests. Do not treat missing dependency resolution or a successful source inventory as passing runtime tests.

Work in substantive blocks; record nonblocking gaps and continue. Request human intervention only for indispensable decisions, expenses or merges.
