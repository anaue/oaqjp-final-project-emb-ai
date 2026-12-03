""" Executing this function initiates the application of emotion detector
     to be executed over the Flask channel and deployed on
    localhost:5000.
"""
from flask import Flask, request

from EmotionDetection.emotion_detection import emotion_detector

app = Flask(__name__)

@app.route("/emotionDetector")
def emotion_detectors():
    ''' This code receives the text from the HTML interface and 
        runs emotion detector over it using emotion_detector()
        function. The output returned shows emotions
        scores and emotion dominant for the provided text.
    '''
    text_to_analyze = request.args.get("textToAnalyze")
    response = emotion_detector(text_to_analyze)

    if response["dominant_emotion"] is None:
        return "Invalid text! Please try again!"

    txts = [
        "For the given statement, the system response is",
        "'anger':",
        str(response["anger"])+ ",",
        "'disgust':",
        str(response["disgust"])+ ",",
        "'fear':",
        str(response["fear"])+ ",",
        "'joy':",
        str(response["joy"]),
        "and 'sadness':",
        str(response["sadness"])+ ".",
        "The dominant emotion is",
        response["dominant_emotion"] + ".",
    ]

    return " ".join(txts)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
