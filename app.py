from flask import Flask, render_template, request
from textblob import TextBlob

app = Flask(__name__)

@app.route('/')
def home():
    return '''
    <h2>Sentiment Analysis</h2>
    <form method="post" action="/analyze">
        <input type="text" name="text" placeholder="Enter text">
        <button type="submit">Analyze</button>
    </form>
    '''

@app.route('/analyze', methods=['POST'])
def analyze():
    text = request.form['text']
    analysis = TextBlob(text)

    if analysis.sentiment.polarity > 0:
        result = "Positive 😊"
    elif analysis.sentiment.polarity == 0:
        result = "Neutral 😐"
    else:
        result = "Negative 😞"

    return f"<h3>Result: {result}</h3><a href='/'>Back</a>"

if __name__ == "__main__":
    app.run(debug=True)