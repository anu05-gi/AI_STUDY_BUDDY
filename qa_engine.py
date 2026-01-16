def answer_question(question, lines):
    question = question.lower()
    for line in lines:
        if question in line:
            return line
    return "Answer not found in uploaded syllabus."
