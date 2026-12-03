from flask import Flask, jsonify
app = Flask(__name__)

@app.get("/saude")
def saude():
    return jsonify(status="ok")

@app.get("/")
def raiz():
    return "TrilhaShop API"
