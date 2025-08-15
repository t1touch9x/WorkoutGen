from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/generate", methods=["POST"])
def generate():
        level = request.form.get("level")

        if level == "Beginner":
                workout  = ["Push-ups", "Bodyweight Squats", "Plank"]
        elif level == "Intermediate":
                workout = ["Bench Press", "Pull-ups", "Deadlifts"]
        else:
                workout = ["Weighted Dips", "Front Squats", "Clean & Press"]



        return render_template("result.html", level=level, workout=workout)


if __name__ == "__main__":
    app.run(debug=True)
