from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS


app = Flask(__name__, static_folder='./client', static_url_path='/client')
CORS(app)

# Create a list called 'events' with a couple of sample event dictionaries
# Each dictionary should have an 'id' and a 'title'
events = [
    {
        "id": 1,
        "title": "Gala Dinner"
    },
    {
        "id": 2,
        "title": "Graduation Dinner"
    },
    {
        "id": 3,
        "title": "Test Data"
    }
]


@app.route('/', methods=["GET"])
def welcome():
    return jsonify({"message": "Welcome to events page"}), 200
#Create a route for "/"
# This route should return a JSON welcome message

#GET route for "/events"
# This route should return the full list of events as JSON
@app.route('/events', methods=["GET"])
def get_events():
    return jsonify(events), 200
#POST route for events
# 1. Get the JSON data from the request
# 2. Validate that "title" is provided
# 3. Create a new event with a unique ID and the provided title
# 4. Add the new event to the events list
# 5. Return the new event with status code 201
@app.route('/events', methods=["POST"])
def add_event():
    data = request.get_json()
    if not data or "title" not in data:
        return jsonify({"error": "Bad request"}), 400
    new_event_id = max((e["id"] for e in events), default=0) + 1
    new_event = {"id": new_event_id, "title": data["title"]}
    events.append(new_event)
    return jsonify(new_event), 201

@app.route('/client')
def client():
    return send_from_directory(app.static_folder, "index.html")


if __name__ == "__main__":
    app.run(debug=True)
    
