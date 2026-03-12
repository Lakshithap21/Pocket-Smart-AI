from flask import Flask, render_template, request, jsonify
import re

# ---------------------------------
# Create Flask App FIRST
# ---------------------------------
app = Flask(__name__)

# ---------------------------------
# Home Route
# ---------------------------------
@app.route("/")
def home():
    return render_template("index.html")

# ---------------------------------
# Analyze Budget Route
# ---------------------------------
@app.route("/analyze", methods=["POST"])
def analyze_budget():
    data = request.json

    income = float(data.get("income"))
    raw_expenses = data.get("expenses")

    # Extract numbers from text like "rent=200 food=300"
    numbers = re.findall(r"\d+", raw_expenses)
    expenses = sum(map(float, numbers))

    savings = income - expenses
    savings_percent = (savings / income) * 100

    if savings_percent >= 30:
        health = "Excellent Financial Health 🟢"
    elif savings_percent >= 15:
        health = "Moderate Financial Stability 🟡"
    else:
        health = "High Spending Risk 🔴"

    advice = f"""
Budget Summary:
- Monthly Income: ₹{income}
- Monthly Expenses: ₹{expenses}
- Savings: ₹{savings}
- Savings Rate: {savings_percent:.2f}%

Financial Status:
{health}

Smart Suggestions:
• Reduce unnecessary spending
• Save at least 20–30% of income
• Maintain an emergency fund
"""

    return jsonify({"advice": advice})

# ---------------------------------
# Start Server
# ---------------------------------
if __name__ == "__main__":
    print("=" * 50)
    print("PocketSmart AI is RUNNING")
    print("Open this link in browser: http://127.0.0.1:5000")
    print("=" * 50)

    app.run(debug=False, use_reloader=False)