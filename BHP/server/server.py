import sys
import os
sys.path.append(os.path.dirname(__file__))

from flask import Flask, request, jsonify
from flask_cors import CORS
import util

app = Flask(__name__)
CORS(app)   # ✅ simple & correct

@app.route('/get_location_names', methods=['GET'])
def get_location_names():
    return jsonify({
        'locations': util.get_location_names()
    })

@app.route('/predict_home_price', methods=['POST'])
def predict_home_price():
    data = request.get_json()

    # ✅ keys JS se match
    location = data['location']
    sqft = float(data['sqft'])
    bhk = int(data['bhk'])
    bath = int(data['bath'])

    # ✅ util argument order FIXED
    estimated_price = util.get_estimated_price(
        location, sqft, bhk, bath
    )

    return jsonify({
        'estimated_price': estimated_price
    })

if __name__ == "__main__":
    util.load_saved_artifacts()
    print("Starting python flask server for Home Price Prediction")
    app.run(debug=True)
