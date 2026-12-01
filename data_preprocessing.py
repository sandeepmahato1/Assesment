import requests
import matplotlib.pyplot as plt

# Simulated API response (replace with requests.get(API_URL).json() if using a live mock endpoint)
api_response = [
    {"student": "Aarav", "score": 84},
    {"student": "Priya", "score": 91},
    {"student": "Rohan", "score": 76},
    {"student": "Sneha", "score": 88},
    {"student": "Vikram", "score": 79}
]

names = [item["student"] for item in api_response]
scores = [item["score"] for item in api_response]
avg_score = sum(scores) / len(scores)

print(f"Average Test Score: {avg_score:.2f}")

# Create bar chart
plt.figure(figsize=(8, 5))
bars = plt.bar(names, scores, color="#2b5c8f")
plt.axhline(avg_score, color="red", linestyle="--", label=f"Average ({avg_score:.2f})")
plt.title("Student Test Scores")
plt.xlabel("Student")
plt.ylabel("Score")
plt.ylim(0, 100)
plt.legend()
plt.tight_layout()
plt.savefig("student_scores_chart.png")
plt.show()