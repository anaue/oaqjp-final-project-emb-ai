import requests, json

def emotion_detector(text_to_analyze):
    url= 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    headers= {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    input = { "raw_document": { "text": text_to_analyze } }
    response = requests.post(url, json=input, headers=headers)

    if response.status_code == 400:
        return {
            'anger': None,
            'disgust': None,
            'fear': None,
            'joy': None,
            'sadness': None,
            'dominant_emotion': None
        }

    jresp = json.loads(response.text)
    if len(jresp["emotionPredictions"]) == 0 :
        return {}

    emotions = jresp["emotionPredictions"][0]
    scores = emotions["emotion"]
    dominant_emotion = find_dominant_emotion(scores)

    return {
        'anger': scores["anger"],
        'disgust': scores["disgust"],
        'fear': scores["fear"],
        'joy': scores["joy"],
        'sadness': scores["sadness"],
        'dominant_emotion': dominant_emotion
    }

def find_dominant_emotion(emotions_score):
    emotions = ["anger", "disgust", "fear", "joy", "sadness"]

    max_score = 0
    dom_emotion = ""

    for cur_emotion in emotions :
        score_comp = emotions_score[cur_emotion] 

        if dom_emotion == "" or score_comp > max_score:
            max_score = score_comp
            dom_emotion = cur_emotion

    return dom_emotion
