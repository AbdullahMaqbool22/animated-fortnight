from flask import Flask, render_template
import random

app = Flask(__name__)

# List of motivational quotes
quotes = [
    "Believe in yourself and all that you are.",
    "The harder you work for something, the greater you’ll feel when you achieve it.",
    "Dream bigger. Do bigger.",
    "Don’t watch the clock; do what it does. Keep going.",
    "Success is not for the lazy.",
    "Push yourself, because no one else is going to do it for you.",
    "Great things never come from comfort zones.",
    "Your limitation—it’s only your imagination."
]

@app.route('/')
def home():
    quote = random.choice(quotes)
    return render_template('index.html', quote=quote)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
