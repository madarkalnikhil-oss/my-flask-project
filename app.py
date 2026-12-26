
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Store expenses temporarily in a Python list
expenses = []


# Route 1: Homepage (GET)
@app.route("/")
def home():
    total = sum(item["amount"] for item in expenses)

    return render_template(
        "index.html",
        expenses=expenses,
        total=total
    )


# Route 2: About page (GET)
@app.route("/about")
def about():
    return render_template("about.html")


# Route 3: Display all expenses (GET)
@app.route("/expenses")
def show_expenses():
    total = sum(item["amount"] for item in expenses)

    return render_template(
        "index.html",
        expenses=expenses,
        total=total
    )


# Route 4: Add expense (POST)
@app.route("/add-expense", methods=["POST"])
def add_expense():

    expense_name = request.form.get("expense_name", "").strip()
    amount_text = request.form.get("amount", "").strip()
    category = request.form.get("category", "").strip()

    # Validate empty fields
    if not expense_name or not amount_text or not category:
        return render_template(
            "result.html",
            success=False,
            message="Please fill in all the fields."
        )

    # Validate amount
    try:
        amount = float(amount_text)

        if amount <= 0:
            return render_template(
                "result.html",
                success=False,
                message="Amount must be greater than zero."
            )

        if amount > 10000000:
            return render_template(
                "result.html",
                success=False,
                message="Amount is too large."
            )

    except ValueError:
        return render_template(
            "result.html",
            success=False,
            message="Please enter a valid numeric amount."
        )

    # Save expense
    expense = {
        "name": expense_name,
        "amount": amount,
        "category": category
    }

    expenses.append(expense)

    return render_template(
        "result.html",
        success=True,
        message="Expense added successfully!",
        expense=expense
    )


if __name__ == "__main__":
    app.run(debug=True)
