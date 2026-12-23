from flask import Flask, render_template

app = Flask(__name__)

highlights = ["Certified trainers", "Separate timings for ladies",
              "Cardio and weight area", "Free fitness check-up"]

team = [("Sara Ahmed", "Head Trainer"),
        ("Bilal Raza", "Strength Coach"),
        ("Hina Malik", "Yoga Instructor")]

plans = [("Starter", 2000, "Gym floor and locker"),
         ("Active", 3500, "Starter + group classes"),
         ("Pro", 5500, "Active + personal trainer")]


@app.route("/")
def home():
    return render_template("home.html", highlights=highlights)


@app.route("/about")
def about():
    return render_template("about.html", team=team)


@app.route("/membership")
def membership():
    return render_template("membership.html", plans=plans)


if __name__ == "__main__":
    app.run(debug=True)
