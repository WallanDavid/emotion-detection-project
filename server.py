from flask import Flask, request, render_template
from EmotionDetection.emotion_detection import emotion_detector

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/emotionDetector', methods=['POST'])
def emotion_detector_route():
    text_to_analyze = request.form.get('text', '')
    result = emotion_detector(text_to_analyze)
    
    if result['dominant_emotion'] is None:
        return "Invalid input! Please provide text to analyze."
    
    response = f"For the given statement, the system response is anger: {result['anger']}, disgust: {result['disgust']}, fear: {result['fear']}, joy: {result['joy']}, sadness: {result['sadness']}. The dominant emotion is {result['dominant_emotion']}."
    return response

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
