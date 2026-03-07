def ai_reply(question):
    question = question.lower()
    knowledge = {
        "loop": "A loop is used to repeat a block of code multiple times.",
        "variable": "A variable is a container used to store data values.",
        "python": "Python is a high-level programming language used in AI, data science, and web development.",
        "function": "A function is a reusable block of code that performs a specific task.",
        "array": "An array stores multiple values in a single variable.",
        "class": "A class is a blueprint for creating objects in object-oriented programming.",
        "syntax error": "A syntax error occurs when the code violates the language rules.",
        "semicolon": "A semicolon is used to end a statement in C, C++, and Java.",
        "bracket": "Brackets are used to group statements or function parameters."
    }

    for key in knowledge:
        if key in question:
            return knowledge[key]

    return "Sorry, I am still learning. Please ask programming related questions."