from flask import Flask, jsonify, request

app = Flask(__name__)

tasks = []

# CREATE


@app.route("/tasks", methods=["POST"])
def create_task():
    data = request.get_json()

    task = {
        "id": len(tasks) + 1,
        "title": data["title"],
        "completed": False
    }

    tasks.append(task)
    return jsonify(task), 201


# READ
@app.route("/tasks", methods=["GET"])
def get_tasks():
    return jsonify(tasks)


# UPDATE
@app.route("/tasks/<int:id>", methods=["PATCH"])
def update_task(id):

    data = request.get_json()

    for task in tasks:
        if task["id"] == id:
            task["title"] = data.get("title", task["title"])
            task["completed"] = data.get("completed", task["completed"])

            return jsonify(task)

    return {"error": "Task not found"}, 404


# DELETE
@app.route("/tasks/<int:id>", methods=["DELETE"])
def delete_task(id):

    for task in tasks:
        if task["id"] == id:
            tasks.remove(task)
            return {"message": "Task deleted"}

    return {"error": "Task not found"}, 404
