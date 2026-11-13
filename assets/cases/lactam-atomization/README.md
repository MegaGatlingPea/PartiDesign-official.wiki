# Lactam atomization comparison

Recorded on 2026-11-13 using runtime source commit 3008d72426e5ac939d9c50de233538710d472ac2, one RTX 4080 SUPER, BF16, 400 sampling steps, batch 5 and seed 20261113. One design invocation submitted both five-sample tasks. Their P9 identity spellings are E and [GLU]; the task budget and bond declarations are shared. The different token layouts consume their own model/RNG operations.

`results/raw/` preserves structures before OpenMM. `results/relaxed/` contains the corresponding refined structures and native tables. `run.sh` reproduces the recorded command sequence with portable input/model paths. Native logs, exit codes, per-file endpoint distances and SHA-256 hashes accompany the CIFs.
