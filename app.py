from flask import Flask, render_template, request
import json

app = Flask(__name__)

@app.route("/", methods=["GET","POST"])
def index():
    formatter_json = None
    error = None
    user_input = ""

    if request.method == "POST":
        user_input = request.form.get("json_data", "")

        try:
            parsed = json.loads(user_input)
            formatter_json = json.dumps(parsed, indent=4, ensure_ascii=False)
        except Exception as e:
            error = str(e)

    return render_template("index.html", formatter_json=formatter_json, error=error, user_input=user_input)

if __name__ == "__main__":
    app.run(debug=True)