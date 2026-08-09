from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

emergency_status = {
    'active': False,
    'police_response': None
}

# Location storage
locations = {
    'driver': {'lat': None, 'lng': None},
    'police': {'lat': None, 'lng': None}
}

@app.route("/driver")
def driver_home():
    return render_template("driver/home.html")

@app.route("/driver/emergency")
def driver_emergency():
    return render_template("driver/emergency.html")

@app.route("/driver/navigation")
def driver_navigation():
    return render_template("driver/navigation.html")

@app.route("/driver/feedback")
def driver_feedback():
    return render_template("driver/feedback.html")

@app.route("/police")
def police_home():
    return render_template("police/home.html")

@app.route("/police/emergency")
def police_emergency():
    return render_template("police/emergency.html")

@app.route("/police/navigation")
def police_navigation():
    return render_template("police/navigation.html")

@app.route("/police/feedback")
def police_feedback():
    return render_template("police/feedback.html")

@app.route("/send_emergency", methods=["POST"])
def send_emergency():
    emergency_status['active'] = True
    emergency_status['police_response'] = None
    return jsonify({'status': 'Emergency sent!'})

@app.route("/check_emergency")
def check_emergency():
    return jsonify(emergency_status)

@app.route("/police_response", methods=["POST"])
def police_response():
    data = request.get_json()
    emergency_status['police_response'] = data['response']
    return jsonify({'status': 'Response received!'})

@app.route("/check_response")
def check_response():
    return jsonify({'police_response': emergency_status['police_response']})

@app.route("/esp_check")
def esp_check():
    return jsonify({'police_response': emergency_status['police_response']})

# NEW - Update driver location
@app.route("/update_driver_location", methods=["POST"])
def update_driver_location():
    data = request.get_json()
    locations['driver']['lat'] = data['lat']
    locations['driver']['lng'] = data['lng']
    return jsonify({'status': 'Driver location updated!'})

# NEW - Update police location
@app.route("/update_police_location", methods=["POST"])
def update_police_location():
    data = request.get_json()
    locations['police']['lat'] = data['lat']
    locations['police']['lng'] = data['lng']
    return jsonify({'status': 'Police location updated!'})

# NEW - Get driver location (for police app)
@app.route("/get_driver_location")
def get_driver_location():
    return jsonify(locations['driver'])

# NEW - Get police location (for driver app)
@app.route("/get_police_location")
def get_police_location():
    return jsonify(locations['police'])

@app.route("/")
def index():
    return render_template("driver/home.html")

app.run(debug=True, host='0.0.0.0')

#http://127.0.0.1:5000/driver
#http://127.0.0.1:5000/police

