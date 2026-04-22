from flask import Flask, request, render_template
import os
from resume_parser import extract_text
from ai_model import analyze_resume
from fairness import check_bias

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads/'

# Create uploads folder if it doesn't exist
if not os.path.exists('uploads/'):
    os.makedirs('uploads/')

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload():
    if 'resume' not in request.files:
        return "No file uploaded"
    
    file = request.files['resume']
    path = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
    file.save(path)

    # Brain work: Extracting and Analyzing
    text = extract_text(path)
    ai_feedback = analyze_resume(text)
    fairness_score = check_bias(text)

    # This line tells Python to show the 'results.html' page
    return render_template('results.html', 
                           feedback=ai_feedback, 
                           score=fairness_score)

if __name__ == '__main__':
    app.run(debug=True)