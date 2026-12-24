
class RainAgent:

    def __init__(self):
        self.name = "Rainfall Intelligence Agent"

    def calculate_risk(self, rainfall):

        if rainfall < 20:
            risk = 10
            level = "LOW"

        elif rainfall < 50:
            risk = 35
            level = "MEDIUM"

        elif rainfall < 100:
            risk = 70
            level = "HIGH"

        else:
            risk = 95
            level = "CRITICAL"

        return {
            "agent": self.name,
            "rainfall": rainfall,
            "risk_score": risk,
            "risk_level": level
        }


if __name__ == "__main__":

    agent = RainAgent()

    result = agent.calculate_risk(75)

    print(result)
