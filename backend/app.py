from flask import Flask, jsonify, request
from flask_cors import CORS
import db

app = Flask(__name__)
CORS(app)

def _error(message="Not found", code=404):
    return jsonify({"error": message}), code

@app.route("/students")
def get_students():
    try:
        students = db.get_all_students()
        return jsonify(students), 200
    except Exception as e:
        print(f"Error fetching students: {e}")
        return _error(str(e), 500)

@app.route("/students", methods=["POST"])
def create_student():
    try:
        data = request.json
        if not data:
            return _error("Request body is empty", 400)
        
        name = data.get("name")
        course = data.get("course")
        mark_raw = data.get("mark")

        # 验证姓名和课程
        if not name or not isinstance(name, str) or not name.strip():
            return _error("Name is required and must be a non-empty string", 400)
        if not course or not isinstance(course, str) or not course.strip():
            return _error("Course is required and must be a non-empty string", 400)
        
        # 验证分数
        mark = 0
        if mark_raw is not None:
            if isinstance(mark_raw, bool):
                return _error("Mark must be a number", 400)
            try:
                mark = int(mark_raw)
            except (ValueError, TypeError):
                return _error("Mark must be an integer", 400)
            
            if mark < 0 or mark > 100:
                return _error("Mark must be between 0 and 100", 400)

        new_student = db.insert_student(name.strip(), course.strip(), mark)
        return jsonify(new_student), 200
    
    except Exception as e:
        print(f"Error creating student: {e}")
        return _error(str(e), 500)

@app.route("/students/<int:student_id>", methods=["PUT"])
def update_student(student_id):
    try:
        # 1. 检查是否存在
        existing_student = db.get_student_by_id(student_id)
        if not existing_student:
            return _error("Student not found", 404)
        
        data = request.json
        if not data:
            return _error("Request body is empty", 400)

        # 2. 获取新值或保留旧值
        name = data.get('name', existing_student['name'])
        course = data.get('course', existing_student['course'])
        mark_raw = data.get('mark', existing_student['mark'])

        # 3. 验证
        if not isinstance(name, str) or not name.strip():
            return _error("Name must be a non-empty string", 400)
        if not isinstance(course, str) or not course.strip():
            return _error("Course must be a non-empty string", 400)
        
        mark = mark_raw
        if mark_raw is not None:
            if isinstance(mark_raw, bool):
                return _error("Mark must be a number", 400)
            try:
                mark = int(mark_raw)
            except (ValueError, TypeError):
                return _error("Mark must be an integer", 400)
            if mark < 0 or mark > 100:
                return _error("Mark must be between 0 and 100", 400)

        # 4. 更新数据库 (注意：这里变量名不能叫 update_student)
        result = db.update_student(student_id, name.strip(), course.strip(), mark)
        
        # 如果 db.update_student 失败返回 None (取决于 db.py 实现，通常不会，但做个保护)
        if result is None:
            return _error("Failed to update student", 500)
            
        return jsonify(result), 200

    except Exception as e:
        print(f"Error updating student: {e}")
        return _error(str(e), 500)

@app.route("/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):
    try:
        # 1. 先检查是否存在 (题目要求返回 404 如果找不到)
        existing_student = db.get_student_by_id(student_id)
        if not existing_student:
            return _error("Student not found", 404)
        
        # 2. 执行删除 (注意：变量名不能叫 delete_student，否则会和函数名冲突)
        deleted_data = db.delete_student(student_id)
        
        # 有些 db 实现可能返回被删除的对象，有些返回 None，我们返回之前查到的对象作为确认
        return jsonify({"message": "Deleted successfully", "student": existing_student}), 200
        
    except Exception as e:
        print(f"Error deleting student: {e}")
        return _error(str(e), 500)

@app.route("/stats")
def get_stats():
    try:
        students = db.get_all_students()
        count = len(students)

        # 边缘情况：没有学生
        if count == 0:
            return jsonify({
                "count": 0,
                "average": 0,
                "min": 0,
                "max": 0
            }), 200

        # 提取分数
        marks = []
        for s in students:
            m = s.get('mark')
            if m is not None:
                marks.append(m)

        if not marks:
            return jsonify({
                "count": count,
                "average": 0,
                "min": 0,
                "max": 0
            }), 200

        return jsonify({
            "count": count,
            "average": sum(marks) / len(marks),
            "min": min(marks),
            "max": max(marks)
        }), 200

    except Exception as e:
        print(f"Error getting stats: {e}")
        return _error(str(e), 500)

@app.route("/")
def health():
    return {"status": "ok"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
