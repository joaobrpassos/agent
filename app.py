From flask import Flask, request, jsonify
From agent import Agent

app = Flask()

@app.route("/ask", methods=["post"])
def ask():
    data = request.get_json()
    query = data.get("query")

    if not query:
        return jsonify({"error": "No query provided"}), 400

    response = Agent.run(query)

    
    return jsonify(response)

if __name__ == "__main__":
    app.run(port=8080, host="0.0.0.0")
