from flask import Flask, render_template, request, redirect, url_for, session, jsonify
import random

app = Flask(__name__)
app.secret_key = "change-this-to-a-long-random-secret-key"

# Each fact is: (question, correct answer, three incorrect answers).
# Five differently worded versions are generated from each fact, giving
# every subject a pool of 50 question entries.
FACTS = {
    "History": [
        ("Which ancient civilization built the pyramids at Giza?", "Ancient Egyptians", ["Romans", "Mayans", "Persians"]),
        ("In which year did World War II end?", "1945", ["1918", "1939", "1955"]),
        ("Who was the first president of the United States?", "George Washington", ["Abraham Lincoln", "John Adams", "Thomas Jefferson"]),
        ("Which city was the center of the ancient Roman Empire?", "Rome", ["Athens", "Alexandria", "Carthage"]),
        ("The Renaissance began in which country?", "Italy", ["France", "Germany", "Spain"]),
        ("Who was known as the Maid of Orléans?", "Joan of Arc", ["Cleopatra", "Queen Victoria", "Boudica"]),
        ("Which wall was built to help protect northern China?", "The Great Wall of China", ["Berlin Wall", "Hadrian's Wall", "Western Wall"]),
        ("Who was the first person to walk on the Moon?", "Neil Armstrong", ["Yuri Gagarin", "Buzz Aldrin", "Michael Collins"]),
        ("Which empire was ruled by Suleiman the Magnificent?", "Ottoman Empire", ["Mongol Empire", "Roman Empire", "Mughal Empire"]),
        ("In which year did the French Revolution begin?", "1789", ["1776", "1815", "1848"]),
    ],
    "Biology": [
        ("What is the basic unit of life?", "The cell", ["The atom", "The tissue", "The organ"]),
        ("Which organ pumps blood around the human body?", "The heart", ["The lungs", "The liver", "The kidneys"]),
        ("What molecule carries genetic information?", "DNA", ["Glucose", "Protein", "Water"]),
        ("Which part of a plant mainly absorbs water from soil?", "Roots", ["Flowers", "Leaves", "Fruit"]),
        ("What process do plants use to make food from sunlight?", "Photosynthesis", ["Respiration", "Digestion", "Fermentation"]),
        ("Which blood cells help the body fight infection?", "White blood cells", ["Red blood cells", "Platelets", "Plasma"]),
        ("What is the largest organ of the human body?", "The skin", ["The liver", "The brain", "The heart"]),
        ("Which gas do humans need for cellular respiration?", "Oxygen", ["Carbon dioxide", "Nitrogen", "Hydrogen"]),
        ("What is the study of fungi called?", "Mycology", ["Ecology", "Geology", "Ornithology"]),
        ("Which structures help fish breathe underwater?", "Gills", ["Lungs", "Scales", "Fins"]),
    ],
    "Math": [
        ("What is 12 × 8?", "96", ["86", "98", "108"]),
        ("What is the square root of 144?", "12", ["10", "14", "16"]),
        ("How many degrees are in a right angle?", "90", ["45", "180", "360"]),
        ("What is 15% of 200?", "30", ["15", "20", "45"]),
        ("What is the value of pi to two decimal places?", "3.14", ["3.41", "2.14", "4.13"]),
        ("What is 7 squared?", "49", ["14", "42", "56"]),
        ("How many sides does a hexagon have?", "6", ["5", "7", "8"]),
        ("What is 3/4 expressed as a percentage?", "75%", ["25%", "50%", "80%"]),
        ("What is the perimeter of a square with side length 5?", "20", ["10", "15", "25"]),
        ("What is 125 divided by 5?", "25", ["20", "30", "15"]),
    ],
    "Astrology": [
        ("Which zodiac sign is associated with the dates around March 21 to April 19?", "Aries", ["Taurus", "Pisces", "Gemini"]),
        ("Which zodiac sign is represented by the Scales?", "Libra", ["Virgo", "Leo", "Aquarius"]),
        ("How many signs are in the Western zodiac?", "12", ["10", "11", "13"]),
        ("Which zodiac sign is represented by the Scorpion?", "Scorpio", ["Cancer", "Capricorn", "Aries"]),
        ("Which planet is traditionally associated with communication in astrology?", "Mercury", ["Venus", "Mars", "Neptune"]),
        ("Which zodiac sign is represented by the Lion?", "Leo", ["Aries", "Taurus", "Sagittarius"]),
        ("Which element is traditionally associated with Gemini, Libra, and Aquarius?", "Air", ["Fire", "Earth", "Water"]),
        ("Which zodiac sign is represented by the Sea-Goat?", "Capricorn", ["Pisces", "Cancer", "Virgo"]),
        ("What is a birth chart also commonly called?", "Natal chart", ["Weather chart", "Star map only", "Lunar calendar"]),
        ("Which planet is traditionally associated with love and beauty?", "Venus", ["Saturn", "Mars", "Jupiter"]),
    ],
    "Geography": [
        ("What is the largest ocean on Earth?", "Pacific Ocean", ["Atlantic Ocean", "Indian Ocean", "Arctic Ocean"]),
        ("What is the capital of Japan?", "Tokyo", ["Kyoto", "Osaka", "Seoul"]),
        ("Which continent is the Sahara Desert located in?", "Africa", ["Asia", "Australia", "South America"]),
        ("What is the longest river in South America?", "Amazon River", ["Nile River", "Yangtze River", "Danube River"]),
        ("Which country has the city of Istanbul?", "Türkiye", ["Greece", "Egypt", "Bulgaria"]),
        ("What is the capital of Canada?", "Ottawa", ["Toronto", "Vancouver", "Montreal"]),
        ("Mount Everest is part of which mountain range?", "The Himalayas", ["The Alps", "The Andes", "The Rockies"]),
        ("Which is the smallest continent by land area?", "Australia", ["Europe", "Antarctica", "South America"]),
        ("Which sea lies between Europe and Africa?", "Mediterranean Sea", ["Caribbean Sea", "Arabian Sea", "Baltic Sea"]),
        ("What is the capital of Iraq?", "Baghdad", ["Erbil", "Basra", "Mosul"]),
    ],
    "Technology": [
        ("What does CPU stand for?", "Central Processing Unit", ["Computer Power Utility", "Core Program Unit", "Central Program User"]),
        ("Which language is primarily used to structure web pages?", "HTML", ["CSS", "SQL", "Python"]),
        ("What does URL stand for?", "Uniform Resource Locator", ["Universal Record Link", "United Routing Language", "User Reference List"]),
        ("Which company developed the Windows operating system?", "Microsoft", ["Apple", "Google", "IBM"]),
        ("What does RAM provide to a computer?", "Temporary working memory", ["Permanent file storage", "Internet access", "Power supply"]),
        ("Which of these is a programming language?", "Python", ["HTML", "HTTP", "Wi-Fi"]),
        ("What does Wi-Fi allow devices to do?", "Connect to a wireless network", ["Print without ink", "Increase screen size", "Charge a battery"]),
        ("What is phishing?", "A deceptive attempt to steal information", ["A computer cooling method", "A type of monitor", "A file format"]),
        ("Which device is used to move a pointer on a desktop computer?", "Mouse", ["Router", "Speaker", "Microphone"]),
        ("What does AI stand for?", "Artificial Intelligence", ["Automated Internet", "Advanced Interface", "Applied Information"]),
    ],
}

VARIATIONS = [
    "{q}",
    "Choose the correct answer: {q}",
    "Test your knowledge: {q}",
    "Which option correctly answers this question? {q}",
    "Think carefully: {q}",
]

def build_question_bank():
    bank = {}
    for subject, facts in FACTS.items():
        questions = []
        for fact_index, (question, answer, wrongs) in enumerate(facts):
            for variation_index, template in enumerate(VARIATIONS):
                options = [answer] + list(wrongs)
                random.Random(f"{subject}-{fact_index}-{variation_index}").shuffle(options)
                questions.append({
                    "id": f"{subject}-{fact_index}-{variation_index}",
                    "question": template.format(q=question),
                    "answer": answer,
                    "options": options
                })
        bank[subject] = questions
    return bank

QUESTION_BANK = build_question_bank()
QUESTIONS_PER_ROUND = 10

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/subjects")
def subjects():
    progress = session.get("progress", {})
    return render_template("subjects.html", subjects=list(QUESTION_BANK.keys()), progress=progress)

@app.route("/quiz/<subject>")
def quiz(subject):
    if subject not in QUESTION_BANK:
        return redirect(url_for("subjects"))
    selected = random.sample(QUESTION_BANK[subject], QUESTIONS_PER_ROUND)
    session["active_quiz"] = {
        "subject": subject,
        "questions": selected,
        "answers": [],
        "index": 0
    }
    return render_template("quiz.html", subject=subject, total=QUESTIONS_PER_ROUND)

@app.route("/answer", methods=["POST"])
def answer():
    quiz_data = session.get("active_quiz")
    if not quiz_data:
        return jsonify({"error": "No active quiz"}), 400
    payload = request.get_json(silent=True) or {}
    index = quiz_data["index"]
    if index >= len(quiz_data["questions"]):
        return jsonify({"error": "Quiz already completed"}), 400

    question = quiz_data["questions"][index]
    chosen = payload.get("answer", "")
    correct = chosen == question["answer"]
    quiz_data["answers"].append({
        "question": question["question"],
        "chosen": chosen,
        "correct_answer": question["answer"],
        "is_correct": correct
    })
    quiz_data["index"] += 1
    session["active_quiz"] = quiz_data
    return jsonify({
        "correct": correct,
        "correct_answer": question["answer"],
        "chosen": chosen,
        "finished": quiz_data["index"] == len(quiz_data["questions"]),
        "next_index": quiz_data["index"]
    })

@app.route("/question-data/<subject>")
def question_data(subject):
    quiz_data = session.get("active_quiz")
    if not quiz_data or quiz_data.get("subject") != subject:
        return jsonify({"error": "No active quiz"}), 400
    return jsonify(quiz_data["questions"])

@app.route("/result")
def result():
    quiz_data = session.get("active_quiz")
    if not quiz_data or len(quiz_data["answers"]) != QUESTIONS_PER_ROUND:
        return redirect(url_for("subjects"))
    answers = quiz_data["answers"]
    score = sum(item["is_correct"] for item in answers)
    subject = quiz_data["subject"]
    progress = session.get("progress", {})
    # Progress records the best score percentage for that subject.
    progress[subject] = max(progress.get(subject, 0), round(score / QUESTIONS_PER_ROUND * 100))
    session["progress"] = progress
    return render_template("result.html", subject=subject, answers=answers,
                           score=score, total=QUESTIONS_PER_ROUND,
                           percentage=round(score / QUESTIONS_PER_ROUND * 100))

if __name__ == "__main__":
    app.run(debug=True)
