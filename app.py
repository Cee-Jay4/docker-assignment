from flask import Flask, request, redirect, render_template_string
import redis
import os

app = Flask(__name__)

db = redis.Redis(
    host=os.getenv("REDIS_HOST", "redis"),
    port=6379,
    decode_responses=True
)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Tiny Wins Journal</title>
</head>
<body>
    <h1>🌱 Tiny Wins Journal</h1>
    <p>Every little achievement deserves to be celebrated!</p>

    <form method="POST">
        <input type="text" name="win" placeholder="What is your tiny win today?" required>
        <button type="submit">Save My Win</button>
    </form>

    <h2>My Little Victories</h2>
    <ul>
        {% for win in wins %}
            <li>{{ win }}</li>
        {% else %}
            <li>No wins recorded yet. Start today!</li>
        {% endfor %}
    </ul>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        win = request.form.get("win")

        if win:
            db.lpush("wins", win.strip())

        return redirect("/")

    wins = db.lrange("wins", 0, -1)

    return render_template_string(HTML, wins=wins)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
