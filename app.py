from flask import Flask, render_template, request
import pickle
import pandas as pd

app = Flask(__name__)

# Load pipeline
model = pickle.load(open('pipeline.pkl', 'rb'))

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Get inputs
        age = float(request.form['age'])
        bmi = float(request.form['bmi'])
        smoker = request.form['smoker']
        region = request.form['region']
        children = int(request.form['no_of_childern'])
        gender  = request.form['gender']


        # Create dataframe
        input_data = pd.DataFrame({
            'age': [age],
            'bmi': [bmi],
            'smoker': [smoker],
            'region': [region], 
            'no_of_childern':[children],
            'gender':gender
        })

        print("Dtypes:\n", input_data.dtypes)
        print(input_data)

        # Prediction
        prediction = model.predict(input_data)[0]

        return render_template('index.html', prediction_text=f"Estimated Charges: ₹ {round(prediction, 2)}")

    except Exception as e:
        return render_template('index.html', prediction_text=f"Error: {str(e)}")

if __name__ == "__main__":
    app.run(debug=True)