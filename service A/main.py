from flask import Flask
app = Flask(__name__)

@app.route("/a")
def a():
    return "Hello from Service A"

app.run(host="0.0.0.0", port=5001)
