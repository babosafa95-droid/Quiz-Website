QUIZMASTER - Flask Quiz Website

1. Install Python 3.
2. Open this folder in VS Code.
3. Open the VS Code terminal in this folder.
4. Run: py -m venv venv
5. Activate it on Windows: .\venv\Scripts\activate
6. Install Flask: pip install -r requirements.txt
7. Run: python app.py
8. Open: http://127.0.0.1:5000

Project structure:
QuizMaster/
  app.py
  requirements.txt
  templates/
    index.html
    subjects.html
    quiz.html
    result.html
  static/
    css/style.css
    js/main.js
    js/quiz.js

Notes:
- Six subjects are included: History, Biology, Math, Astrology, Geography, Technology.
- Each subject has 50 question entries generated from 10 core facts with five wording variations.
- Each round selects 10 questions at random.
- Progress stores the best score percentage in the browser session.
- This is a learning project. Replace the Flask secret key before deploying publicly.
