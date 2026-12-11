"""Scoped original artifact-loader probe; no encoder or task-quality claim."""
import hashlib
import json
from pathlib import Path

import numpy as np
from uncommon_route.signals.embedding import EmbeddingSignal
from uncommon_route.decision.calibration import load_calibrator

root = Path("uncommon_route/data/v2_splits")
expected = {
    "seed_embeddings.npy": "a751c6a27e4b79dae2b4681629051fa6dbaee635",
    "seed_labels.json": "be1795431f8d545ad266c60e382a876ecdc373df",
    "embedding_classifier.pkl": "6874b845e9302bb8c767c2001f4392aba77b3e72",
    "meta_scaler.pkl": "e563106b8d336854905c9368d9326c5f59c24ce4",
    "calibration_params.json": "d28956ee4696ef271218d91805ab2a6bad03ddf5",
}
for name, sha in expected.items():
    data = (root / name).read_bytes()
    assert hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest() == sha, name
    print(name, len(data), hashlib.sha256(data).hexdigest(), flush=True)
# Pickle loading is deliberately confined to the network-isolated container.
# Encoder is disabled explicitly: this is artifact closure, not full inference.
sig = EmbeddingSignal(index_path=root / "seed_embeddings.npy",
                      labels_path=root / "seed_labels.json", model_name=None)
assert sig._classifier is not None, "classifier silently degraded"
assert sig._meta_scaler is not None, "scaler silently degraded"
assert sig._embeddings is not None and sig._labels is not None
assert len(sig._embeddings) == len(sig._labels) > 0
assert np.isfinite(sig._embeddings).all()
cal = load_calibrator(root / "calibration_params.json")
assert np.isfinite(cal.temperature) and cal.temperature > 0
vec = sig._embeddings[0]
meta = sig._extract_meta_features([{"role": "user", "content": "Synthetic audit fixture"}], "Synthetic audit fixture")
dim = int(sig._classifier.n_features_in_)
assert dim in (len(vec) + len(meta), 2 * len(vec) + len(meta)), dim
state = vec if dim == 2 * len(vec) + len(meta) else None
vote = sig._predict_classifier(vec, meta, state_vec=state)
assert np.isfinite(vote.confidence) and 0 <= vote.confidence <= 1
print(json.dumps({"scope":"artifact-loader-and-classifier-only","vectors":list(sig._embeddings.shape),"features":dim,"vote":vote.tier_id,"confidence":vote.confidence,"temperature":cal.temperature}))
