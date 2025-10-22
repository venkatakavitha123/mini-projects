from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Fake account details
user_pin = "1234"
balance = 5000

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        pin = request.form.get("pin")
        if pin == user_pin:
            return redirect(url_for("menu"))
        else:
            return render_template("index.html", error="❌ Wrong PIN")
    return render_template("index.html")


@app.route("/menu", methods=["GET", "POST"])
def menu():
    global balance
    message = ""

    if request.method == "POST":
        action = request.form.get("action")  # ✅ use get() to avoid KeyError

        if action == "balance":
            message = f"💰 Your balance is ₹{balance}"

        elif action == "deposit":
            amount_str = request.form.get("amount")
            if amount_str:  # ✅ check to avoid ValueError
                try:
                    amount = float(amount_str)
                    balance += amount
                    message = f"✅ ₹{amount} deposited successfully! New Balance: ₹{balance}"
                except ValueError:
                    message = "❌ Invalid amount entered."

        elif action == "withdraw":
            amount_str = request.form.get("amount")
            if amount_str:
                try:
                    amount = float(amount_str)
                    if amount <= balance:
                        balance -= amount
                        message = f"✅ ₹{amount} withdrawn successfully! Remaining Balance: ₹{balance}"
                    else:
                        message = "❌ Insufficient Balance"
                except ValueError:
                    message = "❌ Invalid amount entered."

    return render_template("menu.html", message=message)


if __name__ == "__main__":
    app.run(debug=True)