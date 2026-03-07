from flask import Flask, render_template, request
from code_refiner import refine_code, estimate_score, estimate_complexity
from ai_assistant import ai_reply

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/analyze", methods=["GET","POST"])
def analyze():
    refined_code = ""
    explanation = []
    reply = ""
    code = ""
    language = "Python"
    score = 0
    complexity = "Unknown"

    if request.method == "POST":
        if "code" in request.form:
            code = request.form["code"]
            language = request.form["language"]
            refined_code, explanation = refine_code(code, language)
            score = estimate_score(refined_code)
            complexity = estimate_complexity(refined_code)

        if "question" in request.form:
            question = request.form["question"]
            reply = ai_reply(question)

    return render_template(
        "analyze.html",
        refined_code=refined_code,
        explanation=explanation,
        reply=reply,
        code=code,
        language=language,
        score=score,
        complexity=complexity
    )

if __name__ == "__main__":
    app.run(debug=True)