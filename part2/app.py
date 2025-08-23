from flask import Flask
app = Flask(__name__)

@app.get("/")
def hello():
    return {"message": "Hello from a container running as non-root."}

if __name__ == "__main__":
    # Bind to 0.0.0.0 for container networking
    app.run(host="0.0.0.0", port=8080)
