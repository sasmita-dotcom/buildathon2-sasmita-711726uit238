from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)


@app.route("/")
def home():
    return "<h1>Hello from Flask! 👋</h1>"


from flask import Flask, render_template

app = Flask(__name__)
messages = []


@app.route("/")
def home():
    return render_template("index.html", messages=messages)
    



@app.route("/sign", methods=["POST"])
def sign():
    name = request.form.get("name")
    message = request.form.get("message")

    messages.append({
        "name": name,
        "message": message
    })

    return redirect(url_for("home"))
if __name__ == "__main__":
    app.run(debug=True, port=8000)
