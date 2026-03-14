from flask import Flask, jsonify, request
app = Flask(__name__)

# in-memory Event class and storage


class Event:
    def __init__(self, id, title):
        self.id = id
        self.title = title

    def to_dict(self):
        return {"id": self.id, "title": self.title}


# simulated db
events = [
    Event(1, "Tech Meetup"),
    Event(2, "Python Workshop")
]

# read events-GET /events


@app.route('/events/<int:event_id>', methods=['GET'])
def get_events(event_id):
    event = next((event for event in events if event.id == event_id), None)
    if not event:
        return jsonify({"error": "Event not found"}), 404
    return jsonify(event.to_dict())

# create event-POST /events


@app.route('/events', methods=['POST'])
def create_event():
    data = request.get_json()
    new_id = max(event.id for event in events) + 1 if events else 1
    new_event = Event(new_id, data['title'])
    events.append(new_event)
    return jsonify(new_event.to_dict()), 201

# update event-PUT /events/<id>


@app.route('/events/<int:event_id>', methods=['PATCH'])
def update_event(event_id):
    data = request.get_json()
    event = next((event for event in events if event.id == event_id), None)
    if not event:
        return jsonify({"error": "Event not found"}), 404
    if 'title' in data:
        event.title = data['title']
    return jsonify(event.to_dict())
# delete event-DELETE /events/<id>


@app.route('/events/<int:event_id>', methods=['DELETE'])
def delete_event(event_id):
    global events
    event = next((event for event in events if event.id == event_id), None)
    if not event:
        return jsonify({"error": "Event not found"}), 404
    events = [e for e in events if e.id != event_id]
    return jsonify({"message": "Event deleted"})


if __name__ == '__main__':
    app.run(debug=True)
