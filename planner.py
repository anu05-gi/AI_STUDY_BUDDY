def extract_topics(lines):
    topics = []
    seen = set()

    for line in lines:
        line = line.strip()

        if line.lower().startswith("module"):
            if line not in seen:
                topics.append(line)
                seen.add(line)

    return topics


def generate_plan(topics, days):
    plan = {f"Day {i}": [] for i in range(1, days + 1)}

    for i, topic in enumerate(topics):
        day = (i % days) + 1
        plan[f"Day {day}"].append(topic)

    return plan
