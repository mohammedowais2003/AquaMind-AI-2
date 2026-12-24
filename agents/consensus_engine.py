
from agents.rain_agent import RainAgent
from agents.citizen_agent import CitizenReportAgent


class ConsensusEngine:

    def __init__(self):
        self.rain_agent = RainAgent()
        self.citizen_agent = CitizenReportAgent()

    def analyze(self, rainfall, reports):

        # Get evidence from both agents
        rain_result = self.rain_agent.calculate_risk(rainfall)
        citizen_result = self.citizen_agent.calculate_risk(reports)

        rain_risk = rain_result["risk_score"]
        citizen_risk = citizen_result["risk_score"]

        # Calculate disagreement between agents
        disagreement = abs(rain_risk - citizen_risk)

        # Evidence-based consensus
        consensus_score = (rain_risk + citizen_risk) / 2

        if consensus_score < 30:
            level = "LOW"
        elif consensus_score < 60:
            level = "MEDIUM"
        elif consensus_score < 85:
            level = "HIGH"
        else:
            level = "CRITICAL"

        # Verification logic
        if disagreement >= 25:
            verification = "VERIFICATION REQUIRED"
        else:
            verification = "EVIDENCE CONSISTENT"

        return {
            "rainfall_agent_score": rain_risk,
            "citizen_agent_score": citizen_risk,
            "disagreement": disagreement,
            "consensus_score": round(consensus_score, 2),
            "final_risk_level": level,
            "verification_status": verification
        }


if __name__ == "__main__":

    engine = ConsensusEngine()

    result = engine.analyze(
        rainfall=75,
        reports=20
    )

    print("\n===== AQUAMIND AI CONSENSUS =====")

    for key, value in result.items():
        print(f"{key}: {value}")
