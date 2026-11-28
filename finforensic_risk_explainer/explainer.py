"""Explainable additive risk scoring."""

from __future__ import annotations

WEIGHTS = {"amount": 0.4, "velocity": 0.3, "new_counterparty": 0.3}

def analyze(rows, threshold=0.5):
    explained = []
    for i, row in enumerate(rows):
        contributions = {}
        for feature, weight in WEIGHTS.items():
            value = float(row.get(feature, 0))
            contributions[feature] = round(weight * min(max(value, 0), 1), 4)
        score = round(sum(contributions.values()), 4)
        reasons = [f"{k} contributes {v:.2f}" for k, v in contributions.items() if v > 0]
        explained.append({"index": i, "score": score, "reasons": reasons,
                          "flagged": score >= threshold})
    return {"summary": f"{sum(e['flagged'] for e in explained)} flagged", "items": explained}
