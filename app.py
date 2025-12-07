from flask import Flask
app = Flask(__name__)

@app.route("/")
def hello():
    return "Eyyikz wuz here! Hello from Drone CI/CD Pipeline v1.0!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
