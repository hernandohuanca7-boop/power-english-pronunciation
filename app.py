from flask import Flask, request, render_template_string

app = Flask(__name__)

# ------------------------------
# EXERCISES
# ------------------------------
EXERCISES = {
    "1": "Good morning my friend how are you",
    "2": "She is my teacher her name is Claudia",
    "3": "Hi friend can you spell your name please",
    "4": "Excuse me how old are you",
    "5": "Hey bro what is your cell phone number",
    "6": "It is my dog its name is Snoopy",
    "7": "Hi I am from England I am English and you",
    "8": "This is my English dictionary these are my five markers",
    "9": "My mom is a nurse she works at the hospital and she is thirty seven years old",
    "10": "My name is Power English Bot I am your AI personal assistant"
}

# ------------------------------
# HTML TEMPLATE
# ------------------------------
HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>POWER ENGLISH PRONUNCIATION</title>
    <style>
        body { font-family: Arial; padding: 40px; }
        textarea { width: 100%; height: 80px; }
        .wrong { color: red; font-weight: bold; }
        .correct { color: green; font-weight: bold; }
        button { padding: 10px; margin-top: 10px; }
    </style>
</head>
<body>

<h2>🎤 POWER ENGLISH PRONUNCIATION</h2>

<form method="post">

<label><b>Select exercise:</b></label><br>
<select name="exercise" onchange="this.form.submit()">
{% for key in exercises %}
    <option value="{{ key }}" {% if key == selected %}selected{% endif %}>
        Exercise {{ key }}
    </option>
{% endfor %}
</select>

<br><br>

<p><b>Read this sentence aloud:</b></p>
<div style="border:1px solid #ccc; padding:10px; font-size:18px;">
{{ expected_text }}
</div>

<input type="hidden" name="expected" value="{{ expected_text }}">

<p><b>Spoken sentence:</b></p>
<textarea name="spoken" id="spoken"></textarea>

<br>

<button type="button" onclick="startRecording()">🎙️ Speak</button>
<button type="button" onclick="listenSentence()">🔊 Listen</button>

<br><br>
<button type="submit">Compare</button>

</form>

{% if result %}
<hr>
<h3>Feedback:</h3>
<p>{{ result|safe }}</p>
<p><b>Explanation:</b> {{ explanation }}</p>
<p><b>Pronunciation accuracy:</b> {{ accuracy }}%</p>
{% endif %}

<script>
function startRecording() {
    const recognition = new (window.SpeechRecognition || window.webkitSpeechRecognition)();
    recognition.lang = "en-US";
    recognition.start();
    recognition.onresult = function(event) {
        document.getElementById("spoken").value = event.results[0][0].transcript;
    }
}

function listenSentence() {
    const utterance = new SpeechSynthesisUtterance("{{ expected_text }}");
    utterance.lang = "en-US";
    speechSynthesis.speak(utterance);
}
</script>

</body>
</html>
"""

# ------------------------------
# ROUTE
# ------------------------------
@app.route("/", methods=["GET", "POST"])
def index():
    selected = request.form.get("exercise", "1")
    expected_text = EXERCISES[selected]

    result = ""
    explanation = ""
    accuracy = ""

    if request.method == "POST" and request.form.get("spoken"):
        expected_words = expected_text.lower().split()
        spoken_words = request.form["spoken"].lower().split()

        output = []
        correct = 0

        for i, word in enumerate(expected_words):
            if i < len(spoken_words):
                if spoken_words[i] == word:
                    output.append(word)
                    correct += 1
                else:
                    output.append(f"<span class='wrong'>{spoken_words[i]}</span>")
            else:
                output.append(f"<span class='wrong'>[missing: {word}]</span>")

        accuracy = int((correct / len(expected_words)) * 100)

        if accuracy == 100:
            result = "<span class='correct'>✅ Correct pronunciation!</span>"
            explanation = "Excellent! You pronounced the full sentence correctly."
        else:
            result = " ".join(output)
            explanation = "Some words were mispronounced or missing."

    return render_template_string(
        HTML,
        exercises=EXERCISES,
        selected=selected,
        expected_text=expected_text,
        result=result,
        explanation=explanation,
        accuracy=accuracy
    )

# ------------------------------
# RUN FOR INTERNET
# ------------------------------
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

