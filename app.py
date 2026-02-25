from flask import Flask, render_template, request
app = Flask(__name__)


def calculate_revenue(economy,business,first,distance,aircraft):
    rates = {
        "economy": 5,
        "business": 10,
        "first": 20
    }

    # Base revenue
    total_passengers = economy + business + first
    base = (economy * distance * rates["economy"] + business * distance * rates["business"] + first * distance * rates["first"])
    final_revenue =base 
    revenue_details = []

    if total_passengers > 300:
        surcharge = 0.10 * final_revenue
        final_revenue += surcharge
        revenue_details.append(f"+10% surcharge applied : {surcharge:.2f}")

    if distance > 5000:
        discount = 0.05 * final_revenue
        final_revenue -= discount
        revenue_details.append(f"-5% discount applied : {discount:.2f}")

    if aircraft == "A380" and total_passengers > 250:
        final_revenue += 100000
        revenue_details.append("+$100,000 bonus applied for A380")

    return base, final_revenue, revenue_details
        
@app.route('/')

def home():
    return render_template('index.html')

@app.route('/result', methods=['POST'])          
def result():
    try:
        economy = int(request.form['economy'])
        business = int(request.form['business'])
        first = int(request.form['first'])
        distance = int(request.form['distance'])
        aircraft = request.form['aircraft']

        base, final, details = calculate_revenue(economy, business, first, distance, aircraft)
        return render_template('result.html', base=base, final=final, details=details)
    except:
        return "Invalid Input ! please enter valid numbers."
if __name__ == '__main__':           
    app.run(debug=True)