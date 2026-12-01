import matplotlib.pyplot as plt
import requests

NPOINT_API_URL = "https://api.npoint.io/de6e03f819a9b60015f2"
OUTPUT_FILENAME = "bar_chart.png"


def get_scores():
    resp = requests.get(NPOINT_API_URL, timeout=10)
    resp.raise_for_status()
    data = resp.json()
    return data["students"]


def plot_bar(students):
    names = [s["name"] for s in students]
    scores = [s["score"] for s in students]

    average_score = sum(scores) / len(scores)
    print(f"Total Students: {len(students)}")
    print(f"Average Score:  {average_score:.2f}")

    plt.figure(figsize=(8, 5))
    bars = plt.bar(names, scores, color="#4C72B0", edgecolor="black", alpha=0.85)

    plt.axhline(
        average_score,
        color="#C44E52",
        linestyle="--",
        linewidth=1.8,
        label=f"Average ({average_score:.2f})",
    )

    for b in bars:
        height = b.get_height()
        plt.text(
            b.get_x() + b.get_width() / 2,
            height + 1.2,
            f"{height}",
            ha="center",
            va="bottom",
            fontsize=10,
        )

    plt.title("Student Test Scores", fontsize=14, fontweight="bold")
    plt.xlabel("Students", fontsize=11)
    plt.ylabel("Score", fontsize=11)
    plt.ylim(0, 105)
    plt.legend()
    plt.tight_layout()

    plt.savefig(OUTPUT_FILENAME, dpi=300)
    print(f"Chart created at {OUTPUT_FILENAME}")
    plt.show()


if __name__ == "__main__":
    student_info = get_scores()
    plot_bar(student_info)
