from flask import Flask, render_template, request
from nlp_utils import extract_keywords
from question_generator import generate_questions

app = Flask(__name__)

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")

@app.route("/generate", methods=["POST"])
def generate():
    subject = request.form.get("subject")
    difficulty = request.form.get("difficulty")
    try:
        num_questions = int(request.form.get("num_questions", 5))
    except ValueError:
        num_questions = 5

    if not subject or not difficulty:
        return render_template("index.html", error="Please select both subject and difficulty.")

    # Extract keywords using TF-IDF via our NLP engine
    keywords = extract_keywords(subject, top_n=num_questions)
    
    if not keywords:
        return render_template("index.html", error="Failed to extract concepts for this subject.")

    # Generate questions based on extracted keywords and difficulty
    questions = generate_questions(keywords, subject, difficulty)

    return render_template("result.html", 
                           subject=subject, 
                           difficulty=difficulty.capitalize(), 
                           questions=questions)

if __name__ == "__main__":
    app.run(debug=True, port=8080)
