def compare_regulatory_challenges():
    traditional_grid_challenges = {
        "Infrastructure Regulation": "Regulations focus on maintaining aging infrastructure and ensuring reliability.",
        "Energy Sources": "Dependence on fossil fuels leads to stringent environmental regulations.",
        "Market Structure": "Monopolistic market structures often require regulatory oversight to ensure fair pricing.",
        "Consumer Protection": "Ensuring affordable and reliable power supply to consumers.",
        "Cybersecurity": "Less emphasis due to limited digital integration."
    }

    smart_grid_challenges = {
        "Infrastructure Regulation": "New regulations required for integrating renewable energy and distributed generation.",
        "Energy Sources": "Regulations to manage intermittent renewable energy sources.",
        "Market Structure": "Introduction of decentralized energy production requires new market regulations.",
        "Consumer Protection": "Privacy concerns due to data collection and real-time monitoring.",
        "Cybersecurity": "Stronger regulations needed to address increased cyber threats and data breaches."
    }

    return traditional_grid_challenges, smart_grid_challenges

traditional, smart = compare_regulatory_challenges()

print("Traditional Grid Regulatory Challenges:")
for key, value in traditional.items():
    print(f"- {key}: {value}")

print("\nSmart Grid Regulatory Challenges:")
for key, value in smart.items():
    print(f"- {key}: {value}")
