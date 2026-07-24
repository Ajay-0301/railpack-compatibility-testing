from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello from Python 3.12.x and Flask 3.1.3"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)