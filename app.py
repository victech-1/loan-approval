from flask import Flask, render_template, request
import joblib
import pandas as pd

app = Flask(__name__)

model = joblib.load("best_model.joblib")

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        
        input_data = {
            "Married": request.form.get("Married"),
            "Dependents": request.form.get("Dependents"),
            "ApplicantIncome": float(request.form.get("ApplicantIncome")),
            "CoapplicantIncome": float(request.form.get("CoapplicantIncome")),
            "LoanAmount": float(request.form.get("LoanAmount")),
            "Loan_Amount_Term": float(request.form.get("Loan_Amount_Term")),
            "Credit_History": int(request.form.get("Credit_History")),
            "Education": request.form.get("Education"),
            "Self_Employed": request.form.get("Self_Employed"),
            "Property_Area": request.form.get("Property_Area")
        }

        
        df = pd.DataFrame([input_data])
        prediction = model.predict(df)[0]
        result = "✅ Loan Approved" if prediction == 1 else "❌ Loan Rejected"
        
        return render_template("index.html", prediction_text=result)
    
    except Exception as e:
        return render_template("index.html", prediction_text=f"Error: Please ensure all fields are filled correctly.")

if __name__ == "__main__":
    app.run(debug=True)