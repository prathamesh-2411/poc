from flask import Flask
app = Flask(__name__)

@app.route("/b")
def b():
    return "Hello from Service B"

app.run(host="0.0.0.0", port=5002)
