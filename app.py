from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():

    thresholdA = request.form['thresholdA']
    thresholdB = request.form['thresholdB']

    return render_template(
        'result.html',
        thresholdA=thresholdA,
        thresholdB=thresholdB,
        accuracyA="95%",
        accuracyB="97%",
        result="Threshold B is Better"
    )

if __name__ == '__main__':
    app.run(debug=True)