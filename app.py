from flask import Flask, render_template, request
import google.generativeai as genai

# Hardcoded Gemini API Key
genai.configure(api_key="AIzaSyDvFSWXpfUITUWQ__ve-_3_mN3hxCifPL4")

# Initialize Gemini model
model = genai.GenerativeModel("gemini-2.0-flash")

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    story = None
    prompt = None
    if request.method == "POST":
        prompt = request.form["prompt"]
        try:
            response = model.generate_content(
                f"You are a creative AI storyteller. Generate stories in Tanglish (Telugu + English code-mixing). Respond to this prompt :\n{prompt} "
            )
            story = response.text.strip()
        except Exception as e:
            story = f"Error: {str(e)}"
    return render_template("index.html", story=story, prompt=prompt)

if __name__ == "__main__":
    app.run(debug=True)