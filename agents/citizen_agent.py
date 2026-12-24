
class CitizenReportAgent:

    def __init__(self):
        self.name = "Citizen Intelligence Agent"

    def calculate_risk(self, reports):

        if reports < 5:
            risk = 10
            level = "LOW"

        elif reports < 15:
            risk = 35
            level = "MEDIUM"

        elif reports < 30:
            risk = 70
            level = "HIGH"

        else:
            risk = 95
            level = "CRITICAL"

        return {
            "agent": self.name,
            "citizen_reports": reports,
            "risk_score": risk,
            "risk_level": level
        }


if __name__ == "__main__":

    agent = CitizenReportAgent()

    result = agent.calculate_risk(20)

    print(result)
