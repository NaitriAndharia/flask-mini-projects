from flask import Flask, render_template, request, redirect, session

app = Flask(__name__)
app.secret_key = "dominos_secret_key"

@app.route("/")
def start():
    return render_template("start.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        session["username"] = request.form["username"]
        return redirect("/menu")
    return render_template("login.html")


@app.route("/menu", methods=["GET", "POST"])
def menu():
    if request.method == "POST":
        session["pizza"] = request.form["pizza"]
        session["size"] = request.form["size"]
        topping = request.form.get("topping")
        cheese = request.form.get("cheese")

        bill = 150 if session["size"] == "S" else 250 if session["size"] == "M" else 350

        if topping:
            bill += 20 if session["size"] == "S" else 40 if session["size"] == "M" else 60
        if cheese:
            bill += 30

        session["bill"] = bill
        return redirect("/payment")

    return render_template("menu.html")


@app.route("/payment", methods=["GET", "POST"])
def payment():
    if request.method == "POST":
        session["payment_mode"] = request.form["payment"]
        return redirect("/success")
    return render_template("payment.html", bill=session["bill"])


@app.route("/success")
def success():
    return render_template(
        "success.html",
        user=session["username"],
        pizza=session["pizza"],
        size=session["size"],
        bill=session["bill"],
        payment=session["payment_mode"]
    )


if __name__ == "__main__":
    app.run(debug=True)
