from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

def get_bot_reply(msg):
    msg = msg.lower()
    if "hello" in msg or "hi" in msg:
        return "Hi there! How can I help you?"
    if "what is ai" in msg:
        return "AI stands for Artificial Intelligence, AI is when computers are programmed to do tasks that normally need human intelligence, like understanding language, recognizing images, solving problems, or making predictions."
    if "who created you" in msg:
        return "I was created by a team of developers using Python and Flask."
    if " ai and ml" in msg or "difference between ai and machine learning" in msg:
        return "AI is the broader concept of machines being able to carry out tasks in a way that we would consider 'smart'. Machine Learning is a subset of AI that involves the idea that we should really just be able to give machines access to data and let them learn for themselves."
    if "how are you" in msg:
        return "I am doing great! How about you?"
    if "roles of ai" in msg:
        return "AI has many roles including automating tasks, improving decision making, enhancing customer experiences, and enabling new technologies like self-driving cars and virtual assistants."
    if "your name" in msg:
        return "I am ChatBot, your friendly assistant."
    if "time" in msg:
        return "I don't have a watch, but you can check your device for the current time!"
    if "bye" in msg or "exit" in msg or "quit" in msg:
        return "Goodbye! Have a great day!"
    return "Sorry, I don't understand that. Try asking something else!"

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/get_reply", methods=["POST"])
def get_reply():
    user_msg = request.json.get("message")
    bot_reply = get_bot_reply(user_msg)
    return jsonify({"reply": bot_reply})

if __name__ == "__main__":
    app.run(debug=True)
