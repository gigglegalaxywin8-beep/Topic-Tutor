from flask import Flask, jsonify, request, render_template
import random

app = Flask(__name__)

# Sample data
topics = {
    'Python': {'questions': ['What is a list?', 'What is a tuple?', 'Explain Python decorators.'], 'answers': ['A list is a mutable collection.', 'A tuple is an immutable collection.', 'Decorators are a way to modify functions.']},
    'Java': {'questions': ['What is inheritance?', 'What is polymorphism?', 'Describe Java interfaces.'], 'answers': ['Inheritance allows a new class to inherit methods and properties from an existing class.', 'Polymorphism allows methods to do different things based on the object it is acting upon.', 'Interfaces define a contract that implementing classes must follow.']}
}

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/generate_explanation', methods=['POST'])
def generate_explanation():
    topic = request.json.get('topic')
    # Dummy explanation generation logic
    explanation = f'This is an explanation for {topic}.'
    return jsonify({'explanation': explanation})

@app.route('/generate_questions/<topic>', methods=['GET'])
def generate_questions(topic):
    if topic in topics:
        questions = random.sample(topics[topic]['questions'], k=min(3, len(topics[topic]['questions'])))
        return jsonify({'questions': questions})
    return jsonify({'error': 'Topic not found'}), 404

@app.route('/check_answers', methods=['POST'])
def check_answers():
    user_answers = request.json.get('answers')
    correct_answers = topics[request.json.get('topic')]['answers']
    correct_count = sum(1 for user_answer, correct_answer in zip(user_answers, correct_answers) if user_answer == correct_answer)
    return jsonify({'correct_count': correct_count, 'total': len(correct_answers)})

@app.route('/analyze_weak_areas', methods=['POST'])
def analyze_weak_areas():
    # Implement logic to analyze weak areas based on user answers
    # For demo, just returning dummy analysis
    return jsonify({'weak_areas': ['Understood Python lists but not tuples.']})

if __name__ == '__main__':
    app.run(debug=True)