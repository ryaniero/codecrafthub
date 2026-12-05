# CodeCraftHub API

A simple REST API for tracking programming courses you're learning — what you're studying, your target completion date, and whether you're **Not Started**, **In Progress**, or **Completed**.

This project is a great starting point if you're learning how REST APIs work. It's built with [Flask](https://flask.palletsprojects.com/) (a lightweight Python web framework) and stores data in a plain JSON file, so there's no database to install or configure.

---

## Table of Contents

1. [Project Overview](#project-overview)
2. [Features](#features)
3. [Installation](#installation)
4. [Running the Application](#running-the-application)
5. [API Endpoints](#api-endpoints)
6. [Testing](#testing)
7. [Troubleshooting](#troubleshooting)
8. [Project Structure](#project-structure)

---

## Project Overview

CodeCraftHub API lets you manage a list of "courses" — anything you're learning, with a name, a description, a target completion date, and a status. It exposes standard REST endpoints so you can **C**reate, **R**ead, **U**pdate, and **D**elete courses (this is often called **CRUD**).

If you're new to REST APIs, here's the short version: a REST API lets different programs talk to each other over HTTP, using the same verbs your browser already uses (`GET` to fetch data, `POST` to create it, `PUT` to update it, `DELETE` to remove it). This project is a hands-on way to see all four in action.

All data is stored in a file called `courses.json`, which the app creates automatically the first time it runs — there's nothing to set up in advance.

---

## Features

- **Full CRUD support** — create, read, update, and delete courses
- **JSON file storage** — no database setup required; data lives in `courses.json`
- **Automatic ID generation** — each new course gets a unique, auto-incrementing `id`
- **Input validation** — required fields, valid `status` values, and correctly formatted dates are all checked before saving
- **Consistent JSON responses** — every response includes a `success` flag so it's easy to tell if a request worked
- **Clear error messages** — missing fields, invalid data, and "not found" cases all return helpful, specific error text
- **Beginner-friendly code** — the source is commented to explain what each part does

---

## Installation

### Prerequisites

- [Python 3.8 or later](https://www.python.org/downloads/) installed on your machine
- `pip` (comes bundled with Python)

You can check both are installed by running:

```
python --version
pip --version
```

### Step-by-step setup

1. **Clone or download the project**

   If you're using Git:
   ```
   git clone <repository-url>
   cd codecrafthub
   ```
   Or simply download the project files into a folder on your computer.

2. **(Recommended) Create a virtual environment**

   A virtual environment keeps this project's dependencies separate from other Python projects on your machine.
   ```
   python -m venv venv
   ```
   Activate it:
   - **Windows (PowerShell):** `venv\Scripts\Activate.ps1`
   - **Windows (Command Prompt):** `venv\Scripts\activate.bat`
   - **macOS/Linux:** `source venv/bin/activate`

3. **Install Python dependencies**

   ```
   pip install -r requirements.txt
   ```

   This installs Flask and Werkzeug (the library Flask is built on), at the versions listed in `requirements.txt`.

That's it — you're ready to run the app.

---

## Running the Application

Start the server with:

```
python app.py
```

You should see output similar to:

```
CodeCraftHub API is starting...
Data will be stored in: C:\path\to\your\project\courses.json
API will be available at: http://localhost:5000
```

The API is now running at **http://localhost:5000**, and only your own computer can reach it. Leave this terminal window open while you use the API — closing it stops the server.

To stop the server at any time, press `Ctrl+C` in the terminal.

> **Note:** The app runs with `debug=True`, which is convenient for learning and development (you get detailed error pages and the server auto-reloads when you edit `app.py`). Don't use `debug=True` in a real production deployment.

---

## API Endpoints

All endpoints are prefixed with `/api/courses`. Every response is JSON and includes a `"success"` field (`true` or `false`) so your code can quickly check whether the request worked.

A course object looks like this:

```json
{
  "id": 1,
  "name": "Python Basics",
  "description": "Learn Python fundamentals",
  "target_date": "2025-12-31",
  "status": "Not Started",
  "created_at": "2025-11-04 10:30:00"
}
```

| Field | Type | Description |
|---|---|---|
| `id` | integer | Auto-generated, starts at 1 |
| `name` | string | Required |
| `description` | string | Required |
| `target_date` | string | Required, format `YYYY-MM-DD` |
| `status` | string | Required, must be `"Not Started"`, `"In Progress"`, or `"Completed"` |
| `created_at` | string | Auto-generated timestamp |

### 1. Add a Course

`POST /api/courses`

Create a new course. `name`, `description`, `target_date`, and `status` are all required.

**Request body:**
```json
{
  "name": "Python Basics",
  "description": "Learn Python fundamentals",
  "target_date": "2025-12-31",
  "status": "Not Started"
}
```

```
curl -X POST http://localhost:5000/api/courses \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Python Basics",
    "description": "Learn Python fundamentals",
    "target_date": "2025-12-31",
    "status": "Not Started"
  }'
```

**Response — `201 Created`**
```json
{
  "success": true,
  "message": "Course added successfully",
  "course": {
    "id": 1,
    "name": "Python Basics",
    "description": "Learn Python fundamentals",
    "target_date": "2025-12-31",
    "status": "Not Started",
    "created_at": "2025-11-04 10:30:00"
  }
}
```

**If a required field is missing — `400 Bad Request`**
```json
{
  "success": false,
  "error": "Missing required field: description"
}
```

### 2. Get All Courses

`GET /api/courses`

```
curl http://localhost:5000/api/courses
```

**Response — `200 OK`**
```json
{
  "success": true,
  "count": 1,
  "courses": [
    {
      "id": 1,
      "name": "Python Basics",
      "description": "Learn Python fundamentals",
      "target_date": "2025-12-31",
      "status": "Not Started",
      "created_at": "2025-11-04 10:30:00"
    }
  ]
}
```

### 3. Get Specific Course

`GET /api/courses/<id>`

```
curl http://localhost:5000/api/courses/1
```

**Response — `200 OK`**
```json
{
  "success": true,
  "course": {
    "id": 1,
    "name": "Python Basics",
    "description": "Learn Python fundamentals",
    "target_date": "2025-12-31",
    "status": "Not Started",
    "created_at": "2025-11-04 10:30:00"
  }
}
```

**If the course doesn't exist — `404 Not Found`**
```json
{
  "success": false,
  "error": "Course not found"
}
```

### 4. Update Course

`PUT /api/courses/<id>`

Update an existing course. All fields are optional — only include the ones you want to change.

**Request body (all fields optional):**
```json
{
  "status": "In Progress"
}
```

```
curl -X PUT http://localhost:5000/api/courses/1 \
  -H "Content-Type: application/json" \
  -d '{
    "status": "In Progress"
  }'
```

**Response — `200 OK`**
```json
{
  "success": true,
  "message": "Course updated successfully",
  "course": {
    "id": 1,
    "name": "Python Basics",
    "description": "Learn Python fundamentals",
    "target_date": "2025-12-31",
    "status": "In Progress",
    "created_at": "2025-11-04 10:30:00"
  }
}
```

### 5. Delete Course

`DELETE /api/courses/<id>`

Delete a course by its `id`.

```
curl -X DELETE http://localhost:5000/api/courses/1
```

**Response — `200 OK`**
```json
{
  "success": true,
  "message": "Course deleted successfully",
  "deleted_course": {
    "id": 1,
    "name": "Python Basics",
    "description": "Learn Python fundamentals",
    "target_date": "2025-12-31",
    "status": "In Progress",
    "created_at": "2025-11-04 10:30:00"
  }
}
```

### 6. Get Course Statistics

`GET /api/courses/stats`

Get the total number of courses and a breakdown by status.

```
curl http://localhost:5000/api/courses/stats
```

**Response — `200 OK`**
```json
{
  "success": true,
  "stats": {
    "total": 3,
    "by_status": {
      "Not Started": 1,
      "In Progress": 1,
      "Completed": 1
    }
  }
}
```

### Common error responses

| Scenario | Status Code | Example `error` message |
|---|---|---|
| Missing required field | 400 | `"Missing required field: description"` |
| Invalid `status` value | 400 | `"Status must be one of: Not Started, In Progress, Completed"` |
| Invalid `target_date` format | 400 | `"target_date must be in YYYY-MM-DD format"` |
| Request body isn't valid JSON | 400 | `"Request body must be valid JSON"` |
| Request body isn't a JSON object | 400 | `"Request body must be a JSON object"` |
| `name` or `description` is blank or not text on update | 400 | `"name must be a non-empty string"` |
| `courses.json` is damaged | 500 | `"courses.json is not valid JSON"` |
| Course doesn't exist | 404 | `"Course not found"` |
| Unknown route | 404 | `"Endpoint not found"` |
| Something went wrong on the server | 500 | `"Internal server error"` |

---

## Testing

Use the provided `curl` commands or import the Postman collection to test all endpoints.

- **curl:** every endpoint has copy-paste `curl` commands with expected responses in [`API_TESTS.md`](API_TESTS.md). Start the server (`python app.py`), then run each command in a separate terminal window.
- **Postman:** import [`CodeCraftHub.postman_collection.json`](CodeCraftHub.postman_collection.json) into [Postman](https://www.postman.com/) (File → Import) to get a ready-made request for every endpoint, including the error scenarios.

---

## Troubleshooting

**Problem:** `"Module not found: flask"`
**Solution:** Run `pip install -r requirements.txt`

**Problem:** `"Port already in use"`
**Solution:** Stop other applications using port 5000, or change the port in `app.py`

**Problem:** `"courses.json is not valid JSON"`
**Solution:** Fix the file by hand. If you don't need the data, delete it and the app will create a new empty one

---

## Project Structure

```
codecrafthub/
├── app.py                               # Main Flask application
├── courses.json                         # Data storage (auto-created)
├── requirements.txt                     # Dependencies
├── README.md                            # This file
├── API_TESTS.md                         # curl test cases
├── CodeCraftHub.postman_collection.json # Postman requests
└── .gitignore                           # Files Git should not track
```
