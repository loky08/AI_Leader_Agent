from agent import ask_question
import matplotlib.pyplot as plt


# Predefined evaluation set (for assignment intent)
SECTIONS = {
    "Financial Performance": [
        "What is the current revenue trend?",
        "What are the key financial highlights?"
    ],
    "Risk Analysis": [
        "What risks were highlighted in the last quarter?",
    ],
    "Strategy Insights": [
        "What is the strategic shift mentioned?",
        "What are the future priorities?"
    ]
}


def generate_report():
    print("\n📊 Generating Leadership Insight Report...\n")

    report = {}

    for section, questions in SECTIONS.items():
        print(f"\n🔹 {section}")
        print("-" * 50)

        section_output = []

        for q in questions:
            print(f"\nQ: {q}")
            ans = ask_question(q)
            print(f"A: {ans}")

            section_output.append({
                "question": q,
                "answer": ans
            })

        report[section] = section_output

    return report

def plot_sample():
    metrics = ["Revenue", "Net Income"]
    values = [42.5, 6.4]  # illustrative (mentioned in README)

    plt.figure()
    plt.bar(metrics, values)

    plt.title("Financial Overview (Sample Visualization)")
    plt.xlabel("Metrics")
    plt.ylabel("Values")

    plt.show()


if __name__ == "__main__":
    print("📊 Analysis Module")

    print("\n1. Generate Full Report (Recommended)")
    print("2. Ask Custom Question")
    print("3. Show Graph")

    choice = input("Choose option: ")

    if choice == "1":
        generate_report()

    elif choice == "2":
        query = input("Enter your question: ")
        answer = ask_question(query)
        print("\n📌 Answer:\n", answer)

    elif choice == "3":
        plot_sample()

    else:
        print("Invalid choice")