from flask import Flask, render_template, request
from model import model

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os

app = Flask(__name__)

history = []


@app.route("/", methods=["GET", "POST"])
def home():

    prediction = None
    error = None
    name = ""
    performance = ""
    suggestion = ""

    if request.method == "POST":

        name = request.form.get("name", "").strip()

        try:
            study_hours = float(request.form["study_hours"])

            if not name:
                error = "Enter student name"

            elif study_hours < 0 or study_hours > 24:
                error = "Enter hours between 0 and 24"

            else:
                prediction = model.predict(study_hours)

                if prediction >= 70:
                    performance = "Excellent"
                    suggestion = "Keep maintaining your study routine."

                elif prediction >= 50:
                    performance = "Good"
                    suggestion = "Revise weak topics and practice regularly."

                else:
                    performance = "Needs Improvement"
                    suggestion = "Focus on regular study and practice."

                history.append({
                    "name": name,
                    "hours": study_hours,
                    "marks": prediction
                })

        except ValueError:
            error = "Enter valid study hours"

    return render_template(
        "index.html",
        prediction=prediction,
        error=error,
        name=name,
        performance=performance,
        suggestion=suggestion,
        history=history
    )


@app.route("/chart")
def chart():

    if not history:
        return "Please make a prediction first."

    names = [item["name"] for item in history]
    predicted_marks = [item["marks"] for item in history]

    plt.figure(figsize=(8, 5))
    plt.bar(names, predicted_marks)
    plt.xlabel("Students")
    plt.ylabel("Predicted Marks")
    plt.title("Student Performance Chart")
    plt.ylim(0, 100)
    plt.tight_layout()

    os.makedirs("static", exist_ok=True)
    plt.savefig("static/chart.png")
    plt.close()

    return render_template("chart.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)