# CodeCraftHub API - Test Cases

Make sure the server is running first:

```
python app.py
```

All commands below assume the API is available at `http://localhost:5000`. Run the tests in order — each one builds on the state left behind by the last.

---

## Test 1: Add a New Course (POST)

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

**Expected Response (201 Created):**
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

---

## Test 2: Get Course Statistics (GET)

```
curl http://localhost:5000/api/courses/stats
```

**Expected Response (200 OK):**
```json
{
  "success": true,
  "stats": {
    "total": 1,
    "by_status": {
      "Not Started": 1,
      "In Progress": 0,
      "Completed": 0
    }
  }
}
```

---

## Test 3: Get All Courses (GET)

```
curl http://localhost:5000/api/courses
```

**Expected Response (200 OK):**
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

---

## Test 4: Get a Specific Course (GET)

```
curl http://localhost:5000/api/courses/1
```

**Expected Response (200 OK):**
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

---

## Test 5: Update Course (PUT)

```
curl -X PUT http://localhost:5000/api/courses/1 \
  -H "Content-Type: application/json" \
  -d '{
    "status": "In Progress"
  }'
```

**Expected Response (200 OK):**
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

---

## Test 6: Delete Course (DELETE)

```
curl -X DELETE http://localhost:5000/api/courses/1
```

**Expected Response (200 OK):**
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

---

## Error Test Cases

### Test 7: Missing Required Fields

```
curl -X POST http://localhost:5000/api/courses \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Incomplete Course"
  }'
```

**Expected Response (400 Bad Request):**
```json
{
  "success": false,
  "error": "Missing required field: description"
}
```

---

### Test 8: Invalid Status Value

```
curl -X POST http://localhost:5000/api/courses \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Test Course",
    "description": "Test",
    "target_date": "2025-12-31",
    "status": "Invalid Status"
  }'
```

**Expected Response (400 Bad Request):**
```json
{
  "success": false,
  "error": "Status must be one of: Not Started, In Progress, Completed"
}
```

---

### Test 9: Course Not Found

```
curl http://localhost:5000/api/courses/999
```

**Expected Response (404 Not Found):**
```json
{
  "success": false,
  "error": "Course not found"
}
```

---

## Suggested Run Order (copy-paste as a full walkthrough)

```
# 1. Add a course
curl -X POST http://localhost:5000/api/courses -H "Content-Type: application/json" -d '{"name": "Python Basics", "description": "Learn Python fundamentals", "target_date": "2025-12-31", "status": "Not Started"}'

# 2. Get course statistics
curl http://localhost:5000/api/courses/stats

# 3. Get all courses
curl http://localhost:5000/api/courses

# 4. Get a single course
curl http://localhost:5000/api/courses/1

# 5. Update the course
curl -X PUT http://localhost:5000/api/courses/1 -H "Content-Type: application/json" -d '{"status": "In Progress"}'

# 6. Delete the course
curl -X DELETE http://localhost:5000/api/courses/1

# 7. Confirm it's gone
curl http://localhost:5000/api/courses

# 8. Trigger the error cases
curl -X POST http://localhost:5000/api/courses -H "Content-Type: application/json" -d '{"name": "Incomplete Course"}'
curl -X POST http://localhost:5000/api/courses -H "Content-Type: application/json" -d '{"name": "Test Course", "description": "Test", "target_date": "2025-12-31", "status": "Invalid Status"}'
curl http://localhost:5000/api/courses/999
```

---

## Notes for Windows / PowerShell users

The `curl` commands above use bash-style line continuations (`\`) and single-quoted JSON, which work as-is in Git Bash, WSL, or macOS/Linux terminals.

In **native PowerShell**, use backticks (`` ` ``) instead of `\`, and double-quote the JSON with escaped inner quotes, e.g.:

```powershell
curl -X POST http://localhost:5000/api/courses `
  -H "Content-Type: application/json" `
  -d '{\"name\": \"Python Basics\", \"description\": \"Learn Python fundamentals\", \"target_date\": \"2025-12-31\", \"status\": \"Not Started\"}'
```

Or simply run the commands from Git Bash, which ships with Git for Windows.
