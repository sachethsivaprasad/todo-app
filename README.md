# Todo App

A clean, minimal todo list application built with Flask and MongoDB, inspired by Google Tasks.

## Features

- Add, complete, and delete tasks
- Clean, minimal design
- Fast and lightweight
- Persistent storage with MongoDB

## Setup

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Set up MongoDB:**
   - Create a MongoDB Atlas account or use a local MongoDB instance
   - Get your connection string

3. **Environment variables:**
   Create a `.env` file in the project root:
   ```
   MONGO_URI=your_mongodb_connection_string_here
   SECRET_KEY=your_secret_key_here
   ```

4. **Run the application:**
   ```bash
   python main.py
   ```

5. **Open your browser:**
   Navigate to `http://localhost:5000`

## Usage

- **Add a task:** Type in the input field and click "Add"
- **Complete a task:** Click the circular checkbox next to the task
- **Delete a task:** Hover over a task and click the "×" button

## Technologies

- **Backend:** Flask (Python)
- **Database:** MongoDB with PyMongo
- **Frontend:** HTML, CSS