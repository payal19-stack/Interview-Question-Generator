import random

def generate_questions(keywords, subject, difficulty="easy"):
    """
    Generates interview questions based on keywords, subject, and difficulty level.
    """
    templates = {
        "easy": [
            "What is '{keyword}' in {subject}?",
            "Can you define what '{keyword}' means?",
            "How would you explain the concept of '{keyword}' to a beginner?",
            "What is the basic use of '{keyword}'?"
        ],
        "medium": [
            "Explain how '{keyword}' is implemented in {subject}.",
            "What are the advantages and disadvantages of using '{keyword}'?",
            "Can you describe a scenario where you would use '{keyword}'?",
            "How does '{keyword}' compare to other related concepts in {subject}?"
        ],
        "hard": [
            "Describe a complex problem you solved using '{keyword}' in {subject}.",
            "How would you optimize an application heavily relying on '{keyword}'?",
            "What are the underlying mechanics of '{keyword}' and potential performance bottlenecks?",
            "Design a scalable system using '{keyword}' taking into account potential limitations."
        ]
    }
    
    selected_templates = templates.get(difficulty.lower(), templates["easy"])
    questions = []
    
    for kw in keywords:
        template = random.choice(selected_templates)
        question = template.format(keyword=kw, subject=subject)
        questions.append(question)
        
    return questions
