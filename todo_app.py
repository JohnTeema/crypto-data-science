from flask import Flask, jsonify, request
import sqlite3
from datetime import datetime

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect('todo.db')
    conn.execute("""
        CREATE TABLE IF NOT EXISTS todos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            completed BOOLEAN DEFAULT 0,
            created_at TEXT
        )
    """)
    conn.commit()
    conn.close()
    print("Database ready!")

# Initialize database when app starts
init_db()

@app.route('/tasks', methods=['GET'])
def get_tasks():
    conn = sqlite3.connect('todo.db')
    cursor = conn.execute("SELECT * FROM todos")
    tasks = cursor.fetchall()
    conn.close()
    
    task_list = []
    for task in tasks:
        task_list.append({
            'id': task[0],
            'title': task[1],
            'description': task[2],
            'completed': bool(task[3]),
            'created_at': task[4]
        })
    
    return jsonify({
        'status': 'success',
        'total_tasks': len(task_list),
        'tasks': task_list
    })

@app.route('/tasks', methods=['POST'])
def create_task():
    data = request.get_json()
    
    title = data.get('title')
    description = data.get('description', '')
    
    if not title:
        return jsonify({
            'status': 'error',
            'message': 'Title is required!'
        }), 400
    
    conn = sqlite3.connect('todo.db')
    conn.execute("""
        INSERT INTO todos (title, description, completed, created_at)
        VALUES (?, ?, 0, ?)
    """, (title, description, datetime.now().strftime('%Y-%m-%d %H:%M:%S')))
    conn.commit()
    conn.close()
    
    return jsonify({
        'status': 'success',
        'message': 'Task created successfully!'
    }), 201

@app.route('/tasks/<int:task_id>', methods=['PUT'])
def update_task(task_id):
    data = request.get_json()
    completed = data.get('completed', False)
    
    conn = sqlite3.connect('todo.db')
    conn.execute("""
        UPDATE todos 
        SET completed = ?
        WHERE id = ?
    """, (completed, task_id))
    conn.commit()
    conn.close()
    
    return jsonify({
        'status': 'success',
        'message': f'Task {task_id} updated successfully!'
    })

@app.route('/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    conn = sqlite3.connect('todo.db')
    conn.execute("DELETE FROM todos WHERE id = ?", (task_id,))
    conn.commit()
    conn.close()
    
    return jsonify({
        'status': 'success',
        'message': f'Task {task_id} deleted successfully!'
    })

if __name__ == '__main__':
    app.run(debug=True)