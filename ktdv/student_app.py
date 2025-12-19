# student_app.py
from flask import Flask, jsonify, request

app = Flask(__name__)

# Dữ liệu mẫu
students = [
    {"id": 1, "name": "Nguyễn Văn A", "score": 8.5},
    {"id": 2, "name": "Trần Thị B", "score": 7.0},
    {"id": 3, "name": "Lê Văn C", "score": 9.0},
]

# 🧾 API 1: Lấy danh sách sinh viên
@app.route("/students", methods=["GET"])
def get_students():
    return jsonify(students)

# ➕ API 2: Thêm sinh viên
@app.route("/student", methods=["POST"])
def add_student():
    data = request.get_json()
    if not data or "name" not in data or "score" not in data:
        return jsonify({"error": "Thiếu thông tin"}), 400
    new_id = max(s["id"] for s in students) + 1 if students else 1
    new_student = {"id": new_id, "name": data["name"], "score": data["score"]}
    students.append(new_student)
    return jsonify({"message": "Đã thêm sinh viên"}), 200

# 🔍 API 3: Tìm kiếm sinh viên theo tên
@app.route("/search", methods=["GET"])
def search_student():
    keyword = request.args.get("keyword", "").lower()
    result = [s for s in students if keyword in s["name"].lower()]
    return jsonify(result)

# 🧮 API 4: Tính điểm trung bình toàn bộ sinh viên
@app.route("/average", methods=["GET"])
def average_score():
    if not students:
        return jsonify({"average": 0})
    avg = round(sum(s["score"] for s in students) / len(students), 2)
    return jsonify({"average": avg})

if __name__ == "__main__":
    app.run(debug=True)
