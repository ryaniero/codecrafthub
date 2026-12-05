from flask import Flask, jsonify, request
import json
import os
from datetime import datetime

app = Flask(__name__)

# Configuration
DATA_FILE = 'courses.json'
VALID_STATUSES = ['Not Started', 'In Progress', 'Completed']

# Raised when courses.json can't be read or doesn't hold a list of courses
class DataFileError(Exception):
    pass

# Helper function to load courses from JSON file
# We raise an error for a damaged file instead of returning an empty list,
# because saving after an "empty" read would overwrite the existing data.
def load_courses():
    try:
        if not os.path.exists(DATA_FILE):
            with open(DATA_FILE, 'w') as f:
                json.dump([], f)
            return []

        with open(DATA_FILE, 'r') as f:
            courses = json.load(f)
    except OSError:
        raise DataFileError('Failed to access courses.json')
    except ValueError:
        raise DataFileError('courses.json is not valid JSON')

    if not isinstance(courses, list):
        raise DataFileError('courses.json must contain a list of courses')
    return courses

# Helper function to save courses to JSON file
def save_courses(courses):
    try:
        with open(DATA_FILE, 'w') as f:
            json.dump(courses, f, indent=2)
        return True
    except OSError:
        return False

# Get next available ID
def get_next_id(courses):
    if not courses:
        return 1
    return max(course['id'] for course in courses) + 1

# Validate that a date string is in YYYY-MM-DD format
def is_valid_date(date_string):
    try:
        datetime.strptime(date_string, '%Y-%m-%d')
        return True
    except (ValueError, TypeError):
        return False

# Check that a value is text with something other than spaces in it
def is_non_empty_string(value):
    return isinstance(value, str) and value.strip() != ''

# GET all courses
@app.route('/api/courses', methods=['GET'])
def get_all_courses():
    courses = load_courses()
    return jsonify({
        'success': True,
        'count': len(courses),
        'courses': courses
    }), 200

# GET course statistics
@app.route('/api/courses/stats', methods=['GET'])
def get_course_stats():
    courses = load_courses()

    by_status = {status: 0 for status in VALID_STATUSES}
    for course in courses:
        if course['status'] in by_status:
            by_status[course['status']] += 1

    return jsonify({
        'success': True,
        'stats': {
            'total': len(courses),
            'by_status': by_status
        }
    }), 200

# GET specific course
@app.route('/api/courses/<int:course_id>', methods=['GET'])
def get_course(course_id):
    courses = load_courses()
    course = next((c for c in courses if c['id'] == course_id), None)

    if course:
        return jsonify({'success': True, 'course': course}), 200
    return jsonify({'success': False, 'error': 'Course not found'}), 404

# POST new course
@app.route('/api/courses', methods=['POST'])
def add_course():
    data = request.get_json(silent=True)

    if data is None:
        return jsonify({
            'success': False,
            'error': 'Request body must be valid JSON'
        }), 400

    # The body must be an object like {...}, not a number, string or list
    if not isinstance(data, dict):
        return jsonify({
            'success': False,
            'error': 'Request body must be a JSON object'
        }), 400

    # Validate required fields
    required_fields = ['name', 'description', 'target_date', 'status']
    for field in required_fields:
        if data.get(field) is None or not str(data[field]).strip():
            return jsonify({
                'success': False,
                'error': f'Missing required field: {field}'
            }), 400

    # name and description must be text
    for field in ['name', 'description']:
        if not is_non_empty_string(data[field]):
            return jsonify({
                'success': False,
                'error': f'{field} must be a non-empty string'
            }), 400

    # Validate target_date format
    if not is_valid_date(data['target_date']):
        return jsonify({
            'success': False,
            'error': 'target_date must be in YYYY-MM-DD format'
        }), 400

    # Validate status
    if data['status'] not in VALID_STATUSES:
        return jsonify({
            'success': False,
            'error': f'Status must be one of: {", ".join(VALID_STATUSES)}'
        }), 400

    courses = load_courses()

    new_course = {
        'id': get_next_id(courses),
        'name': data['name'],
        'description': data['description'],
        'target_date': data['target_date'],
        'status': data['status'],
        'created_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    }

    courses.append(new_course)

    if not save_courses(courses):
        return jsonify({
            'success': False,
            'error': 'Failed to save course to courses.json'
        }), 500

    return jsonify({
        'success': True,
        'message': 'Course added successfully',
        'course': new_course
    }), 201

# PUT update course
@app.route('/api/courses/<int:course_id>', methods=['PUT'])
def update_course(course_id):
    data = request.get_json(silent=True)

    if data is None:
        return jsonify({
            'success': False,
            'error': 'Request body must be valid JSON'
        }), 400

    # The body must be an object like {...}, not a number, string or list
    if not isinstance(data, dict):
        return jsonify({
            'success': False,
            'error': 'Request body must be a JSON object'
        }), 400

    courses = load_courses()

    course_index = next((i for i, c in enumerate(courses) if c['id'] == course_id), None)

    if course_index is None:
        return jsonify({'success': False, 'error': 'Course not found'}), 404

    # name and description can't be blanked out if provided
    for field in ['name', 'description']:
        if field in data and not is_non_empty_string(data[field]):
            return jsonify({
                'success': False,
                'error': f'{field} must be a non-empty string'
            }), 400

    # Validate target_date format if provided
    if 'target_date' in data and not is_valid_date(data['target_date']):
        return jsonify({
            'success': False,
            'error': 'target_date must be in YYYY-MM-DD format'
        }), 400

    # Validate status if provided
    if 'status' in data and data['status'] not in VALID_STATUSES:
        return jsonify({
            'success': False,
            'error': f'Status must be one of: {", ".join(VALID_STATUSES)}'
        }), 400

    # Update fields if provided
    course = courses[course_index]
    if 'name' in data:
        course['name'] = data['name']
    if 'description' in data:
        course['description'] = data['description']
    if 'target_date' in data:
        course['target_date'] = data['target_date']
    if 'status' in data:
        course['status'] = data['status']

    if not save_courses(courses):
        return jsonify({
            'success': False,
            'error': 'Failed to save course to courses.json'
        }), 500

    return jsonify({
        'success': True,
        'message': 'Course updated successfully',
        'course': course
    }), 200

# DELETE course
@app.route('/api/courses/<int:course_id>', methods=['DELETE'])
def delete_course(course_id):
    courses = load_courses()
    course_index = next((i for i, c in enumerate(courses) if c['id'] == course_id), None)

    if course_index is None:
        return jsonify({'success': False, 'error': 'Course not found'}), 404

    deleted_course = courses.pop(course_index)

    if not save_courses(courses):
        return jsonify({
            'success': False,
            'error': 'Failed to save changes to courses.json'
        }), 500

    return jsonify({
        'success': True,
        'message': 'Course deleted successfully',
        'deleted_course': deleted_course
    }), 200

# Handle problems reading courses.json
@app.errorhandler(DataFileError)
def handle_data_file_error(e):
    return jsonify({'success': False, 'error': str(e)}), 500

# Handle 404 errors for unknown routes
@app.errorhandler(404)
def handle_404(e):
    return jsonify({'success': False, 'error': 'Endpoint not found'}), 404

# Handle 500 errors
@app.errorhandler(500)
def handle_500(e):
    return jsonify({'success': False, 'error': 'Internal server error'}), 500

if __name__ == '__main__':
    print("CodeCraftHub API is starting...")
    print(f"Data will be stored in: {os.path.abspath(DATA_FILE)}")
    print("API will be available at: http://localhost:5000")
    # 127.0.0.1 keeps the server (and its debugger) reachable only from this computer
    app.run(debug=True, host='127.0.0.1', port=5000)
