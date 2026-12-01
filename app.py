from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from chatbotv1 import  chatbot_response
app = Flask(__name__)
CORS(app)

@app.get ("/")
def index_get():
    return render_template("base.html")

# Add a new endpoint for getting the initial message
@app.get("/initial-message")
def get_initial_message():
    welcome_message = "Welcome this is Enda Tamweel How can I assist you?"
    return jsonify({"answer": welcome_message})

@app.post("/predict")
def predict():
    text = request.get_json().get("message")
    if text.lower() == "bye":
        response = "Goodbye! Have a good day!"  # Specific response for "bye"
    else:
        response = chatbot_response(text)  # Your existing chatbot logic
    return jsonify({"answer": response})

if __name__ == "__main__" :
    app.run(debug=True)
