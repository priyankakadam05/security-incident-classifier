"""Flask routes. Run:  python app.py"""
import csv, io, json, secrets
from flask import Flask, render_template, request, redirect, url_for, flash, session, abort, Response
import config, database as db
from classifier import analyze, load_model

app = Flask(__name__)
app.config.update(SECRET_KEY=config.SECRET_KEY, MAX_CONTENT_LENGTH=64 * 1024)
db.init_db()
load_model()  # trains automatically on first run

@app.context_processor
def shared():
    session.setdefault("csrf", secrets.token_hex(16))
    return {"cats": config.CATEGORIES, "csrf": session["csrf"]}

@app.before_request
def check_csrf():
    if request.method == "POST" and request.form.get("csrf") != session.get("csrf"):
        abort(400, "Your session expired. Go back, refresh the page and try again.")

@app.route("/")
def dashboard():
    by, total, _ = db.stats()
    return render_template("dashboard.html", by=by, total=total, recent=db.search()[:6])

@app.route("/analyze", methods=["GET", "POST"])
def analyze_page():
    text = ""
    if request.method == "POST":
        text = request.form.get("description", "").strip()
        if not 15 <= len(text) <= 2000 or len(text.split()) < 3:
            flash("Enter 15 to 2000 characters and at least 3 words.", "error")
        else:
            new_id = db.add(text, analyze(text))
            flash("Incident analyzed and saved.", "ok")
            return redirect(url_for("result", item_id=new_id))
    return render_template("analyze.html", text=text, samples=config.SAMPLES)

@app.route("/incident/<int:item_id>")
def result(item_id):
    rows = db.query("SELECT * FROM incidents WHERE id=?", (item_id,))
    if not rows:
        abort(404)
    return render_template("result.html", i=rows[0], actions=config.ACTIONS[rows[0]["category"]])

@app.route("/history")
def history():
    q, cat = request.args.get("q", ""), request.args.get("category", "")
    return render_template("history.html", rows=db.search(q, cat), q=q, cat=cat)

@app.post("/delete/<int:item_id>")
def delete(item_id):
    db.query("DELETE FROM incidents WHERE id=?", (item_id,))
    flash("Record deleted.", "ok")
    return redirect(url_for("history"))

@app.route("/export")
def export():
    out = io.StringIO()
    w = csv.writer(out)
    cols = ["id", "created", "category", "score", "severity", "description", "indicators"]
    w.writerow(cols)
    for r in db.search():
        # Prefix formula characters so spreadsheets do not execute them
        w.writerow(["'" + str(r[c]) if str(r[c]).startswith(("=", "+", "-", "@")) else r[c] for c in cols])
    return Response(out.getvalue(), mimetype="text/csv",
                    headers={"Content-Disposition": "attachment; filename=incidents.csv"})

@app.route("/library")
def library():
    return render_template("library.html", samples=config.SAMPLES)

@app.route("/analytics")
def analytics():
    by, total, trend = db.stats()
    with open(config.METRICS_PATH) as f:
        metrics = json.load(f)
    return render_template("analytics.html", by=by, total=total, trend=trend, m=metrics)

@app.route("/about")
def about():
    return render_template("about.html")

@app.errorhandler(400)
@app.errorhandler(404)
@app.errorhandler(500)
def error(e):
    return render_template("error.html", e=e), e.code

if __name__ == "__main__":
    app.run(debug=False)
