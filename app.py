from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, timezone


app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///task.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)


class Task(db.Model):
    id =  db.Column(db.Integer, primary_key=True)
    task = db.Column(db.String(200), nullable=False)
    assigned = db.Column(db.String(100), nullable=False)
    completed = db.Column(db.Boolean, default=False, nullable=False)
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)

    def to_dict(self):
        return {
            'id': self.id,
            'task': self.task,
            'assigned' : self.assigned,
            'completed' : self.completed,
            'created_at' : self.created_at.isoformat() if self.created_at else None
        }

@app.route('/')
def welcome():
    return 'Welcome to my TaskRabbit'

@app.route('/tasks', methods=['GET'])
def get_tasks():
    data = Task.query.all()
    return jsonify([task.to_dict() for task in data])

@app.route('/tasks', methods=['POST'])
def add_task():
    data = request.get_json()

    if 'task' not in data or 'assigned' not in data:
        return jsonify({"Error" : "Missing required fields"}), 400

    if not data['task'] or not data['assigned']:
        return jsonify({"Error": "Fields cannot be empty"}), 400

    new_task = Task(
        task = data['task'],
        assigned = data['assigned']
    )

    db.session.commit()
    return jsonify(new_task.to_dict()), 201


@app.route('/tasks/<int:task_id>', methods=['GET'])
def get_task(task_id):
    task = Task.query.get(task_id)

    if task:
        return jsonify(task.to_dict()), 200
    else:
        return jsonify({'Error': f'Task with ID:{task_id} does not exist.'}), 404

@app.route('/tasks/completed', methods=['GET'])
def get_completed_tasks():
    complete_tasks = Task.query.filter(Task.completed == True).all()
    return jsonify([task.to_dict() for task in complete_tasks]), 200

@app.route('/tasks/incomplete', methods=['GET'])
def get_incomplete_tasks():
    incomplete_tasks = Task.query.filter(Task.completed == False).all()
    return jsonify([task.to_dict() for task in incomplete_tasks]), 200

@app.route('/tasks/<int:task_id>/toggle', methods=['PATCH'])
def toggle_tasks(task_id):
    task = Task.query.get(task_id)
    if not task:
        return jsonify({'Error': f'Task for task ID: {task_id} not found.'}), 404

    task.completed = not task.completed

    db.session.commit()
    return jsonify(task.to_dict()), 200

@app.route('/tasks/search', methods=['GET'])
def search_for_tasks():
    keyword = request.args.get('q')
    if not keyword:
        return jsonify({"Error": "No keyword provided for search."}), 400
    matching_tasks = Task.query.filter(Task.task.like(f'%{keyword}%')).all()

    return jsonify([task.to_dict() for task in matching_tasks]), 200

@app.route('/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    task = Task.query.get(task_id)
    if task:
        db.session.delete(task)
        db.session.commit()
        return jsonify({"Success" : "Task deleted"}), 204
    else:
        return jsonify({"Error" : f"{task_id} does not exist."}), 404
@app.route('/tasks/<int:task_id>', methods=['PUT'])
def update_task(task_id):
    data = request.get_json()
    task = Task.query.get(task_id)
    if task:
        if 'task' in data:
            task.task = data['task']
        if 'assigned' in data:
            task.assigned = data['assigned']
        if 'completed' in data:
            task.completed = data['completed']

        db.session.commit()
        return jsonify(task.to_dict()), 200
    else:
        return jsonify({"Error" : f"{task_id} not found."}), 404


if __name__ == '__main__':
    with app.app_context():
        db.create_all()

    app.run(debug=True)

