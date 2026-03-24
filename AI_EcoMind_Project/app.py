from flask import Flask, render_template, request


app = Flask(__name__)

def calculate_energy(ac, fans, fans_hrs, lights, lights_hrs):
    return (ac * 1.5) + (fans * fans_hrs * 0.1) + (lights * lights_hrs * 0.05)

def calculate_cost(units):
    return units * 5

def get_score(units, water, waste):
    score = 100

    if units > 15:
        score -= 20
    elif units > 10:
        score -= 10

    if water > 300:
        score -= 20
    elif water > 200:
        score -= 10

    if waste == "plastic":
        score -= 20
    elif waste == "mixed":
        score -= 10

    return score

def get_level(score):
    if score >= 80:
        return "Excellent 🌟"
    elif score >= 50:
        return "Average ⚠️"
    else:
        return "Poor ❌"

def get_tips(ac, lights, water, waste):
    tips = []

    if ac > 3:
        tips.append("Reduce AC usage")
    if lights > 4:
        tips.append("Turn off extra lights")
    if water > 200:
        tips.append("Save water")
    if waste == "plastic":
        tips.append("Avoid plastic")

    if not tips:
        tips.append("Great job! Keep it up 🌱")

    return tips



@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        ac = float(request.form["ac"])
        fans = int(request.form["fans"])
        fans_hrs = float(request.form["fans_hrs"])
        lights = int(request.form["lights"])
        lights_hrs = float(request.form["lights_hrs"])
        water = float(request.form["water"])
        waste = request.form["waste"]

        ac_units = ac * 1.5
        fan_units = fans * fans_hrs * 0.1
        light_units = lights * lights_hrs * 0.05
        units = calculate_energy(ac, fans, fans_hrs, lights, lights_hrs)
        cost = calculate_cost(units)
        score = get_score(units, water, waste)
        level = get_level(score)
        tips = get_tips(ac, lights, water, waste)

        return render_template("index.html",
                               result=True,
                               units=round(units,2),
                               ac_units=round(ac_units,2),
                               fan_units=round(fan_units,2),
                               light_units=round(light_units,2),
                               cost=round(cost,2),
                               score=score,
                               level=level,
                               tips=tips)

    return render_template("index.html", result=False)

if __name__ == "__main__":
    app.run(debug=True)