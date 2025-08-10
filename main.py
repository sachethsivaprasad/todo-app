import os
from flask import Flask, render_template, request, redirect, url_for
from pymongo import MongoClient
from bson.objectid import ObjectId
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = os.urandom(24)

# --- MongoDB Connection ---
mongo_uri = os.environ.get('MONGO_URI')
if not mongo_uri:
    raise Exception("FATAL ERROR: MONGO_URI environment variable not set!")

try:
    client = MongoClient(mongo_uri)
    client.admin.command('ismaster')
except Exception as e:
    raise Exception(f"FATAL ERROR: Could not connect to MongoDB. Please check your MONGO_URI. Error: {e}")

db = client.todolist_db
tasks_collection = db.tasks

@app.route('/')
def index():
    """Main page, displays all current tasks from MongoDB."""
    # Fetch all tasks and sort them by their creation time in descending order
    all_tasks = list(tasks_collection.find().sort("_id", -1))
    return render_template('index.html', tasks=all_tasks)

@app.route('/add', methods=('POST',))
def add():
    """Handles adding a new task to the database."""
    task_content = request.form['task']
    if task_content:
        # Insert a new task document into the collection
        tasks_collection.insert_one({
            'task': task_content,
            'completed': False
        })
    return redirect(url_for('index'))

@app.route('/update/<task_id>', methods=('POST',))
def update(task_id):
    """Handles updating a task's completion status."""
    try:
        # Find the task by its unique _id
        task = tasks_collection.find_one({'_id': ObjectId(task_id)})
        if task:
            # Toggle the 'completed' status
            new_status = not task.get('completed', False)
            tasks_collection.update_one(
                {'_id': ObjectId(task_id)},
                {'$set': {'completed': new_status}}
            )
    except Exception as e:
        # Log error or handle it gracefully
        print(f"Error updating task {task_id}: {e}")
    return redirect(url_for('index'))

@app.route('/delete/<task_id>', methods=('POST',))
def delete(task_id):
    """Handles deleting a task from the database."""
    try:
        tasks_collection.delete_one({'_id': ObjectId(task_id)})
    except Exception as e:
        # Log error or handle it gracefully
        print(f"Error deleting task {task_id}: {e}")
    return redirect(url_for('index'))

# --- Main Execution ---
if __name__ == '__main__':
    # Runs the Flask development server.
    # Debug mode will be on, which provides helpful error pages and auto-reloads the server on code changes.
    app.run(debug=True)
