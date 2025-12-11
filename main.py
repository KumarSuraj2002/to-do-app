import os
from flask import Flask, request, jsonify, send_file

app = Flask(__name__)

# In-memory database for to-do items
todos = []

@app.route("/")
def index():
    return send_file('src/index.html')

@app.route('/todos', methods=['GET'])
def get_todos():
    return jsonify(todos)

@app.route('/todos', methods=['POST'])
def add_todo():
    data = request.json
    todo = data.get('todo')
    datetime = data.get('datetime')
    if todo and datetime:
        todos.append({'task': todo, 'datetime': datetime, 'completed': False})
        return jsonify({'status': 'success'})
    return jsonify({'status': 'error', 'message': 'Todo or datetime not provided'})

@app.route('/todos/<int:todo_id>', methods=['DELETE'])
def delete_todo(todo_id):
    if 0 <= todo_id < len(todos):
        todos.pop(todo_id)
        return jsonify({'status': 'success'})
    return jsonify({'status': 'error', 'message': 'Todo not found'})

@app.route('/todos/<int:todo_id>/complete', methods=['PUT'])
def complete_todo(todo_id):
    if 0 <= todo_id < len(todos):
        todos[todo_id]['completed'] = not todos[todo_id].get('completed', False)
        return jsonify({'status': 'success'})
    return jsonify({'status': 'error', 'message': 'Todo not found'})

def main():
    app.run(port=int(os.environ.get('PORT', 80)))

if __name__ == "__main__":
    main()
