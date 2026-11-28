"""Desktop GUI launcher for Risk Score Explainer."""

from finforensic_core.gui import launch
from finforensic_risk_explainer.explainer import analyze

if __name__ == "__main__":
    launch("Risk Score Explainer", analyze, db_path="finforensic-risk-explainer-cases.db")
