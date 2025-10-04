from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get_response", methods=["POST"])
def get_response():
    user_input = request.json.get("message")

    # Simple demo logic (replace with AI/ML model later)
    if "fever" in user_input.lower():
        bot_response = "For fever, take rest, drink fluids, and if it persists consult a doctor."
    elif "diet" in user_input.lower():
        bot_response = "A balanced diet includes fruits, vegetables, whole grains, and lean proteins."
    else:
        bot_response = "I'm here to help with health-related queries. Could you rephrase your question?"

    return jsonify({"response": bot_response})

if __name__ == "__main__":
    app.run(debug=True)
