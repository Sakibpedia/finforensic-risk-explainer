from finforensic_risk_explainer.explainer import analyze

def test_zero_features_score_zero():
    assert analyze([{}])["items"][0]["score"] == 0.0

def test_reasons_present():
    item = analyze([{"amount": 1}])["items"][0]
    assert any("amount" in r for r in item["reasons"])
