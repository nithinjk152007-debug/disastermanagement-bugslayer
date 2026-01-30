from flask import Flask, render_template, request, jsonify
import random

app = Flask(__name__)

# Sample rescue teams
teams = [
    {"id": 1, "name": "Team Alpha", "location": "Zone A", "capacity": 10},
    {"id": 2, "name": "Team Bravo", "location": "Zone B", "capacity": 8},
    {"id": 3, "name": "Team Charlie", "location": "Zone C", "capacity": 12},
]

# Sample resources
resources = [
    {"id": 1, "name": "Ambulance", "quantity": 5},
    {"id": 2, "name": "Water", "quantity": 100},
    {"id": 3, "name": "Food", "quantity": 200},
]

# Simulate disaster incidents
incidents = [
    {"id": 1, "location": "Zone A", "severity": 7, "people": 30},
    {"id": 2, "location": "Zone B", "severity": 5, "people": 20},
    {"id": 3, "location": "Zone C", "severity": 9, "people": 50},
]

@app.route('/')
def index():
    return render_template('index.html', teams=teams, resources=resources, incidents=incidents)

@app.route('/allocate', methods=['POST'])
def allocate():
    data = request.json
    incident_id = int(data.get('incident_id'))
    incident = next(i for i in incidents if i['id'] == incident_id)

    # Simple AI logic: allocate best team based on severity & capacity
    best_team = max(teams, key=lambda t: (t['capacity'] - abs(t['capacity'] - incident['people'])))
    
    # Resource allocation based on severity
    water_needed = incident['severity'] * 10
    food_needed = incident['severity'] * 15
    ambulance_needed = 1 if incident['severity'] > 6 else 0

    response = {
        "team": best_team,
        "resources": {
            "water": water_needed,
            "food": food_needed,
            "ambulance": ambulance_needed
        },
        "message": f"Allocated {best_team['name']} to {incident['location']}."
    }

    return jsonify(response)

if __name__ == '__main__':
    app.run(debug=True)
