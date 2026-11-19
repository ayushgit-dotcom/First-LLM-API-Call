
def explain_concept(topic):
    """
    Generate a prompt to explain a concept.
    """

    prompt = f"""
    Explain {topic} in simple language.

    Follow this structure:

    1. Definition
    2. How it works
    3. Real-life examples
    4. Important points to remember

    Make the explanation beginner-friendly.
    """

    return prompt


def quiz_me(topic, num_questions):
    """
    Generate a prompt to create a quiz.
    """

    prompt = f"""
    Create a quiz about {topic}.

    Generate exactly {num_questions} questions.

    Requirements:
    1. Use multiple-choice questions.
    2. Provide four options for each question.
    3. Include the correct answer.
    4. Give a short explanation for each answer.
    5. Keep the questions suitable for beginners.
    """

    return prompt
