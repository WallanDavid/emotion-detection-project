"""
Server module for Emotion Detection Flask application.
Handles web interface and API routes for emotion analysis.
"""

from flask import Flask, request, render_template
from emotion_detection import emotion_detector

app = Flask(__name__)

@app.route('/')
def index():
    """Render the main page of the emotion detection application."""
    return render_template('index.html')

@app.route('/emotionDetector', methods=['POST'])
def emotion_detector_route():
    """
    Handle POST requests for emotion detection.
    Returns formatted string with emotion scores and dominant emotion.
    """
    text_to_analyze = request.form.get('text', '')

    if not text_to_analyze.strip():
        return "Invalid input! Please provide text to analyze."

    result = emotion_detector(text_to_analyze)

    if result['dominant_emotion'] is None:
        return "Invalid input! Please provide text to analyze."

    response_text = f"For the given statement, the system response is " \
                    f"anger: {result['anger']}, " \
                    f"disgust: {result['disgust']}, " \
                    f"fear: {result['fear']}, " \
                    f"joy: {result['joy']}, " \
                    f"sadness: {result['sadness']}. " \
                    f"The dominant emotion is {result['dominant_emotion']}."

    return response_text

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
