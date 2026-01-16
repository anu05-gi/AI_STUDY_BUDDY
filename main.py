from extractor import extract_text
from processor import clean_text
from planner import extract_topics, generate_plan
from qa_engine import answer_question

print("🤖 AI Study Buddy (Offline Mode)")

# Read syllabus
text = extract_text()
lines = clean_text(text)

while True:
    print("\n1. Generate Study Plan")
    print("2. Ask Question")
    print("3. Exit")

    choice = input("Choose option: ")

    if choice == "1":
        days = int(input("Enter number of days: "))
        topics = extract_topics(lines)
        plan = generate_plan(topics, days)

        print("\n📅 Study Plan:")
        for day, topic in plan.items():
            print(f"Day {day} →")
            for t in topic:
                print("  -", t)

    elif choice == "2":
        q = input("Enter your question: ")
        print("📘 Answer:", answer_question(q, lines))

    elif choice == "3":
        print("Exiting AI Study Buddy")
        break
